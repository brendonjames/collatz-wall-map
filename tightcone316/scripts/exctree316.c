/* Build 316: exctree303.c with floor Y0 as a parameter (default 2^32) and OpenMP sharding of a depth-D0 frontier.
   Original header follows.
   Build 303: exhaust the weight-capped 4-child excursion tree E_64 of B_{p,2}  (p = 3: the real map; p = 5: control).
   Letters: H  y even        -> y/2                       (1 bit, U += 0)
            S  y = 1 mod 4   -> (p y + cS)/4              (2 bits, U += 1)
            L  y = 3 mod 8   -> (p^2 y + cL)/8            (3 bits, U += 2)
            L' y = 7 mod 8   -> (p^2 y + cL')/8           (3 bits, U += 2)
   p = 3: cS, cL, cL' = 1, 5, 9.   p = 5: 3, 5, 1.
   Node = word W, canonical residue r_W in [0, 2^K), state z = R^m(r_W) exact, U = p-adic count, weight w = S2(r_W).
   R^m(r_W + 2^K b) = z + p^U b, so each letter has exactly one bit block b (width 1, 2, 3, 3); r grows by 2^K b, w by popcount(b).
   Cone E_64: every prefix has sum of perturbed slopes >= 0, slopes = log2 of 1/2, (64p + cS)/256, (64p^2 + cL)/512, (64p^2 + cL')/512.
   Fixed point: each slope stored as floor and floor + 1 at scale 2^44; prune iff upper sum < 0; lower < 0 <= upper counted as ambiguous
   and KEPT (superset, so the exhaustion bound stays sound).
   Usage: exctree316 p Kmax MCAP logY D0   (logY < 0: pure cone p^U >= 2^K)  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define NT 64
#define NL 24
#define MMAX 400
typedef struct { uint64_t l[NL]; } big;
static big PU[2 * MMAX + 4];
static int P, KMAX, MCAP, cc[4];
static int64_t slo[4], shi[4];
typedef struct { unsigned long long cnt_m[MMAX + 2], cnt_w[256], ambiguous, capped; int emin[MMAX + 2], maxd_w[256]; int path[MMAX + 2], deep[MMAX + 2], deepw, deepm; } stats;
static stats ST[NT];
static long double Y0;
static void mul_add(big *d, const big *a, uint64_t m, uint64_t add) {
    unsigned __int128 c = add;
    for (int i = 0; i < NL; i++) { c += (unsigned __int128)a->l[i] * m; d->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow\n"); exit(2); }
}
static void add(big *a, const big *b) {
    unsigned __int128 c = 0;
    for (int i = 0; i < NL; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow2\n"); exit(2); }
}
static void shr(big *a, int s) {
    for (int i = 0; i < NL - 1; i++) a->l[i] = (a->l[i] >> s) | (a->l[i + 1] << (64 - s));
    a->l[NL - 1] >>= s;
}
static uint64_t inv_mod8(uint64_t x) { for (uint64_t y = 1; y < 8; y += 2) if ((x * y) % 8 == 1) return y; return 0; }
typedef struct { int m, U, w; int64_t lo, hi; big z; int path[64]; } fnode;
static fnode *FR; static long nFR = 0, capFR = 0; static int D0 = 0, COLLECT = 0;
static void dfs(stats *S, int m, int U, const big *z, int w, int64_t lo, int64_t hi) {
    if (COLLECT && m == D0) {
        if (nFR == capFR) { capFR = capFR ? 2 * capFR : 1024; FR = realloc(FR, capFR * sizeof(fnode)); }
        FR[nFR].m = m; FR[nFR].U = U; FR[nFR].w = w; FR[nFR].lo = lo; FR[nFR].hi = hi; FR[nFR].z = *z; memcpy(FR[nFR].path, S->path, sizeof(int) * m); nFR++;
        return;
    }
    S->cnt_m[m]++; S->cnt_w[w]++;
    if (w < S->emin[m]) S->emin[m] = w;
    if (m > S->maxd_w[w]) S->maxd_w[w] = m;
    if (m > S->deepm || (m == S->deepm && w < S->deepw)) { S->deepm = m; S->deepw = w; memcpy(S->deep, S->path, sizeof(int) * m); }
    if (m >= MCAP) { S->capped++; return; }
    uint64_t z8 = z->l[0] & 7, pu = PU[U].l[0] & 7, ipu = inv_mod8(pu);
    for (int c = 0; c < 4; c++) {
        int64_t nlo = lo + slo[c], nhi = hi + shi[c];
        if (nhi < 0) continue;
        if (nlo < 0) S->ambiguous++;
        uint64_t b; int width, dU, sh;
        if (c == 0) { b = z8 & 1; width = 1; dU = 0; sh = 1; }
        else if (c == 1) { b = ((1 + 8 - z8) * ipu) & 3; width = 2; dU = 1; sh = 2; }
        else { b = (((c == 2 ? 3 : 7) + 8 - z8) * ipu) & 7; width = 3; dU = 2; sh = 3; }
        (void)width;
        int w2 = w + __builtin_popcountll(b);
        if (w2 > KMAX) continue;
        big t; mul_add(&t, &PU[U], b, 0); add(&t, z);          /* z + p^U b */
        big u;
        if (c == 0) u = t;
        else if (c == 1) mul_add(&u, &t, P, cc[1]);
        else mul_add(&u, &t, P * P, cc[c]);
        if (u.l[0] & ((1u << sh) - 1)) { fprintf(stderr, "not divisible c=%d\n", c); exit(3); }
        shr(&u, sh);
        S->path[m] = c;
        dfs(S, m + 1, U + dU, &u, w2, nlo, nhi);
    }
}
int main(int argc, char **argv) {
    P = atoi(argv[1]); KMAX = atoi(argv[2]); MCAP = argc > 3 ? atoi(argv[3]) : 300;
    int logY = argc > 4 ? atoi(argv[4]) : 32; D0 = argc > 5 ? atoi(argv[5]) : 10;
    Y0 = ldexpl(1.0L, logY < 0 ? 0 : logY);
    if (P == 3) { cc[1] = 1; cc[2] = 5; cc[3] = 9; } else { cc[1] = 3; cc[2] = 5; cc[3] = 1; }
    /* worst-case ratios at y >= Y0: S (pY + cS)/(4Y), L (p^2 Y + cL)/(8Y), L' (p^2 Y + cL')/(8Y); for B_{5,2}'s S, cS = 3 */
    long double r[4] = { 0.5L, (P * Y0 + cc[1]) / (4.0L * Y0), (P * P * Y0 + cc[2]) / (8.0L * Y0), (P * P * Y0 + cc[3]) / (8.0L * Y0) };
    if (logY < 0) { /* PURE cone E_inf: exact ratios p/4, p^2/8, p^2/8 (keep iff p^U >= 2^K); floor-bracketed, ambiguity counted */
        r[1] = P / 4.0L; r[2] = r[3] = P * P / 8.0L; }
    for (int c = 0; c < 4; c++) { long double v = log2l(r[c]) * 17592186044416.0L; slo[c] = (int64_t)floorl(v) - 1; shi[c] = (int64_t)floorl(v) + 2; }
    slo[0] = shi[0] = -17592186044416LL;   /* H slope is exactly -1 */
    memset(&PU[0], 0, sizeof(big)); PU[0].l[0] = 1;
    for (int i = 1; i <= 2 * MCAP + 2; i++) mul_add(&PU[i], &PU[i - 1], P, 0);
    for (int t = 0; t < NT; t++) { memset(&ST[t], 0, sizeof(stats)); for (int i = 0; i <= MMAX; i++) ST[t].emin[i] = 1 << 30; for (int i = 0; i < 256; i++) ST[t].maxd_w[i] = -1; }
    big z; memset(&z, 0, sizeof z);
    /* pass 1: count the top D0 levels and collect the frontier */
    COLLECT = 1; dfs(&ST[0], 0, 0, &z, 0, 0, 0); COLLECT = 0;
    fprintf(stderr, "frontier at depth %d: %ld nodes\n", D0, nFR);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nFR; i++) {
        int t = omp_get_thread_num(); stats *S = &ST[t];
        memcpy(S->path, FR[i].path, sizeof(int) * FR[i].m);
        dfs(S, FR[i].m, FR[i].U, &FR[i].z, FR[i].w, FR[i].lo, FR[i].hi);
    }
    stats *A = &ST[NT - 1]; /* merge into a fresh accumulator */
    static stats M; memset(&M, 0, sizeof M); for (int i = 0; i <= MMAX; i++) M.emin[i] = 1 << 30; for (int i = 0; i < 256; i++) M.maxd_w[i] = -1;
    (void)A;
    for (int t = 0; t < NT; t++) {
        stats *S = &ST[t];
        for (int i = 0; i <= MMAX; i++) { M.cnt_m[i] += S->cnt_m[i]; if (S->emin[i] < M.emin[i]) M.emin[i] = S->emin[i]; }
        for (int i = 0; i < 256; i++) { M.cnt_w[i] += S->cnt_w[i]; if (S->maxd_w[i] > M.maxd_w[i]) M.maxd_w[i] = S->maxd_w[i]; }
        M.ambiguous += S->ambiguous; M.capped += S->capped;
        if (S->deepm > M.deepm || (S->deepm == M.deepm && S->deepw < M.deepw)) { M.deepm = S->deepm; M.deepw = S->deepw; memcpy(M.deep, S->deep, sizeof(int) * S->deepm); }
    }
    printf("p %d Kmax %d MCAP %d Y0 2^%d threads %d  slopes(scaled 2^44, lo) H %lld S %lld L %lld L' %lld  ambiguous %llu capped %llu\n", P, KMAX, MCAP, logY, omp_get_max_threads(),
           (long long)slo[0], (long long)slo[1], (long long)slo[2], (long long)slo[3], M.ambiguous, M.capped);
    unsigned long long cum = 0; int emx = -1;
    printf("# K  nodes_w=K  nodes_<=K  Emax(K)\n");
    for (int w = 0; w <= KMAX; w++) { cum += M.cnt_w[w]; if (M.maxd_w[w] > emx) emx = M.maxd_w[w]; printf("W %d %llu %llu %d\n", w, M.cnt_w[w], cum, emx); }
    printf("# m  nodes  emin(m)\n");
    for (int m = 0; m <= M.deepm; m++) printf("M %d %llu %d\n", m, M.cnt_m[m], M.emin[m]);
    printf("deepest m = %d weight %d word ", M.deepm, M.deepw);
    for (int i = 0; i < M.deepm; i++) putchar("HSLl"[M.deep[i]]);
    printf("\n");
    return 0;
}
