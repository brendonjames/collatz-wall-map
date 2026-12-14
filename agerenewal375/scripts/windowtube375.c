/* Build 375: windowtube375.c = windowtube346.c + the R = 0 rebase fix (see rebase()), DUMPT piece dumps, REBASE counters.
 * Build 330: windowtube330.c -- the Build 295/307/317 exact tube engine with lazy q^B windowing.
 *
 * Tube (same semantics as agetube295 / shardedtube317):
 *   frac(x_t) not in (a/p, b/p), b = a + 1, x_{t+1} = (p/q) x_t, q = 2^s, x_0 = xi/q for xi in [A, B].
 *   B_{3,2}: p = 9, s = 3, a = 4.   B_5: p = 5, s = 2, a = 2.
 *   Closed survivor pieces, open cuts, degenerate points kept; "EXTINCT t" = the step after whose cut nothing is left.
 *
 * WINDOWING (Build 330, P0.1).  At a block start t0 every piece gets a big integer H with x_{t0} = q^BLK H + lambda_{t0}.
 *   For 0 <= s <= BLK:  x_{t0+s} = p^s q^(BLK-s) H + lambda_{t0+s},  and p^s q^(BLK-s) H is an INTEGER.
 *   So frac(x) = frac(lambda), floor(x) = p^s q^(BLK-s) H + floor(lambda), and a cut at step t0+s (s <= BLK-1) creates the new
 *   edge x_{t0+s+1} = (p floor(x) + a)/q = p^(s+1) q^(BLK-s-1) H + (p floor(lambda) + a)/q: the same H, a local new lambda.
 *   Everything inside a block runs on lambda alone (a fixed-width window, thread-local, no malloc).  At the block end
 *   x = p^BLK H + lambda; the survivors are rebased once: H' = floor(x_L / q^BLK), lambda' = x - q^BLK H'.
 *
 *   lambda is stored exactly as lambda = M / 2^(s*age) with M an integer (an edge of age j has denominator q^j); a step is
 *   M <- p M, age++.  The window is a fixed thread-local array (NWMAX limbs); if it would overflow, the engine aborts loudly
 *   (exit 3).  No floating point touches the dynamics (doubles appear only in the reported width W).
 *
 * usage: windowtube330 p s a A B TMAX BLK [log_every]
 *   env: RESUME=<file> (format below), CKPT=<file> CKEVERY=<steps> (checkpoint at block boundaries), STEPS=<file> (every step's
 *   count "t n" for regression), NTHREADS via OMP_NUM_THREADS.
 * checkpoint: "W t n peak BLK 0" then per piece "Hhex ageL MLhex ageR MRhex" (x_t = q^BLK H + M/2^(s age); t is a block start).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define NWMAX 40                     /* window limbs max (2560 bits): integer part ~ BLK log2 p + s*age */
static int P, S, A_, B_, BLK, F, NW, NWF;   /* NWF = F/64 */
typedef struct { uint64_t v[NWMAX]; int n; int age; } edge;
typedef struct { edge L, R; } wpiece;
typedef struct { uint64_t *h; int hn; wpiece w; } bpiece;   /* block-start piece */

