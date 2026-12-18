/* Build 467 E2: park-capped B_5 pure cone.  Copied from Build 358's cone_binges358_b5.c (read-only source) with ONE addition:
   a node is dropped (with its whole subtree) the moment the word ends in a PARK: a 4-periodic run of length >= 4 (CAP + 1)
   (so CAP + 1 consecutive identical laps, any alignment) whose lap is a rotation of a positive-cycle word
   37 = lLLH, 31 = LLlH, 61 = lllH  (letters: H = 0, L = 2, l = L' = 3).  CAP = 1 bans 2 laps (429's park definition: park-free),
   CAP = 2 bans 3 laps, CAP = 1000 disables (must reproduce 358 exactly; lethal/regression control).
   State threaded through dfs / ff / ffl: pk = last 4 letters (8 bits) | period-4 run length << 8.
   Usage: parkcone467 KMAX MCAP D0 CAP */
/* Build 358: cone_binges358_b5.c = the B_5 port (H z/2 on even; L (5z+1)/4 on 3 mod 4; L' (5z+3)/4 on 1 mod 4; U counts 5s;
   pure cone 5^U >= 2^Kb tested exactly with FL[U] = floor(U log2 5)).  Letter codes: 0 = H, 2 = L, 3 = L' (code 1 unused).
   Derived from cone_binges358.c = Build 328's fastcone328.c, node for node, instrumented with long-step and binge counters.
   Per node: nl = #L + #L' (total long steps), nb = number of binges (maximal runs of L/L'), inb = last letter long.
   Per weight w: maxL[w], maxB[w], maxLB[w][b] (max long steps among nodes with exactly b binges), maxP[w] (pure single binge from
   the root = Build 319's M), node counts by binge number, record witness words.
   ORIGINAL HEADER: Build 328: fastcone328.c -- Build 316's pure excursion cone of B_{3,2} with exact zero-cost fast-forwarding.
   Letters (B_{3,2}, p = 3):  H  z even      -> z/2          (1 bit, U += 0)
                              S  z = 1 mod 4 -> (3z + 1)/4   (2 bits, U += 1)
                              L  z = 3 mod 8 -> (9z + 5)/8   (3 bits, U += 2)
                              L' z = 7 mod 8 -> (9z + 9)/8   (3 bits, U += 2)
   Node = word W: canonical residue r_W in [0, 2^Kb) (Kb = consumed bits), exact state z = R^m(r_W), U, weight w = S2(r_W).
   Child by letter c reads one bit block b (width 1, 2, 3, 3): R^m(r_W + 2^Kb b) = z + 3^U b; w += popcount(b).
   PURE CONE (Build 316, = the 2^32 cone up to 75,234 bits): keep a node iff 3^U >= 2^Kb, tested EXACTLY with the integer table
   FL[U] = floor(U log2 3) = bitlength(3^U) - 1  (2^Kb <= 3^U  <=>  Kb <= FL[U]; no floating point, no ambiguity).
   Exhaust every node with w <= KMAX.
   FAST-FORWARD (exact): at w == KMAX only b = 0 is allowed; for each z exactly one letter has b = 0 (H if z even, S if z = 1 mod 4,
   L if z = 3 mod 8, L' if z = 7 mod 8), and the child's state is R_{3,2}(z): the integer z just walks its own orbit.  The engine runs
   that walk in a tight loop, counting every node while the cone holds, with no branching and no 3^U b products.
   LOW-WORD fast-forward: a weight-KMAX child is not even built as a big integer; its walk runs on z mod 2^64 with tracked validity
   (each step costs sh valid bits), falling back to the exact big walk if validity runs out before the cone breaks.
   Small-limb arithmetic: z < 2*3^U (+ tiny), so every operation runs on plen(3^(U+2)) + 1 limbs.
   Compile with -DGHOST for the positive-ghost lethal control.
   Usage: fastcone328 KMAX MCAP D0 [noff]     (noff = 1 disables the fast-forward, for the cross-check)  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define NT 64
#define NL 16
#define MMAX 400
typedef struct { uint64_t l[NL]; } big;
static big PU[2 * MMAX + 8]; static int PLEN[2 * MMAX + 8], FL[2 * MMAX + 8];
static int KMAX, MCAP, D0, NOFF = 0, CAP = 1000; static unsigned char ROT[256];
static inline uint32_t pstep(uint32_t pk, int c, int mnew) { uint32_t win = pk & 0xFF, per = pk >> 8; int old = (win >> 6) & 3;
  per = (mnew > 4 && c == old) ? per + 1 : 0; win = ((win << 2) | (uint32_t)c) & 0xFF; return win | (per << 8); }
static inline int parked(uint32_t pk, int mnew) { return mnew >= 4 && (int)(pk >> 8) >= 4 * CAP && ROT[pk & 0xFF]; }
#ifdef GHOST
static const int64_t CC[4] = {0, 1, 5, -7};   /* lethal control: L' = (9z - 7)/8 has the positive fixed point z = 7 */
#else
static const int64_t CC[4] = {0, 0, 1, 3};
#endif
static inline void mul_addc(big *d, const big *a, uint64_t m, int64_t add, int n);
#define NBC 48
#define WC 40
typedef struct { unsigned long long cnt_m[MMAX + 2], cnt_w[256], capped, ffnodes, fflow, ffbig; int emin[MMAX + 2], maxd_w[256]; int path[MMAX + 2], deep[MMAX + 2], deepw, deepm, maxlimb;
  int maxL[WC], maxB[WC], maxLB[WC][NBC + 1], maxP[WC], Lm[WC], Bm[WC]; unsigned long long cntB[WC][NBC + 1]; int Lpath[WC][MMAX + 2], Bpath[WC][MMAX + 2]; } stats;
