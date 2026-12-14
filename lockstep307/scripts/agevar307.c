/* Build 307 agevar307: agetube295 engine + per-step exact-fraction decomposition of Delta_t^2 (diag / same-piece / twin / identical-fraction resonance / rest) and sqrt(W) ledger. Double precision on top 128 bits of exact fractions (MEASURED). */
/* Build 295: lazy-age exact tube engine (C, no GMP).
 *
 * Tube:  frac( (p/q)^t xi / q ) not in (a/p, b/p),  q = 2^s, b = a + 1, every t = 0, 1, 2, ...
 *   B_{3,2}:  p = 9, s = 3, a = 4   (gap (4/9, 5/9), lambda = 9/8)
 *   B_5    :  p = 5, s = 2, a = 2   (gap (2/5, 3/5), lambda = 5/4)
 * Same semantics as criticaltube289/scripts/tube289.py run_X: closed survivor pieces, open cuts,
 * degenerate points kept, "extinct at t" = the step after whose cut nothing is left.
 *
 * Representation (the speed-up): an endpoint is (X0, tb) with x_t = p^(j-1) X0 / 2^(s j), j = t - tb >= 1.
 *   X0 never changes after birth. A cut endpoint born at step t in cell k is X0 = p k + a (or + b), tb = t.
 *   The initial endpoints are X0 = A, B with tb = -1 (x_0 = A / q).
 *   frac(x_t) needs only X0 mod 2^(s j): a few machine words, because edges are young (hazard ~ 1/p per step).
 *   The full big integer is touched only when a cut actually happens (to get the cell index k).
 * All arithmetic is exact (multi-limb uint64). Fractions are fixed-point with FL limbs; if an edge ever gets
 * older than (64 FL)/s steps the engine aborts loudly rather than lose exactness.
 *
 * usage: agetube295 p s a A B TMAX [log_every] [dump_t]
 * output: lines "STEP t n" every step if log_every == 1, progress lines, then "EXTINCT t" or "ALIVE t n",
 *         and "LAST ..." lines giving the last surviving pieces (X0 hex, j) at the step before extinction.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

typedef unsigned __int128 u128;
#define FL 12                 /* fixed-point fraction limbs: 768 bits */
#define JMAX 600

typedef struct { uint64_t *v; int n; } big;          /* little-endian limbs, n >= 1 */
typedef struct { big X; int tb; } endp;
typedef struct { endp L, R; } piece;

static int P, S, A_, B_;
static uint64_t powlo[JMAX + 1][FL];                  /* p^i mod 2^(64 FL) */

static big big_from_u64(uint64_t x) { big b; b.n = 1; b.v = malloc(8); b.v[0] = x; return b; }
static void big_free(big *b) { free(b->v); b->v = NULL; b->n = 0; }
static void big_norm(big *b) { while (b->n > 1 && b->v[b->n - 1] == 0) b->n--; }
/* b = b * m + c (in place, may grow) */
static void big_muladd(big *b, uint64_t m, uint64_t c) {
    u128 carry = c;
    for (int i = 0; i < b->n; i++) { u128 t = (u128)b->v[i] * m + carry; b->v[i] = (uint64_t)t; carry = t >> 64; }
    if (carry) { b->v = realloc(b->v, 8 * (b->n + 1)); b->v[b->n++] = (uint64_t)carry; }
}
static big big_copy(const big *a) { big b; b.n = a->n; b.v = malloc(8 * a->n); memcpy(b.v, a->v, 8 * a->n); return b; }
/* b >>= sh */
static void big_shr(big *b, long sh) {
    long w = sh / 64; int r = sh % 64;
    if (w >= b->n) { b->n = 1; b->v[0] = 0; return; }
    int n2 = b->n - (int)w;
    for (int i = 0; i < n2; i++) {
        uint64_t lo = b->v[i + w] >> r;
        uint64_t hi = (r && i + w + 1 < b->n) ? (b->v[i + w + 1] << (64 - r)) : 0;
        b->v[i] = lo | hi;
    }
    b->n = n2; big_norm(b);
}
static void big_shl(big *b, long sh) {
    long w = sh / 64; int r = sh % 64;
    int n2 = b->n + (int)w + 1;
    uint64_t *v = calloc(n2, 8);
    for (int i = 0; i < b->n; i++) {
        v[i + w] |= b->v[i] << r;
        if (r) v[i + w + 1] |= b->v[i] >> (64 - r);
    }
    free(b->v); b->v = v; b->n = n2; big_norm(b);
}
static int big_cmp(const big *a, const big *b) {
    if (a->n != b->n) return a->n < b->n ? -1 : 1;
    for (int i = a->n - 1; i >= 0; i--) if (a->v[i] != b->v[i]) return a->v[i] < b->v[i] ? -1 : 1;
    return 0;
}
/* p^(e) * X as a new big */
static big big_mulpow(const big *X, int e) {
    big b = big_copy(X);
    uint64_t chunk = 1; int c = 0;
    while (e > 0) {
        if (chunk <= UINT64_MAX / (uint64_t)P) { chunk *= P; e--; c++; }
        else { big_muladd(&b, chunk, 0); chunk = 1; c = 0; }
    }
    if (chunk > 1) big_muladd(&b, chunk, 0);
    return b;
}