/* ---------- window arithmetic: an edge is lambda = M / 2^(s*age), M an exact integer of n limbs ---------- */
static inline void w_norm(edge *e) { while (e->n > 1 && e->v[e->n - 1] == 0) e->n--; }
static inline void w_advance(edge *e) {             /* lambda <- (p/q) lambda : M <- p M, age++ (exact, no shift) */
    u128 c = 0; for (int i = 0; i < e->n; i++) { c += (u128)e->v[i] * P; e->v[i] = (uint64_t)c; c >>= 64; }
    if (c) { if (e->n >= NWMAX) { fprintf(stderr, "FATAL: window overflow (edge age %d)\n", e->age); exit(3); } e->v[e->n++] = (uint64_t)c; }
    e->age++;
    if ((long)S * e->age + 64 > 64L * NWMAX) { fprintf(stderr, "FATAL: edge age %d exceeds window\n", e->age); exit(3); }
}
/* f = M mod 2^fb, returned as limbs (count = (fb+63)/64), top-aligned compare helpers use these */
static inline int w_class(const edge *e) {
    int fb = S * e->age, nl = (fb + 63) / 64; u128 c = 0; int rest = 0; uint64_t t[NWMAX + 1];
    for (int i = 0; i < nl; i++) { uint64_t x = i < e->n ? e->v[i] : 0; if (i == nl - 1 && (fb & 63)) x &= (((uint64_t)1 << (fb & 63)) - 1); c += (u128)x * P; t[i] = (uint64_t)c; c >>= 64; }
    t[nl] = (uint64_t)c;
    /* m = bits [fb, fb+4) of t ; rest = any bit below fb */
    int w = fb / 64, r = fb % 64; uint64_t m = t[w] >> r; if (r && w + 1 <= nl) m |= t[w + 1] << (64 - r);
    for (int i = 0; i < w; i++) if (t[i]) { rest = 1; break; }
    if (!rest && r && (t[w] & (((uint64_t)1 << r) - 1))) rest = 1;
    m &= 15;
    if (m < (uint64_t)A_) return 0;
    if (m == (uint64_t)A_) return rest ? 1 : 0;
    return 2;
}
/* fraction aligned to D bits: out = f << (D - fb), nl = D/64 limbs (D multiple of 64) */
static inline void w_fracal(const edge *e, int D, uint64_t *out) {
    int fb = S * e->age, nl = D / 64, sh = D - fb, w = sh / 64, r = sh % 64, fl = (fb + 63) / 64;
    memset(out, 0, 8 * nl);
    for (int i = 0; i < fl; i++) { uint64_t x = i < e->n ? e->v[i] : 0; if (i == fl - 1 && (fb & 63)) x &= (((uint64_t)1 << (fb & 63)) - 1);
        if (i + w < nl) out[i + w] |= x << r; if (r && i + w + 1 < nl) out[i + w + 1] |= x >> (64 - r); }
}
static inline int w_fcmp(const edge *a, const edge *b) {
    int fa = S * a->age, fbb = S * b->age, D = (fa > fbb ? fa : fbb); D = (D + 63) / 64 * 64; int nl = D / 64;
    uint64_t x[NWMAX + 1], y[NWMAX + 1]; w_fracal(a, D, x); w_fracal(b, D, y);
    for (int i = nl - 1; i >= 0; i--) if (x[i] != y[i]) return x[i] < y[i] ? -1 : 1; return 0;
}
/* floor(lambda) into k (limbs), returns limb count */
static inline int w_floor(const edge *e, uint64_t *k) {
    int fb = S * e->age, w = fb / 64, r = fb % 64, n = e->n - w; if (n < 1) { k[0] = 0; return 1; }
    for (int i = 0; i < n; i++) { uint64_t lo = e->v[i + w] >> r; uint64_t hi = (r && i + w + 1 < e->n) ? e->v[i + w + 1] << (64 - r) : 0; k[i] = lo | hi; }
    while (n > 1 && k[n - 1] == 0) n--; return n;
}
static inline int w_cmp(const edge *a, const edge *b) {   /* only called when fractions are equal: compare floors */
    uint64_t x[NWMAX], y[NWMAX]; int nx = w_floor(a, x), ny = w_floor(b, y);
    if (nx != ny) return nx < ny ? -1 : 1;
    for (int i = nx - 1; i >= 0; i--) if (x[i] != y[i]) return x[i] < y[i] ? -1 : 1; return 0;
}
/* new edge at step t+1: lambda = (p (k + off) + add)/q, k = floor(lambda_L): M = p (k + off) + add, age 1 */
static inline void w_newedge(edge *e, const edge *src, int add, int off) {
    uint64_t k[NWMAX + 1]; int nk = w_floor(src, k); k[nk] = 0;
    if (off) { u128 c = off; for (int i = 0; i <= nk && c; i++) { c += k[i]; k[i] = (uint64_t)c; c >>= 64; } if (k[nk]) nk++; }
    u128 c = add; for (int i = 0; i < nk; i++) { c += (u128)k[i] * P; e->v[i] = (uint64_t)c; c >>= 64; }
    e->n = nk; if (c) { if (nk >= NWMAX) { fprintf(stderr, "FATAL: window overflow (new edge)\n"); exit(3); } e->v[e->n++] = (uint64_t)c; }
    e->age = 1;
}
static inline double w_fdbl(const edge *e) {
    int fb = S * e->age; uint64_t x[2]; int D = (fb + 63) / 64 * 64; uint64_t buf[NWMAX + 1]; w_fracal(e, D, buf); x[0] = buf[D / 64 - 1];
    return (double)x[0] / 18446744073709551616.0;
}


/* Build 375: exact, order-independent width.  Per piece, w = cross*2^128 + floor(frac(R) 2^128) - floor(frac(L) 2^128),
   accumulated as a 256-bit two's-complement integer (4 limbs).  Integer addition is associative, so the sum depends
   only on the SET of pieces: identical across block sizes, thread counts and engines that use the same truncation. */
