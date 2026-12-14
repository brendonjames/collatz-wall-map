/* Build 303: exhaust the weight-capped 4-child excursion tree E_64 of B_{p,2}  (p = 3: the real map; p = 5: control).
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
   Usage: exctree303 p Kmax MCAP  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#define NL 24
#define MMAX 400
typedef struct { uint64_t l[NL]; } big;
static big PU[2 * MMAX + 4];
static int P, KMAX, MCAP, cc[4];
static int64_t slo[4], shi[4];
static unsigned long long cnt_m[MMAX + 2], cnt_w[256], ambiguous = 0, capped = 0;
static int emin[MMAX + 2], maxd_w[256];
static int path[MMAX + 2], deep[MMAX + 2], deepw = 0, deepm = 0;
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
static void dfs(int m, int U, const big *z, int w, int64_t lo, int64_t hi) {
    cnt_m[m]++; cnt_w[w]++;
    if (w < emin[m]) emin[m] = w;
    if (m > maxd_w[w]) maxd_w[w] = m;
    if (m > deepm || (m == deepm && w < deepw)) { deepm = m; deepw = w; memcpy(deep, path, sizeof(int) * m); }
    if (m >= MCAP) { capped++; return; }
    uint64_t z8 = z->l[0] & 7, pu = PU[U].l[0] & 7, ipu = inv_mod8(pu);
    for (int c = 0; c < 4; c++) {
        int64_t nlo = lo + slo[c], nhi = hi + shi[c];
        if (nhi < 0) continue;
        if (nlo < 0) ambiguous++;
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
        path[m] = c;
        dfs(m + 1, U + dU, &u, w2, nlo, nhi);
    }
}
int main(int argc, char **argv) {
    P = atoi(argv[1]); KMAX = atoi(argv[2]); MCAP = argc > 3 ? atoi(argv[3]) : 300;
    if (P == 3) { cc[1] = 1; cc[2] = 5; cc[3] = 9; } else { cc[1] = 3; cc[2] = 5; cc[3] = 1; }
    long double r[4] = { 0.5L, (64.0L * P + cc[1]) / 256.0L, (64.0L * P * P + cc[2]) / 512.0L, (64.0L * P * P + cc[3]) / 512.0L };
    for (int c = 0; c < 4; c++) { long double v = log2l(r[c]) * 17592186044416.0L; slo[c] = (int64_t)floorl(v); shi[c] = slo[c] + 1; }
    slo[0] = shi[0] = -17592186044416LL;   /* H slope is exactly -1 */
    memset(&PU[0], 0, sizeof(big)); PU[0].l[0] = 1;
    for (int i = 1; i <= 2 * MCAP + 2; i++) mul_add(&PU[i], &PU[i - 1], P, 0);
    for (int i = 0; i <= MMAX; i++) emin[i] = 1 << 30;
    for (int i = 0; i < 256; i++) maxd_w[i] = -1;
    big z; memset(&z, 0, sizeof z);
    dfs(0, 0, &z, 0, 0, 0);
    printf("p %d Kmax %d MCAP %d  slopes(scaled 2^44) H %lld S %lld L %lld L' %lld  ambiguous %llu capped %llu\n", P, KMAX, MCAP,
           (long long)slo[0], (long long)slo[1], (long long)slo[2], (long long)slo[3], ambiguous, capped);
    unsigned long long cum = 0; int emx = -1;
    printf("# K  nodes_w=K  nodes_<=K  Emax(K)\n");
    for (int w = 0; w <= KMAX; w++) { cum += cnt_w[w]; if (maxd_w[w] > emx) emx = maxd_w[w]; printf("W %d %llu %llu %d\n", w, cnt_w[w], cum, emx); }
    printf("# m  nodes  emin(m)\n");
    for (int m = 0; m <= deepm; m++) printf("M %d %llu %d\n", m, cnt_m[m], emin[m]);
    printf("deepest m = %d weight %d word ", deepm, deepw);
    for (int i = 0; i < deepm; i++) putchar("HSLl"[deep[i]]);
    printf("\n");
    return 0;
}