/* fraction of an endpoint at step t: F (FL limbs, top-aligned) = frac(x_t) * 2^(64 FL) exactly */
static void frac_of(const endp *e, int t, uint64_t *F) {
    int j = t - e->tb;
    long bits = (long)S * j;
    if (j < 1 || bits > 64L * FL || j - 1 > JMAX) { fprintf(stderr, "FATAL: age j=%d exceeds exact fixed-point range\n", j); exit(3); }
    int n = (int)((bits + 63) / 64);
    uint64_t r[FL + 1]; memset(r, 0, sizeof r);
    /* r = (X0 mod 2^(64n)) * (p^(j-1) mod 2^(64n)) mod 2^(64n) */
    for (int i = 0; i < n; i++) {
        uint64_t xi = i < e->X.n ? e->X.v[i] : 0;
        if (!xi) continue;
        u128 carry = 0;
        for (int k = 0; i + k < n; k++) {
            u128 tt = (u128)xi * powlo[j - 1][k] + r[i + k] + carry;
            r[i + k] = (uint64_t)tt; carry = tt >> 64;
        }
    }
    /* keep low 'bits' bits */
    int top = (int)(bits % 64);
    if (top) r[n - 1] &= (((uint64_t)1 << top) - 1);
    /* shift left by 64 FL - bits into F */
    long sh = 64L * FL - bits;
    memset(F, 0, 8 * FL);
    long w = sh / 64; int rr = sh % 64;
    for (int i = 0; i < n; i++) {
        if (i + w < FL) F[i + w] |= r[i] << rr;
        if (rr && i + w + 1 < FL) F[i + w + 1] |= r[i] >> (64 - rr);
    }
}
/* class: 0 = below (f <= a/p), 1 = in gap (a/p < f < b/p), 2 = above (f >= b/p) */
static int classify(const uint64_t *F) {
    /* p * F as FL+1 limbs; top limb = floor(p f) */
    u128 carry = 0; int rest = 0;
    for (int i = 0; i < FL; i++) { u128 tt = (u128)F[i] * P + carry; if ((uint64_t)tt) rest = 1; carry = tt >> 64; }
    uint64_t m = (uint64_t)carry;
    if (m < (uint64_t)A_) return 0;
    if (m == (uint64_t)A_) return rest ? 1 : 0;
    return 2;
}
static int fcmp(const uint64_t *F, const uint64_t *G) {
    for (int i = FL - 1; i >= 0; i--) if (F[i] != G[i]) return F[i] < G[i] ? -1 : 1;
    return 0;
}
static double fdbl(const uint64_t *F) { return (double)F[FL - 1] / 18446744073709551616.0 + (double)F[FL - 2] / 18446744073709551616.0 / 18446744073709551616.0; }
/* full value V = p^(j-1) X0 (numerator over 2^(s j)) */
static big floor_of(const endp *e, int t) {
    int j = t - e->tb;
    big b = big_mulpow(&e->X, j - 1);
    big_shr(&b, (long)S * j);
    return b;
}
/* exact compare of x values of two endpoints at step t */
static int xcmp(const endp *e1, const endp *e2, int t) {
    int j1 = t - e1->tb, j2 = t - e2->tb;
    big u = big_mulpow(&e1->X, j1 - 1); big_shl(&u, (long)S * j2);
    big v = big_mulpow(&e2->X, j2 - 1); big_shl(&v, (long)S * j1);
    int c = big_cmp(&u, &v); big_free(&u); big_free(&v); return c;
}
static endp new_edge(const big *k, int add, int t, uint64_t off) {
    endp e; e.X = big_copy(k);
    if (off) big_muladd(&e.X, 1, off);           /* k + off */
    big_muladd(&e.X, P, add);                      /* p k + add */
    e.tb = t; return e;
}