typedef struct { uint64_t v[4]; } acc256;
static inline void acc_add(acc256 *a, uint64_t lo, uint64_t hi, int64_t top) {  /* add signed (top:hi:lo) */
    u128 c = (u128)a->v[0] + lo; a->v[0] = (uint64_t)c; c >>= 64;
    c += (u128)a->v[1] + hi; a->v[1] = (uint64_t)c; c >>= 64;
    uint64_t t = (uint64_t)top, ext = top < 0 ? ~(uint64_t)0 : 0;
    c += (u128)a->v[2] + t; a->v[2] = (uint64_t)c; c >>= 64;
    c += (u128)a->v[3] + ext; a->v[3] = (uint64_t)c;
}
static inline void acc_sum(acc256 *a, const acc256 *b) { u128 c = 0; for (int i = 0; i < 4; i++) { c += (u128)a->v[i] + b->v[i]; a->v[i] = (uint64_t)c; c >>= 64; } }
static inline void frac128(const edge *e, uint64_t *lo, uint64_t *hi) {
    int fb = S * e->age; int D = (fb + 63) / 64 * 64; if (D < 128) D = 128; uint64_t buf[NWMAX + 3]; w_fracal(e, D, buf);
    *hi = buf[D / 64 - 1]; *lo = buf[D / 64 - 2];
}
static inline void piece_wx(const wpiece *pc, int cross, acc256 *a) {
    uint64_t lr, hr, ll, hl; frac128(&pc->R, &lr, &hr); frac128(&pc->L, &ll, &hl);
    /* d = (hr:lr) - (hl:ll) as signed 129-bit, plus cross * 2^128 */
    u128 R = ((u128)hr << 64) | lr, L = ((u128)hl << 64) | ll, d = R - L; int64_t top = (R < L) ? -1 : 0; top += cross;
    acc_add(a, (uint64_t)d, (uint64_t)(d >> 64), top);
}
static acc256 *WXT; static int WXON = 0;
/* Build 346: identical to windowtube330.c except that the STEPS file also carries W(t) (needs log_every > 0) */
/* ---------- one step of one piece (logic identical to agetube295 step_piece); out pieces are at step t+1 ---------- */
static inline int step_piece(const wpiece *pc, wpiece *out, double *W, acc256 *WX) {
    int cl = w_class(&pc->L), cr = w_class(&pc->R);
    int cc = w_fcmp(&pc->L, &pc->R), cross;
    if (cc < 0) cross = 0; else if (cc > 0) cross = 1; else cross = (w_cmp(&pc->L, &pc->R) == 0) ? 0 : 1;
    if (W) *W += w_fdbl(&pc->R) - w_fdbl(&pc->L) + (cross ? 1.0 : 0.0);
    if (WX) piece_wx(pc, cross, WX);
    int m = 0;
#define KEEP_L(o) do { (o).L = pc->L; w_advance(&(o).L); } while (0)
#define KEEP_R(o) do { (o).R = pc->R; w_advance(&(o).R); } while (0)
    if (!cross) {
        if (cr == 0 || cl == 2) { KEEP_L(out[m]); KEEP_R(out[m]); return 1; }
        if (cl == 1 && cr == 1) return 0;
        if (cl == 0) {
            KEEP_L(out[m]); w_newedge(&out[m].R, &pc->L, A_, 0); m++;
            if (cr == 2) { w_newedge(&out[m].L, &pc->L, B_, 0); KEEP_R(out[m]); m++; }
        } else { w_newedge(&out[m].L, &pc->L, B_, 0); KEEP_R(out[m]); m++; }
        return m;
    }
    if (cl == 2 && cr == 0) { KEEP_L(out[m]); KEEP_R(out[m]); return 1; }
    edge curL; int curNew;
    if (cl == 0) { KEEP_L(out[m]); w_newedge(&out[m].R, &pc->L, A_, 0); m++; w_newedge(&curL, &pc->L, B_, 0); curNew = 1; }
    else if (cl == 1) { w_newedge(&curL, &pc->L, B_, 0); curNew = 1; }
    else { curL = pc->L; curNew = 0; }
    if (!curNew) w_advance(&curL);
    if (cr == 0) { out[m].L = curL; KEEP_R(out[m]); m++; }
    else {
        out[m].L = curL; w_newedge(&out[m].R, &pc->L, A_, 1); m++;
        if (cr == 2) { w_newedge(&out[m].L, &pc->L, B_, 1); KEEP_R(out[m]); m++; }
    }
    return m;
}

