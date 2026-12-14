/* Build 331: gap fold for two-bit weight 4.
 *
 *   2^i (1 + 2^m) = 3^a1 + 3^a2 + 3^a3 + 3^a4,  a1 < a2 < a3 < a4,  m = j - i >= 1.
 *   a1 = v3(1 + 2^m) (the bracket 1 + 3^x + 3^y + 3^z is 1 mod 3), so with Q = (1 + 2^m)/3^a1:
 *
 *        Q * 2^i = 1 + 3^x + 3^y + 3^z,   1 <= x < y < z  (relative exponents).
 *
 * One CLASS = everything the sieve needs to know about m: Q mod every odd prime G in the list (G's 2-clock divides 7776,
 * so 2^m mod G is fixed by m mod 7776), Q mod 3^(k+1) (the 3-adic depth k the class supports), and a label.
 * For a class: leaf E' = the relative exponents <= k exactly (|E'| <= 3); T = sum_{E'} 3^x.
 *   3-adic pin : 2^i = (1 + T) / Q  (mod 3^(k+1))  ->  i = i0 (mod 2*3^k)  (2 generates the units mod 3^n).
 *   split i    : every i mod 7776 in that progression (so 2^i mod G is exact for every listed G).
 *   2-adic     : if i >= N, the bracket is 0 mod 2^N:  S := 3^x + 3^y + 3^z (free part) = -1 - T  (mod 2^N),
 *                3^x mod 2^N depends on x mod 2^(N-2), which divides L = 7776 for N <= 7.
 *   primes     : S = Q 2^i - 1 - T (mod G).
 * Free exponents are residues mod L = 7776 with NO order/size/distinctness constraint (relaxation: every true
 * solution survives).  3-sums use a hash table of all unordered pair sums mod R1 (product of the R1 moduli);
 * hits are verified on the remaining primes.  A class with zero survivors kills every (i in the allowed range, m in
 * the class) at once.
 *
 * usage: fold331 classes.txt N [maxprint]      (N = 2-adic exponent; N = 0 switches the 2-adic test OFF)
 * classes.txt: line "label k Q3 QG..." with QG in the order of PRIMES[] below.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
#ifdef SMALL   /* small-clock build for the 3-power gaps: both clocks of every prime divide 288 / 144 */
#define L 144          /* exponent residues */
#define LI 2592        /* i residues: lcm(2*3^4, 288) */
static const int R1P[] = {5, 7, 13, 17, 19, 37, 73, 97, 193, 577};
#define NR1 10
static const int VP[] = {0};
#define NV 0
#define NMAX2 6
#else
#define L 7776
#define LI 7776
static const int R1P[] = {5, 7, 13, 17, 19, 37, 73, 97, 109, 487};
#define NR1 10
static const int VP[] = {163, 193, 433, 577, 1297, 2593, 3889};
#define NV 7
#define NMAX2 7
#endif
#define NPR (NR1 + NV)
static int PR[NPR];
static int p3[NPR > 0 ? NPR : 1][L], pw2[NPR > 0 ? NPR : 1][LI];
static uint64_t R1, E1[NR1 + 1], p3R[L];
static int N2, MOD2, p3_2[L];
static int dl[7][729];
static uint64_t *HK; static uint32_t *HV; static uint64_t HM;   /* pair hash */
static uint64_t *SK; static uint32_t *SV; static uint64_t SM;   /* single hash */
static uint64_t mulmod(uint64_t a, uint64_t b, uint64_t m) { return (uint64_t)((u128)a * b % m); }
static uint64_t powmod(uint64_t b, uint64_t e, uint64_t m) { uint64_t r = 1 % m; b %= m; while (e) { if (e & 1) r = mulmod(r, b, m); b = mulmod(b, b, m); e >>= 1; } return r; }
static uint64_t hsh(uint64_t k) { k ^= k >> 31; k *= 0x9E3779B97F4A7C15ULL; k ^= k >> 29; return k; }
static void hput(uint64_t *K, uint32_t *V, uint64_t M, uint64_t key, uint32_t v) { uint64_t h = hsh(key) & M; while (K[h]) h = (h + 1) & M; K[h] = key + 1; V[h] = v; }
static long modinv(long a, long m) { long g = m, x = 0, x1 = 1, a1 = a % m; if (a1 < 0) a1 += m; long b = a1; while (b) { long q = g / b, t = g - q * b; g = b; b = t; t = x - q * x1; x = x1; x1 = t; } return (x % m + m) % m; }
typedef struct { char lab[64]; int k; long Q3; int QG[NPR]; } cls_t;
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: fold331 classes.txt N [maxprint]\n"); return 1; }
    N2 = atoi(argv[2]); int maxprint = argc > 3 ? atoi(argv[3]) : 50;
    if (N2 > NMAX2) { fprintf(stderr, "N <= %d (x mod 2^(N-2) must divide L); deeper 2-adics are done by the lifter\n", NMAX2); return 1; }
    MOD2 = N2 > 0 ? 1 << N2 : 1;
    for (int g = 0; g < NR1; g++) PR[g] = R1P[g];
    for (int g = 0; g < NV; g++) PR[NR1 + g] = VP[g]; (void)VP;
    for (int g = 0; g < NPR; g++) { long a = 1, b = 1; for (int x = 0; x < L; x++) { p3[g][x] = a; a = a * 3 % PR[g]; } for (int x = 0; x < LI; x++) { pw2[g][x] = b; b = b * 2 % PR[g]; } }
    for (int x = 0; x < L; x++) p3_2[x] = (int)powmod(3, x, MOD2);
    /* R1 = 2^N * prod R1P ; CRT idempotents */
    R1 = MOD2; for (int g = 0; g < NR1; g++) R1 *= R1P[g];
    for (int g = 0; g <= NR1; g++) { uint64_t mg = g < NR1 ? R1P[g] : MOD2; if (mg == 1) { E1[g] = 0; continue; } uint64_t c = R1 / mg; E1[g] = mulmod(c, (uint64_t)modinv((long)(c % mg), (long)mg), R1); }
    for (int x = 0; x < L; x++) p3R[x] = powmod(3, x, R1);
    /* 3-adic dlog of 2 mod 3^n, n = 1..6 */
    for (int n = 1; n <= 6; n++) { int m = 1; for (int t = 0; t < n; t++) m *= 3; for (int u = 0; u < m; u++) dl[n][u] = -1; int v = 1; for (int i = 0; i < 2 * m / 3; i++) { dl[n][v] = i; v = v * 2 % m; } }
    /* pair and single hash */
    HM = L > 1000 ? (1ULL << 26) - 1 : (1ULL << 15) - 1; HK = calloc(HM + 1, 8); HV = malloc((HM + 1) * 4);
    for (int x = 0; x < L; x++) for (int y = x; y < L; y++) { uint64_t s = p3R[x] + p3R[y]; if (s >= R1) s -= R1; hput(HK, HV, HM, s, (uint32_t)(x * L + y)); }
    SM = (1ULL << 15) - 1; SK = calloc(SM + 1, 8); SV = malloc((SM + 1) * 4);
    for (int x = 0; x < L; x++) hput(SK, SV, SM, p3R[x], x);
    fprintf(stderr, "R1 = %llu (2^%d * %d odd primes), verify on %d primes, pair table built\n", (unsigned long long)R1, N2, NR1, NV);
    /* classes */
    FILE *f = fopen(argv[1], "r"); int nc = 0, cap = 1024; cls_t *C = malloc(sizeof(cls_t) * cap);
    while (1) { cls_t c; if (fscanf(f, "%63s %d %ld", c.lab, &c.k, &c.Q3) != 3) break; for (int g = 0; g < NPR; g++) if (fscanf(f, "%d", &c.QG[g]) != 1) { fprintf(stderr, "bad class line\n"); return 2; }
        if (nc == cap) { cap *= 2; C = realloc(C, sizeof(cls_t) * cap); } C[nc++] = c; }
    fclose(f);
    long tot_surv = 0, tot_q = 0, dead_cls = 0; int printed = 0;
    long *survc = calloc(nc, sizeof(long));
    double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:tot_surv, tot_q, dead_cls)
    for (int ci = 0; ci < nc; ci++) {
        cls_t *c = &C[ci]; int k = c->k; long m3 = 1; for (int t = 0; t <= k; t++) m3 *= 3;
        long Qinv = modinv(c->Q3 % m3, m3); long per = 2 * m3 / 3; long sv = 0;
        for (int mask = 0; mask < (1 << k); mask++) {
            int E[8], ne = 0; for (int b = 0; b < k; b++) if (mask >> b & 1) E[ne++] = b + 1;
            if (ne > 3) continue;
            long T = 0; for (int e = 0; e < ne; e++) { long p = 1; for (int t = 0; t < E[e]; t++) p *= 3; T += p; }
            int r = 3 - ne;
            long U = (1 + T) % m3 * Qinv % m3; int i0 = dl[k + 1][U];
            if (i0 < 0) continue;    /* cannot happen: 1 + T = 1 mod 3 is a unit */
            for (long i = i0; i < LI; i += per) {
                tot_q++;
                int tg[NPR]; uint64_t tR = 0;
                for (int g = 0; g < NPR; g++) { long v = ((long)c->QG[g] * pw2[g][i] - 1 - T) % PR[g]; if (v < 0) v += PR[g]; tg[g] = (int)v; }
                for (int g = 0; g < NR1; g++) tR = (tR + mulmod(E1[g], tg[g], R1)) % R1;
                long t2 = ((-1 - T) % MOD2 + MOD2) % MOD2;
                if (MOD2 > 1) tR = (tR + mulmod(E1[NR1], t2, R1)) % R1;
                #define VERIFY(xx, yy, zz, nfree) do { int okv = 1; for (int g = NR1; g < NPR && okv; g++) { long s = 0; if (nfree >= 1) s += p3[g][xx]; if (nfree >= 2) s += p3[g][yy]; if (nfree >= 3) s += p3[g][zz]; if (s % PR[g] != tg[g]) okv = 0; } \
                    if (okv) { sv++; _Pragma("omp critical") { if (printed < maxprint) { printf("SURV %s k=%d E={", c->lab, k); for (int e = 0; e < ne; e++) printf("%s%d", e ? "," : "", E[e]); printf("} i%%%d=%ld free=", LI, i); if (nfree >= 1) printf("%d", xx); if (nfree >= 2) printf(",%d", yy); if (nfree >= 3) printf(",%d", zz); printf("\n"); printed++; } } } } while (0)
                if (r == 0) { int ok = 1; for (int g = 0; g < NPR; g++) if (tg[g]) ok = 0; if (MOD2 > 1 && t2) ok = 0; if (ok) { int d0 = 0; VERIFY(d0, d0, d0, 0); } }
                else if (r == 1) { uint64_t h = hsh(tR) & SM; while (SK[h]) { if (SK[h] == tR + 1) { int x = SV[h]; VERIFY(x, x, x, 1); } h = (h + 1) & SM; } }
                else if (r == 2) { uint64_t h = hsh(tR) & HM; while (HK[h]) { if (HK[h] == tR + 1) { int x = HV[h] / L, y = HV[h] % L; VERIFY(x, y, y, 2); } h = (h + 1) & HM; } }
                else { for (int z = 0; z < L; z++) { uint64_t key = tR >= p3R[z] ? tR - p3R[z] : tR + R1 - p3R[z]; uint64_t h = hsh(key) & HM;
                        while (HK[h]) { if (HK[h] == key + 1) { int x = HV[h] / L, y = HV[h] % L; VERIFY(x, y, z, 3); } h = (h + 1) & HM; } } }
            }
        }
        survc[ci] = sv; tot_surv += sv; if (sv == 0) dead_cls++;
    }
    for (int ci = 0; ci < nc; ci++) if (survc[ci]) printf("CLASS %s survivors %ld\n", C[ci].lab, survc[ci]);
    printf("DONE classes=%d dead=%ld alive=%ld queries=%ld survivors=%ld N=%d wall=%.1fs\n", nc, dead_cls, nc - dead_cls, tot_q, tot_surv, N2, omp_get_wtime() - t0);
    return 0;
}