static double phi_of(const uint64_t *F) { double f = fdbl(F); double g = P * f - A_; if (g < 0) g = 0; if (g > 1) g = 1; return (g - f) / P; }
static uint64_t hkey(const uint64_t *F) { return F[FL - 1] ^ (F[FL - 2] * 0x9E3779B97F4A7C15ULL); }
static int is_twin(const endp *R, const endp *L) {
    if (R->tb < 0 || R->tb != L->tb) return 0;
    big r = big_copy(&R->X); big_muladd(&r, 1, 1); int c = big_cmp(&r, &L->X); big_free(&r); return c == 0;
}
/* open-addressing group sums keyed by exact top-128-bit fraction */
static uint64_t *hk1, *hk2; static double *hs, *hq; static char *hu; static long hcap = 0;
static double group_cross(long ne, uint64_t *k1, uint64_t *k2, double *v) {
    long need = 4; while (need < 2 * ne + 4) need *= 2;
    if (need > hcap) { hcap = need; hk1 = realloc(hk1, 8 * hcap); hk2 = realloc(hk2, 8 * hcap); hs = realloc(hs, 8 * hcap); hq = realloc(hq, 8 * hcap); hu = realloc(hu, hcap); }
    memset(hu, 0, need);
    double tot = 0;
    for (long e = 0; e < ne; e++) {
        uint64_t h = (k1[e] * 0x9E3779B97F4A7C15ULL ^ k2[e]) & (need - 1);
        while (hu[h] && (hk1[h] != k1[e] || hk2[h] != k2[e])) h = (h + 1) & (need - 1);
        if (!hu[h]) { hu[h] = 1; hk1[h] = k1[e]; hk2[h] = k2[e]; hs[h] = 0; hq[h] = 0; }
        hs[h] += v[e]; hq[h] += v[e] * v[e];
    }
    for (long h = 0; h < need; h++) if (hu[h]) tot += hs[h] * hs[h] - hq[h];
    return tot;
}

static struct { double D2, diag, same, twin, res, rest, lastD; long ntw, nedge; } VT;
#define GN 8192
static double gtab[GN + 1];   /* g(w) = integral_0^1 (phi(x+w) - phi(x))^2 dx, w in [0,1] (midpoint rule, 2^16 nodes) */
static double phid(double f) { f -= floor(f); double g = P * f - A_; if (g < 0) g = 0; if (g > 1) g = 1; return (g - f) / P; }
static void gtab_init(void) { int M = 1 << 16; for (int k = 0; k <= GN; k++) { double w = (double)k / GN, s = 0; for (int j = 0; j < M; j++) { double x = (j + 0.5) / M; double d = phid(x + w) - phid(x); s += d * d; } gtab[k] = s / M; } }
static double gfun(double w) { w -= floor(w); double u = w * GN; int k = (int)u; if (k >= GN) k = GN - 1; double r = u - k; return gtab[k] * (1 - r) + gtab[k + 1] * r; }
static double VT_g = 0, VT_qv = 0;
static double VT_lin = 0, VT_curv = 0, VT_W0 = 0; static long LOGV = 0;
#include <math.h>
static piece *cur, *nxt; static long cap_ = 0;
static void ensure(long n) {
    if (n <= cap_) return;
    long c = cap_ ? cap_ : 1024; while (c < n) c *= 2;
    cur = realloc(cur, sizeof(piece) * c); nxt = realloc(nxt, sizeof(piece) * c); cap_ = c;
}
static void print_big_hex(FILE *f, const big *b) {
    fprintf(f, "%llx", (unsigned long long)b->v[b->n - 1]);
    for (int i = b->n - 2; i >= 0; i--) fprintf(f, "%016llx", (unsigned long long)b->v[i]);
}