/* ---------- big helpers (only at block boundaries) ---------- */
static uint64_t PB[NWMAX * 2]; static int PBn;
static int BUGGY = 0; static long NZERO_HIT = 0, NZERO_ALL = 0;   /* BUGGY=1 reproduces the 330/346 rebase */       /* p^BLK */
static void big_from_hex(const char *h, uint64_t **v, int *n) {
    int L = strlen(h); int k = (L + 15) / 16; *v = calloc(k + 2, 8); *n = k;
    for (int i = 0; i < L; i++) { char c = h[L - 1 - i]; uint64_t d = c <= '9' ? c - '0' : (c | 32) - 'a' + 10; (*v)[i / 16] |= d << (4 * (i % 16)); }
    while (*n > 1 && (*v)[*n - 1] == 0) (*n)--;
}
static void print_hex(FILE *f, const uint64_t *v, int n) {
    while (n > 1 && v[n - 1] == 0) n--;
    fprintf(f, "%llx", (unsigned long long)v[n - 1]);
    for (int i = n - 2; i >= 0; i--) fprintf(f, "%016llx", (unsigned long long)v[i]);
}
/* small-integer helpers for rebase */
static int sm_shl(const uint64_t *x, int n, int sh, uint64_t *out) {   /* out = x << sh, returns limbs */
    int w = sh / 64, r = sh % 64, m = n + w + 1; if (m > 2 * NWMAX) { fprintf(stderr, "FATAL: rebase size\n"); exit(3); }
    memset(out, 0, 8 * m);
    for (int i = 0; i < n; i++) { out[i + w] |= x[i] << r; if (r) out[i + w + 1] |= x[i] >> (64 - r); }
    while (m > 1 && out[m - 1] == 0) m--; return m;
}
/* rebase a piece of a family with big H at block end: x = p^BLK H + lambda.  H' = floor(x_L / q^BLK), lambda' = x - q^BLK H'. */
static void rebase(const uint64_t *H, int hn, const wpiece *w, bpiece *o) {
    uint64_t fl[NWMAX + 1]; int nfl = w_floor(&w->L, fl);
    int tn = hn + PBn + 2; if (tn < nfl + 2) tn = nfl + 2;
    uint64_t *T = calloc(tn + 1, 8);
    for (int i = 0; i < hn; i++) { u128 c = 0; uint64_t hi = H[i]; if (!hi) continue;
        for (int j = 0; j < PBn; j++) { c += (u128)hi * PB[j] + T[i + j]; T[i + j] = (uint64_t)c; c >>= 64; }
        int k = i + PBn; while (c) { c += T[k]; T[k] = (uint64_t)c; c >>= 64; k++; } }
    { u128 c = 0; for (int i = 0; i < nfl; i++) { c += (u128)T[i] + fl[i]; T[i] = (uint64_t)c; c >>= 64; } int k = nfl; while (c) { c += T[k]; T[k] = (uint64_t)c; c >>= 64; k++; } }
    int sb = S * BLK, wsh = sb / 64, rsh = sb % 64;
    int hn2 = tn - wsh; if (hn2 < 1) hn2 = 1;
    uint64_t *H2 = calloc(hn2 + 1, 8);
    for (int i = 0; i < hn2; i++) { uint64_t lo = (i + wsh < tn) ? T[i + wsh] >> rsh : 0; uint64_t hi = (rsh && i + wsh + 1 < tn) ? T[i + wsh + 1] << (64 - rsh) : 0; H2[i] = lo | hi; }
    while (hn2 > 1 && H2[hn2 - 1] == 0) hn2--;
    uint64_t R[NWMAX]; int nr = wsh + 1; memset(R, 0, sizeof R);
    for (int i = 0; i < nr; i++) R[i] = i < tn ? T[i] : 0;
    if (rsh) R[wsh] &= (((uint64_t)1 << rsh) - 1); else R[wsh] = 0;
    while (nr > 1 && R[nr - 1] == 0) nr--;
    /* L' : M = (R << fbL) + (M_L mod 2^fbL) */
    o->w.L = w->L; o->w.R = w->R;
    { int fb = S * w->L.age; uint64_t t[2 * NWMAX]; int m = sm_shl(R, nr, fb, t);
      int fw = fb / 64, fr = fb % 64; for (int i = 0; i <= fw && i < w->L.n; i++) { uint64_t x = w->L.v[i]; if (i == fw) x = fr ? (x & (((uint64_t)1 << fr) - 1)) : 0; t[i] |= x; }
      /* Build 375 fix: sm_shl NORMALISES its output, so when R = floor(x_L) mod q^BLK is 0 it returns m = 1 limb.
         The fraction bits ORed in above can reach limb fw >= 1 (edge age >= 22 on q = 8); copying only m limbs then
         silently dropped them.  Keep every limb that can hold a fraction bit. */
      if (BUGGY) { if (nr == 1 && R[0] == 0 && fw >= 1) { __atomic_add_fetch(&NZERO_HIT, 1, __ATOMIC_RELAXED); } }
      else { if (m < fw + 1) { if (nr == 1 && R[0] == 0 && fw >= 1) __atomic_add_fetch(&NZERO_HIT, 1, __ATOMIC_RELAXED); m = fw + 1; } }
      if (nr == 1 && R[0] == 0) __atomic_add_fetch(&NZERO_ALL, 1, __ATOMIC_RELAXED);
      if (m > NWMAX) { fprintf(stderr, "FATAL: rebase window\n"); exit(3); }
      memcpy(o->w.L.v, t, 8 * m); o->w.L.n = m; w_norm(&o->w.L); }
    /* R' : M = M_R + (R << fbR) - (floorL << fbR) */
    { int fb = S * w->R.age; uint64_t a1[2 * NWMAX], a2[2 * NWMAX]; int m1 = sm_shl(R, nr, fb, a1), m2 = sm_shl(fl, nfl, fb, a2);
      int m = w->R.n; if (m1 > m) m = m1; if (m2 > m) m = m2; m++; if (m > NWMAX) { fprintf(stderr, "FATAL: rebase window R\n"); exit(3); }
      u128 c = 0; int64_t br = 0; uint64_t out[2 * NWMAX];
      for (int i = 0; i < m; i++) { uint64_t x = i < w->R.n ? w->R.v[i] : 0, y = i < m1 ? a1[i] : 0, z = i < m2 ? a2[i] : 0;
          c += (u128)x + y; uint64_t s1 = (uint64_t)c; c >>= 64;
          u128 d = (u128)s1 - z - (uint64_t)br; out[i] = (uint64_t)d; br = ((u128)s1 < (u128)z + (uint64_t)br) ? 1 : 0; }
      if ((int)c != (int)br) { fprintf(stderr, "FATAL: rebase sign\n"); exit(3); }
      memcpy(o->w.R.v, out, 8 * m); o->w.R.n = m; w_norm(&o->w.R); }
    o->h = H2; o->hn = hn2; free(T);
}