static stats ST[NT];
static inline void mul_add_n(big *d, const big *a, uint64_t m, uint64_t add, int n) {
    unsigned __int128 c = add;
    for (int i = 0; i < n; i++) { c += (unsigned __int128)a->l[i] * m; d->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow n=%d\n", n); exit(2); }
    for (int i = n; i < NL; i++) d->l[i] = 0;
}
static inline void add_n(big *a, const big *b, int n) {
    unsigned __int128 c = 0;
    for (int i = 0; i < n; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow2\n"); exit(2); }
}
static inline void shr_n(big *a, int s, int n) {
    for (int i = 0; i < n - 1; i++) a->l[i] = (a->l[i] >> s) | (a->l[i + 1] << (64 - s));
    a->l[n - 1] >>= s;
}
static inline void mul_addc(big *d, const big *a, uint64_t m, int64_t add, int n) {
    if (add >= 0) { mul_add_n(d, a, m, (uint64_t)add, n); return; }
    mul_add_n(d, a, m, 0, n); uint64_t br = (uint64_t)(-add);
    for (int i = 0; i < n && br; i++) { uint64_t o = d->l[i]; d->l[i] = o - br; br = (o < br); }
    if (br) { fprintf(stderr, "negative\n"); exit(2); }
}
static inline void visit(stats *S, int m, int w, int nl, int nb) {
    S->cnt_m[m]++; S->cnt_w[w]++;
    { int bb = nb > NBC ? NBC : nb; S->cntB[w][bb]++;
      if (nl > S->maxLB[w][bb]) S->maxLB[w][bb] = nl;
      if (nl == m && nb == 1 && nl > S->maxP[w]) S->maxP[w] = nl;
      if (nl > S->maxL[w] || (nl == S->maxL[w] && m < S->Lm[w])) { S->maxL[w] = nl; S->Lm[w] = m; memcpy(S->Lpath[w], S->path, sizeof(int) * m); }
      if (nb > S->maxB[w] || (nb == S->maxB[w] && m < S->Bm[w])) { S->maxB[w] = nb; S->Bm[w] = m; memcpy(S->Bpath[w], S->path, sizeof(int) * m); } }
    if (w < S->emin[m]) S->emin[m] = w;
    if (m > S->maxd_w[w]) S->maxd_w[w] = m;
    if (m > S->deepm || (m == S->deepm && w < S->deepw)) { S->deepm = m; S->deepw = w; memcpy(S->deep, S->path, sizeof(int) * m); }
}
typedef struct { int m, U, w, Kb, nl, nb, inb; uint32_t pk; big z; int path[64]; } fnode;
static fnode *FR; static long nFR = 0, capFR = 0; static int COLLECT = 0;
/* fast-forward: node (m, U, Kb, z) at weight w == KMAX, already visited; walk its own orbit */
static void ff(stats *S, int m, int U, int Kb, big z, int nl, int nb, int inb, uint32_t pk) {
    S->ffbig++;
    for (;;) {
        if (m >= MCAP) { S->capped++; return; }
        uint64_t z8 = z.l[0] & 7; int c, dU, sh;
        if (!(z8 & 1)) { c = 0; dU = 0; sh = 1; } else { c = ((z8 & 3) == 3) ? 2 : 3; dU = 1; sh = 2; }
        int U2 = U + dU, K2 = Kb + sh;
        if (K2 > FL[U2]) return;                      /* cone breaks: the walk leaves E */
        pk = pstep(pk, c, m + 1); if (parked(pk, m + 1)) return;   /* park cap */
        int n = PLEN[U2 + 2] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        if (n > S->maxlimb) S->maxlimb = n;
        if (c == 0) shr_n(&z, 1, n);
        else { big u; mul_addc(&u, &z, 5, CC[c], n); shr_n(&u, sh, n); z = u; }
        S->path[m] = c; m++; U = U2; Kb = K2;
        if (c >= 2) { nl++; if (!inb) nb++; inb = 1; } else inb = 0;
        if (Kb > 75000) { fprintf(stderr, "K_bits > 75000\n"); exit(4); }
        visit(S, m, KMAX, nl, nb); S->ffnodes++;
    }
}
/* LOW-WORD fast-forward (exact): the walk from a weight-KMAX node only reads the low bits of z.  zl = z mod 2^v (v valid bits).
   Each step needs the 3 low bits and consumes sh bits of validity.  Dry run first; if validity would drop below 3 before the
   cone breaks, return 0 (nothing counted) and the caller falls back to the big-integer walk.  On success commit the counts. */
static int ffl(stats *S, int m, int U, int Kb, uint64_t zl, int v, int nl, int nb, int inb, uint32_t pk) {
    int lets[MMAX + 2]; int j = 0, mm = m, UU = U, KK = Kb;
    for (;;) {
        if (mm >= MCAP) return 0;                     /* let the big path handle the cap bookkeeping */
        if (v < 3) return 0;
        uint64_t z8 = zl & 7; int c, dU, sh;
        if (!(z8 & 1)) { c = 0; dU = 0; sh = 1; } else { c = ((z8 & 3) == 3) ? 2 : 3; dU = 1; sh = 2; }
        int U2 = UU + dU, K2 = KK + sh;
        if (K2 > FL[U2]) break;
        pk = pstep(pk, c, mm + 1); if (parked(pk, mm + 1)) break;
        if (c == 0) zl >>= 1; else zl = (5 * zl + (uint64_t)CC[c]) >> sh;   /* exact mod 2^(v - sh) */
        v -= sh; lets[j++] = c; mm++; UU = U2; KK = K2;
        if (KK > 75000) { fprintf(stderr, "K_bits > 75000\n"); exit(4); }
    }
    for (int i = 0; i < j; i++) { S->path[m + i] = lets[i]; if (lets[i] >= 2) { nl++; if (!inb) nb++; inb = 1; } else inb = 0; visit(S, m + i + 1, KMAX, nl, nb); }
    S->ffnodes += j; S->fflow++;
    return 1;
}
static void dfs(stats *S, int m, int U, int Kb, const big *z, int w, int nl, int nb, int inb, uint32_t pk) {
    if (COLLECT && m == D0) {
        if (nFR == capFR) { capFR = capFR ? 2 * capFR : 1024; FR = realloc(FR, capFR * sizeof(fnode)); }
        FR[nFR].m = m; FR[nFR].U = U; FR[nFR].w = w; FR[nFR].Kb = Kb; FR[nFR].nl = nl; FR[nFR].nb = nb; FR[nFR].inb = inb; FR[nFR].pk = pk; FR[nFR].z = *z; memcpy(FR[nFR].path, S->path, sizeof(int) * m); nFR++;
        return;
    }
    visit(S, m, w, nl, nb);
    if (!NOFF && w == KMAX && !COLLECT) { ff(S, m, U, Kb, *z, nl, nb, inb, pk); return; }
    if (m >= MCAP) { S->capped++; return; }
    uint64_t z8 = z->l[0] & 7, ipu = (U & 1) ? 3 : 1;     /* 3^U mod 8 is 1 or 3, its own inverse */
    (void)ipu;
    for (int c = 0; c < 4; c++) {
        uint64_t b; int dU, sh;
        if (c == 1) continue;                            /* no S letter on B_5 */
        if (c == 0) { b = z8 & 1; dU = 0; sh = 1; }
        else { b = ((c == 2 ? 3 : 1) + 8 - z8) & 3; dU = 1; sh = 2; }   /* 5^U = 1 mod 4 */
        int w2 = w + __builtin_popcountll(b);
        if (w2 > KMAX) continue;                         /* prefilter from z & 7 and 3^U mod 8 only */
        int U2 = U + dU, K2 = Kb + sh;
        if (K2 > FL[U2]) continue;                       /* exact pure-cone test */
        int nl2 = nl, nb2 = nb, inb2 = 0; if (c >= 2) { nl2++; if (!inb) nb2++; inb2 = 1; }
        uint32_t pk2 = pstep(pk, c, m + 1); if (parked(pk2, m + 1)) continue;   /* park cap */
        if (K2 > 75000) { fprintf(stderr, "K_bits > 75000\n"); exit(4); }
        if (!NOFF && w2 == KMAX && m + 1 < MCAP) {
            uint64_t tl = z->l[0] + PU[U].l[0] * b, ul; int v;    /* (z + 3^U b) mod 2^64, exact */
            if (c == 0) { ul = tl >> 1; v = 63; } else { ul = (5 * tl + (uint64_t)CC[c]) >> sh; v = 64 - sh; }
            S->path[m] = c; visit(S, m + 1, KMAX, nl2, nb2);
            if (ffl(S, m + 1, U2, K2, ul, v, nl2, nb2, inb2, pk2)) continue;
            /* fallback: build the child exactly and walk with big integers (the child itself is already visited) */
            int n = PLEN[U2 + 2] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
            big t = *z; big pb; mul_add_n(&pb, &PU[U], b, 0, n); add_n(&t, &pb, n); big u;
            if (c == 0) { u = t; shr_n(&u, 1, n); } else { mul_addc(&u, &t, 5, CC[c], n); shr_n(&u, sh, n); }
            ff(S, m + 1, U2, K2, u, nl2, nb2, inb2, pk2); continue;
        }
        int n = PLEN[U2 + 2] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        big t = *z;
        if (b) { big pb; if ((b & (b - 1)) == 0) { int s = __builtin_ctzll(b); pb = PU[U]; if (s) { /* shift left by s */
                      for (int i = n - 1; i > 0; i--) pb.l[i] = (pb.l[i] << s) | (pb.l[i - 1] >> (64 - s)); pb.l[0] <<= s; } }
                 else mul_add_n(&pb, &PU[U], b, 0, n);
                 add_n(&t, &pb, n); }
        big u;
        if (c == 0) { u = t; shr_n(&u, 1, n); }
        else { mul_addc(&u, &t, 5, CC[c], n); if (u.l[0] & ((1u << sh) - 1)) { fprintf(stderr, "not divisible\n"); exit(3); } shr_n(&u, sh, n); }
        S->path[m] = c;
        dfs(S, m + 1, U2, K2, &u, w2, nl2, nb2, inb2, pk2);
    }
}
int main(int argc, char **argv) {
    KMAX = atoi(argv[1]); MCAP = atoi(argv[2]); D0 = atoi(argv[3]); CAP = argc > 4 ? atoi(argv[4]) : 1000; NOFF = argc > 5 ? atoi(argv[5]) : 0;
    { const char *cyc[3] = {"3220", "2230", "3330"};   /* 37 = lLLH, 31 = LLlH, 61 = lllH as codes (oldest first) */
      for (int k = 0; k < 3; k++) for (int r = 0; r < 4; r++) { int w = 0; for (int j = 0; j < 4; j++) w = (w << 2) | (cyc[k][(r + j) % 4] - '0'); ROT[w] = 1; } }
    memset(&PU[0], 0, sizeof(big)); PU[0].l[0] = 1; PLEN[0] = 1; FL[0] = 0;
    for (int i = 1; i < 2 * MMAX + 8; i++) {
        int n = PLEN[i - 1] + 1; if (n > NL) n = NL;
        unsigned __int128 c = 0; for (int j = 0; j < NL; j++) { c += (unsigned __int128)PU[i - 1].l[j] * 5; PU[i].l[j] = (uint64_t)c; c >>= 64; }
        if (c) { PLEN[i] = 99; FL[i] = FL[i - 1]; continue; }   /* beyond NL limbs: unusable (guarded by the limb check) */
        int L = NL; while (L > 1 && !PU[i].l[L - 1]) L--; PLEN[i] = L;
        FL[i] = 64 * (L - 1) + 63 - __builtin_clzll(PU[i].l[L - 1]);   /* bitlength - 1 = floor(i log2 3) */
        (void)n;
    }
    for (int t = 0; t < NT; t++) { memset(&ST[t], 0, sizeof(stats)); for (int i = 0; i <= MMAX; i++) ST[t].emin[i] = 1 << 30; for (int i = 0; i < 256; i++) ST[t].maxd_w[i] = -1; for (int i = 0; i < WC; i++) { ST[t].maxL[i] = ST[t].maxB[i] = ST[t].maxP[i] = -1; ST[t].Lm[i] = ST[t].Bm[i] = 1 << 30; for (int b = 0; b <= NBC; b++) ST[t].maxLB[i][b] = -1; } }
    big z; memset(&z, 0, sizeof z);
    double t0 = omp_get_wtime();
    COLLECT = 1; dfs(&ST[0], 0, 0, 0, &z, 0, 0, 0, 0, 0); COLLECT = 0;
    fprintf(stderr, "frontier at depth %d: %ld nodes\n", D0, nFR);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nFR; i++) {
        int t = omp_get_thread_num(); stats *S = &ST[t];
        memcpy(S->path, FR[i].path, sizeof(int) * FR[i].m);
        dfs(S, FR[i].m, FR[i].U, FR[i].Kb, &FR[i].z, FR[i].w, FR[i].nl, FR[i].nb, FR[i].inb, FR[i].pk);
    }
    double dt = omp_get_wtime() - t0;
    static stats M; memset(&M, 0, sizeof M); for (int i = 0; i <= MMAX; i++) M.emin[i] = 1 << 30; for (int i = 0; i < 256; i++) M.maxd_w[i] = -1; for (int i = 0; i < WC; i++) { M.maxL[i] = M.maxB[i] = M.maxP[i] = -1; M.Lm[i] = M.Bm[i] = 1 << 30; for (int b = 0; b <= NBC; b++) M.maxLB[i][b] = -1; }
    for (int t = 0; t < NT; t++) {
        stats *S = &ST[t];
        for (int i = 0; i <= MMAX; i++) { M.cnt_m[i] += S->cnt_m[i]; if (S->emin[i] < M.emin[i]) M.emin[i] = S->emin[i]; }
        for (int i = 0; i < 256; i++) { M.cnt_w[i] += S->cnt_w[i]; if (S->maxd_w[i] > M.maxd_w[i]) M.maxd_w[i] = S->maxd_w[i]; }
        for (int i = 0; i < WC; i++) { for (int b = 0; b <= NBC; b++) { M.cntB[i][b] += S->cntB[i][b]; if (S->maxLB[i][b] > M.maxLB[i][b]) M.maxLB[i][b] = S->maxLB[i][b]; }
            if (S->maxP[i] > M.maxP[i]) M.maxP[i] = S->maxP[i];
            if (S->maxL[i] > M.maxL[i] || (S->maxL[i] == M.maxL[i] && S->Lm[i] < M.Lm[i])) { M.maxL[i] = S->maxL[i]; M.Lm[i] = S->Lm[i]; memcpy(M.Lpath[i], S->Lpath[i], sizeof(int) * S->Lm[i]); }
            if (S->maxB[i] > M.maxB[i] || (S->maxB[i] == M.maxB[i] && S->Bm[i] < M.Bm[i])) { M.maxB[i] = S->maxB[i]; M.Bm[i] = S->Bm[i]; memcpy(M.Bpath[i], S->Bpath[i], sizeof(int) * S->Bm[i]); } }
        M.capped += S->capped; M.ffnodes += S->ffnodes; M.fflow += S->fflow; M.ffbig += S->ffbig; if (S->maxlimb > M.maxlimb) M.maxlimb = S->maxlimb;
        if (S->deepm > M.deepm || (S->deepm == M.deepm && S->deepw < M.deepw)) { M.deepm = S->deepm; M.deepw = S->deepw; memcpy(M.deep, S->deep, sizeof(int) * S->deepm); }
    }
    unsigned long long tot = 0; for (int w = 0; w <= KMAX; w++) tot += M.cnt_w[w];
    printf("parkcone467 CAP %d KMAX %d MCAP %d D0 %d fastforward %s threads %d  pure cone exact (FL table)  capped %llu  ffnodes %llu (low-word walks %llu, big walks %llu)  maxlimbs %d  wall %.1f s  rate %.1f M nodes/s\n",
           CAP, KMAX, MCAP, D0, NOFF ? "OFF" : "ON", omp_get_max_threads(), M.capped, M.ffnodes, M.fflow, M.ffbig, M.maxlimb, dt, tot / dt / 1e6);
    unsigned long long cum = 0; int emx = -1;
    printf("# K  nodes_w=K  nodes_<=K  Emax(K)\n");
    for (int w = 0; w <= KMAX; w++) { cum += M.cnt_w[w]; if (M.maxd_w[w] > emx) emx = M.maxd_w[w]; printf("W %d %llu %llu %d\n", w, M.cnt_w[w], cum, emx); }
    printf("# m  nodes  emin(m)\n");
    for (int m = 0; m <= M.deepm; m++) printf("M %d %llu %d\n", m, M.cnt_m[m], M.emin[m]);
    printf("deepest m = %d weight %d word ", M.deepm, M.deepw);
    for (int i = 0; i < M.deepm; i++) putchar("H?Ll"[M.deep[i]]);
    printf("\n");
    printf("# per weight w (exactly w): maxP (pure binge from root), maxL (total long steps), maxB (binges), then LB b:maxL for each binge count b\n");
    for (int w = 0; w <= KMAX && w < WC; w++) {
        printf("BW %d P %d L %d B %d LB", w, M.maxP[w], M.maxL[w], M.maxB[w]);
        for (int b = 0; b <= NBC; b++) if (M.maxLB[w][b] >= 0) printf(" %d:%d", b, M.maxLB[w][b]);
        printf(" CNT"); for (int b = 0; b <= NBC; b++) if (M.cntB[w][b]) printf(" %d:%llu", b, M.cntB[w][b]);
        printf("\n");
        printf("LW %d m %d ", w, M.Lm[w]); if (M.Lm[w] <= MMAX) for (int i = 0; i < M.Lm[w]; i++) putchar("H?Ll"[M.Lpath[w][i]]); printf("\n");
        printf("BWW %d m %d ", w, M.Bm[w]); if (M.Bm[w] <= MMAX) for (int i = 0; i < M.Bm[w]; i++) putchar("H?Ll"[M.Bpath[w][i]]); printf("\n");
    }
    return 0;
}