int main(int argc, char **argv) {
    if (argc < 7) { fprintf(stderr, "usage: p s a A B TMAX [log_every] [dump_t]\n"); return 1; }
    P = atoi(argv[1]); S = atoi(argv[2]); A_ = atoi(argv[3]); B_ = A_ + 1;
    uint64_t A = strtoull(argv[4], 0, 10), B = strtoull(argv[5], 0, 10);
    long TMAX = atol(argv[6]); long LOG = argc > 7 ? atol(argv[7]) : 1000; long DUMP = argc > 8 ? atol(argv[8]) : -1; LOGV = argc > 9 ? atol(argv[9]) : 0;
    /* powers of p mod 2^(64 FL) */
    memset(powlo, 0, sizeof powlo); powlo[0][0] = 1;
    for (int i = 1; i <= JMAX; i++) {
        u128 carry = 0;
        for (int k = 0; k < FL; k++) { u128 tt = (u128)powlo[i - 1][k] * P + carry; powlo[i][k] = (uint64_t)tt; carry = tt >> 64; }
    }
    gtab_init();
    ensure(4);
    long n = 1; cur[0].L.X = big_from_u64(A); cur[0].L.tb = -1; cur[0].R.X = big_from_u64(B); cur[0].R.tb = -1;
    long peak = 1; clock_t c0 = clock();
    uint64_t FLf[FL], FRf[FL];
    piece *last = NULL; long nlast = 0; long tlast = -1;
    double Wsum = 0;
    /* step 0 done separately: the initial piece [A/q, B/q] may span many cells (the s <= 1 cap holds only after
       the first cut). Exact: compare x = A/q with (p k + e)/p via p A vs q (p k + e) in 128-bit. */
    {
        uint64_t q = (uint64_t)1 << S; long kA = (long)(A / q), kB = (long)(B / q);
        long m = 0; ensure((kB - kA + 4) * 2);
        /* cur endpoint value as numerator over p q: curN; initial L = A/q -> p A */
        u128 curN = (u128)P * A, RN = (u128)P * B; int curIsInit = 1; endp curE = cur[0].L;
        for (long k = kA - 1; k <= kB; k++) {
            if (k < 0) continue;
            u128 lo = (u128)q * ((u128)P * k + A_), hi = (u128)q * ((u128)P * k + B_);
            if (hi <= curN || lo >= RN) continue;
            if (curN <= lo) { piece pc; pc.L = curE; big kb = big_from_u64((uint64_t)k); pc.R = new_edge(&kb, A_, 0, 0); big_free(&kb); nxt[m++] = pc; }
            else if (!curIsInit) big_free(&curE.X);
            else big_free(&curE.X);
            big kb = big_from_u64((uint64_t)k); curE = new_edge(&kb, B_, 0, 0); big_free(&kb); curN = hi; curIsInit = 0;
            if (curN > RN) break;
        }
        if (curN <= RN) { piece pc; pc.L = curE; pc.R = cur[0].R; nxt[m++] = pc; }
        else { big_free(&curE.X); big_free(&cur[0].R.X); }
        piece *tmp = cur; cur = nxt; nxt = tmp; n = m; peak = n;
        if (LOG == 1) printf("STEP 0 %ld 0\n", n);
    }
    for (long t = 1; t <= TMAX; t++) {
        ensure(2 * n + 2);
        long m = 0; double W = 0;

        {   /* ---- Build 307 decomposition of Delta_t^2 over the pieces alive entering step t ---- */
            static uint64_t *K1, *K2; static double *V; static long vcap = 0;
            if (2 * n > vcap) { vcap = 2 * n + 16; K1 = realloc(K1, 8 * vcap); K2 = realloc(K2, 8 * vcap); V = realloc(V, 8 * vcap); }
            double D = 0, diag = 0, same = 0, twin = 0, eqfix = 0; long ntw = 0;
            uint64_t prevR[FL]; double prevphiR = 0;
            for (long i = 0; i < n; i++) {
                frac_of(&cur[i].L, (int)t, FLf); frac_of(&cur[i].R, (int)t, FRf);
                double pl = phi_of(FLf), pr = phi_of(FRf);
                VT_g += gfun(fdbl(FRf) - fdbl(FLf));
                D += pr - pl; diag += pr * pr + pl * pl; same += -2 * pr * pl;
                if (fcmp(FLf, FRf) == 0) eqfix += -2 * pr * pl;
                if (i > 0 && is_twin(&cur[i - 1].R, &cur[i].L)) {
                    twin += -2 * prevphiR * pl; ntw++;
                    if (fcmp(prevR, FLf) == 0) eqfix += -2 * prevphiR * pl;
                }
                K1[2 * i] = FLf[FL - 1]; K2[2 * i] = FLf[FL - 2]; V[2 * i] = -pl;
                K1[2 * i + 1] = FRf[FL - 1]; K2[2 * i + 1] = FRf[FL - 2]; V[2 * i + 1] = pr;
                memcpy(prevR, FRf, sizeof prevR); prevphiR = pr;
            }
            double res = group_cross(2 * n, K1, K2, V) - eqfix;
            double D2 = D * D, rest = D2 - diag - same - twin - res;
            VT.D2 += D2; VT.diag += diag; VT.same += same; VT.twin += twin; VT.res += res; VT.rest += rest; VT.ntw += ntw; VT.nedge += 2 * n;
            VT.lastD = D;
        }
        for (long i = 0; i < n; i++) {
            piece pc = cur[i];
            frac_of(&pc.L, (int)t, FLf); frac_of(&pc.R, (int)t, FRf);
            int cl = classify(FLf), cr = classify(FRf);
            int cc = fcmp(FLf, FRf), cross;
            if (cc < 0) cross = 0; else if (cc > 0) cross = 1;
            else cross = (xcmp(&pc.L, &pc.R, (int)t) == 0) ? 0 : 1;   /* equal fractions: width 0 or 1 */
            W += fdbl(FRf) - fdbl(FLf) + (cross ? 1.0 : 0.0);          /* stretched width S_t (reporting only) */
            if (!cross) {
                if (cr == 0 || cl == 2) { nxt[m++] = pc; continue; }
                if (cl == 1 && cr == 1) { big_free(&pc.L.X); big_free(&pc.R.X); continue; }
                big k = floor_of(&pc.L, (int)t);
                if (cl == 0) {                         /* [L, k + a/p] */
                    piece q1; q1.L = pc.L; q1.R = new_edge(&k, A_, (int)t, 0);
                    nxt[m++] = q1;
                    if (cr == 2) { piece q2; q2.L = new_edge(&k, B_, (int)t, 0); q2.R = pc.R; nxt[m++] = q2; }
                    else big_free(&pc.R.X);
                } else {                               /* cl == 1, cr == 2 */
                    big_free(&pc.L.X);
                    piece q2; q2.L = new_edge(&k, B_, (int)t, 0); q2.R = pc.R; nxt[m++] = q2;
                }
                big_free(&k);
            } else {
                if (cl == 2 && cr == 0) { nxt[m++] = pc; continue; }
                big k = floor_of(&pc.L, (int)t);
                endp curL; int Lfree = 0;
                if (cl == 0) { piece q1; q1.L = pc.L; q1.R = new_edge(&k, A_, (int)t, 0); nxt[m++] = q1; curL = new_edge(&k, B_, (int)t, 0); }
                else if (cl == 1) { Lfree = 1; curL = new_edge(&k, B_, (int)t, 0); }
                else { curL = pc.L; }
                if (cr == 0) { piece q; q.L = curL; q.R = pc.R; nxt[m++] = q; }
                else {
                    piece q; q.L = curL; q.R = new_edge(&k, A_, (int)t, 1); nxt[m++] = q;
                    if (cr == 2) { piece q2; q2.L = new_edge(&k, B_, (int)t, 1); q2.R = pc.R; nxt[m++] = q2; }
                    else big_free(&pc.R.X);
                }
                if (Lfree) big_free(&pc.L.X);
                big_free(&k);
            }
        }
        Wsum += W;

        {   double Wp = W * (1 << S) / P;     /* W_{t-1} */
            static double Wprev2 = -1; 
            if (Wp > 0) { VT_lin += VT.lastD / (2 * sqrt(Wp)); VT_curv += VT.lastD * VT.lastD / (8 * Wp * sqrt(Wp)); VT_qv += VT.lastD * VT.lastD / (4 * Wp); }
            if (t == 1) VT_W0 = Wp;
            if (LOGV > 0 && t % LOGV == 0) printf("V t=%ld n=%ld W=%.10g D=%.4g cumD2=%.6g diag=%.6g same=%.6g twin=%.6g res=%.6g rest=%.6g lin=%.6g curv=%.6g\n", t, n, Wp, VT.lastD, VT.D2, VT.diag, VT.same, VT.twin, VT.res, VT.rest, VT_lin, VT_curv);
            (void)Wprev2;
        }
        piece *tmp = cur; cur = nxt; nxt = tmp; n = m;
        if (n > peak) peak = n;
        if (LOG == 1) printf("STEP %ld %ld %.9f\n", t, n, W * (1 << S) / P);
        else if (LOG > 0 && t % LOG == 0) { printf("PROG t=%ld n=%ld peak=%ld Wprev=%.4f cpu=%.1fs\n", t, n, peak, W * (1 << S) / P, (double)(clock() - c0) / CLOCKS_PER_SEC); fflush(stdout); }
        if (t == DUMP) {
            for (long i = 0; i < n; i++) {
                printf("DUMP %ld ", t); print_big_hex(stdout, &cur[i].L.X); printf(" %ld ", t - cur[i].L.tb);
                print_big_hex(stdout, &cur[i].R.X); printf(" %ld\n", t - cur[i].R.tb);
            }
        }
        if (n == 0) {
            printf("VSUM T=%ld W0=%.12g sqrtW0=%.12g sumD2=%.10g diag=%.10g same=%.10g twin=%.10g res=%.10g rest=%.10g ntwinpairs=%ld edgesteps=%ld lin=%.10g curv=%.10g qv=%.10g gbase=%.10g\n", t, VT_W0, sqrt(VT_W0), VT.D2, VT.diag, VT.same, VT.twin, VT.res, VT.rest, VT.ntw, VT.nedge, VT_lin, VT_curv, VT_qv, VT_g);
            printf("EXTINCT %ld peak %ld cpu %.2fs\n", t, peak, (double)(clock() - c0) / CLOCKS_PER_SEC);
            for (long i = 0; i < nlast; i++) {
                printf("LAST t=%ld ", tlast); print_big_hex(stdout, &last[i].L.X); printf(" %ld ", tlast - last[i].L.tb);
                print_big_hex(stdout, &last[i].R.X); printf(" %ld\n", tlast - last[i].R.tb);
            }
            return 0;
        }
        /* keep a copy of the current survivors if few (for the last-survivor report) */
        if (n <= 4) {
            for (long i = 0; i < nlast; i++) { big_free(&last[i].L.X); big_free(&last[i].R.X); }
            last = realloc(last, sizeof(piece) * n); nlast = n; tlast = t;
            for (long i = 0; i < n; i++) { last[i].L.X = big_copy(&cur[i].L.X); last[i].L.tb = cur[i].L.tb; last[i].R.X = big_copy(&cur[i].R.X); last[i].R.tb = cur[i].R.tb; }
        }
    }
    printf("ALIVE %ld n %ld peak %ld cpu %.2fs\n", TMAX, n, peak, (double)(clock() - c0) / CLOCKS_PER_SEC);
    return 0;
}