/* ---------- main ---------- */
static bpiece *cur; static long ncur = 0;
static long DUMPT = -1, DUMPT2 = -1, DUMPMOD = 1; static int DUMPSHORT = 0;   /* DUMPSHORT=1: only the low limb of H (enough for H mod q) */ static FILE *DF;
typedef struct { wpiece *a, *b; long cap; long *cnt; double *W; bpiece *out; long nout, capout; wpiece *last; int nlast, nlastover; long tlast_dead; uint64_t *lastHp[8]; int lastHnp[8]; int lastsp[8]; } tl_t;
int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage: p s a A B TMAX BLK [log_every]\n"); return 1; }
    P = atoi(argv[1]); S = atoi(argv[2]); A_ = atoi(argv[3]); B_ = A_ + 1;
    uint64_t A = strtoull(argv[4], 0, 10), Bv = strtoull(argv[5], 0, 10);
    long TMAX = atol(argv[6]); BLK = atoi(argv[7]); long LOG = argc > 8 ? atol(argv[8]) : 10000;
    if (A == 0 && !getenv("RESUME")) {  /* ghost guard: x = 0 is fixed by x -> (p/q) x and frac(0) = 0 lies outside the gap */
        fprintf(stderr, "GHOST REFUSED: cell [0,%llu] contains xi = 0, the fixed point of x -> (p/q)x, an eternal non-orbit.\n", (unsigned long long)Bv);
        printf("GHOST_REFUSED xi=0\n"); return 7; }
    F = 0; NWF = 0; NW = NWMAX;
    BUGGY = getenv("BUGGY") ? atoi(getenv("BUGGY")) : 0;
    if (getenv("DUMPT")) { DUMPT = atol(getenv("DUMPT")); DUMPT2 = getenv("DUMPT2") ? atol(getenv("DUMPT2")) : DUMPT; DUMPMOD = getenv("DUMPMOD") ? atol(getenv("DUMPMOD")) : 1; DUMPSHORT = getenv("DUMPSHORT") ? atoi(getenv("DUMPSHORT")) : 0; DF = fopen(getenv("DUMPF"), "w"); }
    /* p^BLK */
    memset(PB, 0, sizeof PB); PB[0] = 1; PBn = 1;
    for (int i = 0; i < BLK; i++) { u128 c = 0; for (int j = 0; j < PBn; j++) { c += (u128)PB[j] * P; PB[j] = (uint64_t)c; c >>= 64; } if (c) PB[PBn++] = (uint64_t)c; }
    fprintf(stderr, "windowtube375 p=%d q=2^%d a=%d [%llu,%llu] TMAX=%ld BLK=%d window<=%d limbs threads=%d\n",
            P, S, A_, (unsigned long long)A, (unsigned long long)Bv, TMAX, BLK, NWMAX, omp_get_max_threads());
    long t0 = 1, peak = 1;
    FILE *SF = getenv("STEPS") ? fopen(getenv("STEPS"), "w") : NULL;
    if (getenv("RESUME")) {
        FILE *f = fopen(getenv("RESUME"), "r"); long tt, nn, pk; int bb, ff;
        if (!f || fscanf(f, "W %ld %ld %ld %d %d", &tt, &nn, &pk, &bb, &ff) != 5) { fprintf(stderr, "bad resume\n"); return 4; }
        if (bb != BLK) { fprintf(stderr, "resume BLK mismatch %d vs %d\n", bb, BLK); return 4; }
        cur = calloc(nn + 1, sizeof(bpiece)); static char hb[1 << 22], lb[1 << 16], rb[1 << 16];
        for (long i = 0; i < nn; i++) {
            int aL, aR; if (fscanf(f, "%4194000s %d %65000s %d %65000s", hb, &aL, lb, &aR, rb) != 5) { fprintf(stderr, "bad line %ld\n", i); return 4; }
            big_from_hex(hb, &cur[i].h, &cur[i].hn);
            uint64_t *v; int n; memset(&cur[i].w, 0, sizeof(wpiece));
            big_from_hex(lb, &v, &n); if (n > NWMAX) { fprintf(stderr, "resume window overflow\n"); return 4; } memcpy(cur[i].w.L.v, v, 8 * n); free(v); cur[i].w.L.age = aL; cur[i].w.L.n = n;
            big_from_hex(rb, &v, &n); if (n > NWMAX) { fprintf(stderr, "resume window overflow\n"); return 4; } memcpy(cur[i].w.R.v, v, 8 * n); free(v); cur[i].w.R.age = aR; cur[i].w.R.n = n;
        }
        fclose(f); ncur = nn; peak = pk; t0 = tt; fprintf(stderr, "RESUMED at t=%ld n=%ld (block start; next step processed is t=%ld)\n", tt, nn, tt);
    } else {
        /* step 0 exactly as agetube295 (absolute coordinates, 128-bit), producing pieces for t = 1 with H = 0 */
        uint64_t q = (uint64_t)1 << S; long kA = (long)(A / q), kB = (long)(Bv / q);
        cur = calloc((kB - kA + 4) * 2 + 4, sizeof(bpiece)); long m = 0;
        /* an edge at t = 1 from X0 with tb: x_1 = p^(j-1) X0 / q^j, j = 1 - tb.  Initial edges (tb = -1): x_1 = p X / q^2. */
        #define SETV(E, num, j) do { u128 nn_ = (num); (E).v[0] = (uint64_t)nn_; (E).v[1] = (uint64_t)(nn_ >> 64); (E).n = (E).v[1] ? 2 : 1; (E).age = (j); } while (0)
        u128 curN = (u128)P * A, RN = (u128)P * Bv; int curInit = 1; u128 curX = A; long curK = -1;
        for (long k = kA - 1; k <= kB; k++) {
            if (k < 0) continue;
            u128 lo = (u128)q * ((u128)P * k + A_), hi = (u128)q * ((u128)P * k + B_);
            if (hi <= curN || lo >= RN) continue;
            if (curN <= lo) {
                bpiece *b = &cur[m++]; b->h = calloc(2, 8); b->hn = 1;
                if (curInit) SETV(b->w.L, (u128)P * curX, 2); else SETV(b->w.L, (u128)P * curK + B_, 1);
                SETV(b->w.R, (u128)P * k + A_, 1);
            }
            curInit = 0; curK = k; curN = hi;
            if (curN > RN) break;
        }
        if (curN <= RN) { bpiece *b = &cur[m++]; b->h = calloc(2, 8); b->hn = 1;
            if (curInit) SETV(b->w.L, (u128)P * curX, 2); else SETV(b->w.L, (u128)P * curK + B_, 1);
            SETV(b->w.R, (u128)P * Bv, 2); }
        ncur = m; peak = m; t0 = 1;
        if (SF) fprintf(SF, "0 %ld -\n", m);
    }
    int NT = omp_get_max_threads(); tl_t *TL = calloc(NT, sizeof(tl_t));
    for (int i = 0; i < NT; i++) { TL[i].cap = 1 << 12; TL[i].a = malloc(sizeof(wpiece) * TL[i].cap); TL[i].b = malloc(sizeof(wpiece) * TL[i].cap);
        TL[i].cnt = calloc(BLK + 1, sizeof(long)); TL[i].W = calloc(BLK + 1, sizeof(double)); TL[i].capout = 1024; TL[i].out = malloc(sizeof(bpiece) * 1024);
        TL[i].last = malloc(sizeof(wpiece) * 8); TL[i].nlastover = 0; }
    long *gcnt = calloc(BLK + 1, sizeof(long)); double *gW = calloc(BLK + 1, sizeof(double));
    WXON = (SF != NULL); WXT = calloc((size_t)NT * (BLK + 1), sizeof(acc256)); acc256 gx;
    double wall0 = omp_get_wtime(); const char *CK = getenv("CKPT"); long CKE = getenv("CKEVERY") ? atol(getenv("CKEVERY")) : 0;
    long text = -1; long tlast = -1;
    for (long tb = t0; tb <= TMAX && ncur > 0; tb += BLK) {
        int nsteps = (int)((TMAX - tb + 1) < BLK ? (TMAX - tb + 1) : BLK);
        for (int i = 0; i < NT; i++) { memset(TL[i].cnt, 0, sizeof(long) * (BLK + 1)); memset(TL[i].W, 0, sizeof(double) * (BLK + 1)); TL[i].nout = 0; TL[i].nlast = 0; TL[i].nlastover = 0; TL[i].tlast_dead = -1; }
        int wantW = (LOG > 0);
        memset(WXT, 0, (size_t)NT * (BLK + 1) * sizeof(acc256));
        #pragma omp parallel for schedule(dynamic, 1)
        for (long f = 0; f < ncur; f++) {
            tl_t *T = &TL[omp_get_thread_num()];
            long n = 1; T->a[0] = cur[f].w; wpiece *A1 = T->a, *B1 = T->b;
            for (int s = 0; s < nsteps; s++) {
                if (T->cap < 3 * n + 3) { long c2 = T->cap; while (c2 < 3 * n + 3) c2 *= 2;
                    T->a = realloc(T->a, sizeof(wpiece) * c2); T->b = realloc(T->b, sizeof(wpiece) * c2); T->cap = c2;
                    if (A1 != T->a && A1 != T->b) {} A1 = (s & 1) ? T->b : T->a; B1 = (s & 1) ? T->a : T->b;
                    /* the realloc moved both buffers; contents preserved in each, so the roles are by parity */ }
                long m = 0; double *Wp = wantW ? &T->W[s] : NULL;
                acc256 *WXp = WXON ? &WXT[(long)omp_get_thread_num() * (BLK + 1) + s] : NULL;
                for (long i = 0; i < n; i++) m += step_piece(&A1[i], &B1[m], Wp, WXp);
                T->cnt[s] += m;
                if (DUMPT >= 0 && tb + s >= DUMPT && tb + s <= DUMPT2 && (tb + s - DUMPT) % DUMPMOD == 0) {
                    #pragma omp critical
                    { for (long i = 0; i < m; i++) { fprintf(DF, "D %ld %d %d ", tb + s, s + 1, BLK - s - 1); if (DUMPSHORT) fprintf(DF, "%llx", (unsigned long long)cur[f].h[0]); else print_hex(DF, cur[f].h, cur[f].hn);
                        fprintf(DF, " "); print_hex(DF, B1[i].L.v, B1[i].L.n); fprintf(DF, " %d ", B1[i].L.age); print_hex(DF, B1[i].R.v, B1[i].R.n); fprintf(DF, " %d\n", B1[i].R.age); } }
                }
                if (m == 0) {   /* family dies at step tb + s; its last survivors are A1 (pieces alive after step tb + s - 1) */
                    long td = tb + s;
                    if (td > T->tlast_dead) { T->tlast_dead = td; T->nlast = 0; T->nlastover = 0; }
                    if (td == T->tlast_dead) {
                        for (long i = 0; i < n; i++) { if (T->nlast < 8) { T->last[T->nlast] = A1[i]; T->lastHp[T->nlast] = cur[f].h; T->lastHnp[T->nlast] = cur[f].hn; T->lastsp[T->nlast] = s; T->nlast++; } else T->nlastover++; } }
                    n = 0; break;
                }
                wpiece *tmp = A1; A1 = B1; B1 = tmp; n = m;
            }
            if (n > 0) {
                if (nsteps == BLK) {
                    if (T->nout + n > T->capout) { while (T->nout + n > T->capout) T->capout *= 2; T->out = realloc(T->out, sizeof(bpiece) * T->capout); }
                    for (long i = 0; i < n; i++) rebase(cur[f].h, cur[f].hn, &A1[i], &T->out[T->nout++]);
                } else { /* final partial block: keep window form with the family's H (block not complete) */
                    if (T->nout + n > T->capout) { while (T->nout + n > T->capout) T->capout *= 2; T->out = realloc(T->out, sizeof(bpiece) * T->capout); }
                    for (long i = 0; i < n; i++) { bpiece *o = &T->out[T->nout++]; o->w = A1[i]; o->hn = cur[f].hn; o->h = malloc(8 * (cur[f].hn + 1)); memcpy(o->h, cur[f].h, 8 * cur[f].hn); }
                }
            }
        }
        /* merge */
        memset(gcnt, 0, sizeof(long) * (BLK + 1)); memset(gW, 0, sizeof(double) * (BLK + 1));
        long nout = 0; for (int i = 0; i < NT; i++) { nout += TL[i].nout; for (int s = 0; s < nsteps; s++) { gcnt[s] += TL[i].cnt[s]; gW[s] += TL[i].W[s]; } }
        for (int s = 0; s < nsteps; s++) {
            long t = tb + s; if (gcnt[s] > peak) peak = gcnt[s];
            if (SF) { memset(&gx, 0, sizeof gx); for (int i = 0; i < NT; i++) acc_sum(&gx, &WXT[(long)i * (BLK + 1) + s]);
                fprintf(SF, "%ld %ld %016llx%016llx%016llx%016llx\n", t, gcnt[s], (unsigned long long)gx.v[3], (unsigned long long)gx.v[2], (unsigned long long)gx.v[1], (unsigned long long)gx.v[0]); }
            if (LOG > 0 && t % LOG == 0) { fprintf(stdout, "PROG t=%ld n=%ld peak=%ld W=%.6f wall=%.1fs\n", t, gcnt[s], peak, gW[s] * (1 << S) / P, omp_get_wtime() - wall0); fflush(stdout); }
            if (gcnt[s] == 0) { text = t; break; }
        }
        if (text < 0) for (long f = 0; f < ncur; f++) free(cur[f].h);
        if (text >= 0) {
            printf("EXTINCT %ld peak %ld wall %.2fs\n", text, peak, omp_get_wtime() - wall0);
            for (int i = 0; i < NT; i++) if (TL[i].tlast_dead == text) {
                if (TL[i].nlastover) printf("LASTOVER %d further pieces alive at t=%ld not dumped\n", TL[i].nlastover, text - 1);
                for (int k = 0; k < TL[i].nlast; k++) {   /* x_{text} = p^s q^(BLK-s) H + M/2^(s age) */
                    printf("LASTW t=%ld s=%d H=", text - 1, TL[i].lastsp[k]); print_hex(stdout, TL[i].lastHp[k], TL[i].lastHnp[k]);
                    printf(" L="); print_hex(stdout, TL[i].last[k].L.v, TL[i].last[k].L.n); printf(" %d R=", TL[i].last[k].L.age); print_hex(stdout, TL[i].last[k].R.v, TL[i].last[k].R.n); printf(" %d\n", TL[i].last[k].R.age);
                }
            }
            printf("WINDOW BLK %d P %d S %d (x = p^s q^(BLK-s) H + M / 2^(S age))\n", BLK, P, S);
            printf("REBASE R=0 events %ld, of which with fraction past limb 0 (the 346 bug trigger) %ld, buggy=%d\n", NZERO_ALL, NZERO_HIT, BUGGY);
            return 0;
        }
        bpiece *nc = malloc(sizeof(bpiece) * (nout + 1)); long k = 0;
        for (int i = 0; i < NT; i++) { memcpy(nc + k, TL[i].out, sizeof(bpiece) * TL[i].nout); k += TL[i].nout; }
        free(cur); cur = nc; ncur = nout;
        long tnext = tb + nsteps;
        if (CK && CKE > 0 && nsteps == BLK && (tnext / CKE != tb / CKE || tnext > TMAX)) {
            char tmpn[4096]; snprintf(tmpn, sizeof tmpn, "%s.tmp", CK); FILE *f = fopen(tmpn, "w");
            fprintf(f, "W %ld %ld %ld %d %d\n", tnext, ncur, peak, BLK, 0);
            for (long i = 0; i < ncur; i++) { print_hex(f, cur[i].h, cur[i].hn); fprintf(f, " %d ", cur[i].w.L.age); print_hex(f, cur[i].w.L.v, cur[i].w.L.n); fprintf(f, " %d ", cur[i].w.R.age); print_hex(f, cur[i].w.R.v, cur[i].w.R.n); fprintf(f, "\n"); }
            fclose(f); rename(tmpn, CK);
            fprintf(stdout, "CKPT t=%ld n=%ld\n", tnext, ncur); fflush(stdout);
        }
    }
    printf("ALIVE %ld n %ld peak %ld wall %.2fs\n", TMAX, ncur, peak, omp_get_wtime() - wall0);
    printf("REBASE R=0 events %ld, of which with fraction past limb 0 (the 346 bug trigger) %ld, buggy=%d\n", NZERO_ALL, NZERO_HIT, BUGGY);
    return 0;
}
