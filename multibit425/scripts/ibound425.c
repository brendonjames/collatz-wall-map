/* Build 425: ghost-cell sieve with up to FOUR free powers of 2 (391's ibound, rebuilt for NF = 2, 3, 4 and any parity
   rule).  Equation:  E + (sum of NF powers of 2, all exponents >= 18) = 3^a + 3^b + 3^c,  cells = unordered pairs
   {a, b} mod 2^16 of parity CP; ghost R = E - 3^a - 3^b = 3^gamma (2-adic log mod 2^18), c = gamma (mod 2^16).
   ODDMASK: bit n set  <=>  exactly n odd exponents among the NF free ones is allowed (mod 3 pin).
   Stage 1: each prime alone (65537, 257, 5, 17, 41, 193 [+ 59393 when NF <= 3]).
   Stage 2: joint tuples.  Clock 32: meet-in-the-middle on M = 5*17*257*65537 (2^32 = 1 mod M): every ordered half-tuple
   table, lookup rho - left.  Then lift to 160 (41), 480 (193).  NF <= 3 also lifts to 13920 (59393).
   Stage 3 (refine, in C): cells that keep tuples are lifted to (a, b, c) mod 27 * 2^16 (c = gamma mod 2^16, each of the
   three lifted by 0..26) and tested at 97 (2-clock 48, 3-clock 48) and 414721 (2-clock 160, 3-clock 13824 = 2^9 * 27);
   both 2-clocks divide 480, so the tuples need no lift.  A cell dies when no (lift, tuple) pair passes both.
   usage: ibound425 NF ODDMASK CP E18 E65537 E257 E5 E17 E41 E193 E59393 E97 E414721 [STEP] [a0 b0]
     STEP: only a = CP + 2*STEP*t (sampling; 1 = all).  a0 b0: plant mode (only that cell, reports its fate).        */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define T16 65536
#define M18 (1u << 18)
#define NP 9
static const uint32_t PR[NP] = {65537, 257, 5, 17, 41, 193, 59393, 97, 414721};
static uint32_t O2[NP], EP[NP], E18; static uint32_t *P2[NP]; static uint8_t *OK[NP];
static int NF, MASK, CP, NS1; static uint32_t P3_18[T16]; static int32_t *LOG18;
static const uint64_t MM = 1431655765ULL;  /* 5*17*257*65537 */
static uint64_t P3M[T16], P2M[32]; static uint32_t *P3[NP]; static uint32_t O3[NP];
static uint64_t pw(uint64_t b, uint64_t e, uint64_t m) { uint64_t r = 1 % m; b %= m; while (e) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
static uint32_t ordr(uint32_t g, uint32_t p) { uint32_t o = 1; uint64_t x = g % p; while (x != 1) { x = x * g % p; o++; } return o; }
static int patok(const int *x) { int n = 0; for (int t = 0; t < NF; t++) n += x[t] & 1; return (MASK >> n) & 1; }
static uint32_t val2(const int *x, int ip) { uint64_t s = 0; for (int t = 0; t < NF; t++) s += P2[ip][x[t] % O2[ip]]; return (uint32_t)(s % PR[ip]); }
/* half tables at clock 32 */
static int NL, NR; static uint64_t *HV; static int *HK; static int HSZ; static int LT[1 << 10][2], RT[1 << 10][2]; static uint64_t LV[1 << 10];
static void build_tables(void) {
    int nl = NF / 2 + NF % 2, nr = NF / 2; NL = 1; for (int t = 0; t < nl; t++) NL *= 32; NR = 1; for (int t = 0; t < nr; t++) NR *= 32;
    for (int q = 0; q < NL; q++) { LT[q][0] = q % 32; LT[q][1] = q / 32; uint64_t s = 0; for (int t = 0; t < nl; t++) s += P2M[LT[q][t]]; LV[q] = s % MM; }
    HSZ = 4096; HV = malloc(8 * HSZ); HK = malloc(4 * HSZ); for (int t = 0; t < HSZ; t++) HK[t] = -1;
    for (int q = 0; q < NR; q++) { RT[q][0] = q % 32; RT[q][1] = q / 32; uint64_t s = 0; for (int t = 0; t < nr; t++) s += P2M[RT[q][t]]; s %= MM;
        uint32_t hh = (uint32_t)(s * 2654435761u) & (HSZ - 1); while (HK[hh] >= 0) hh = (hh + 1) & (HSZ - 1); HK[hh] = q; HV[hh] = s; }
}
static int cmpi(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }
/* joint stage; returns number of tuples at the final clock; fills out (caller frees) */
static long joint(const uint32_t *rho, uint64_t rhoM, int **out, int *Lout) {
    int cap = 1 << 16, n = 0; int *C = malloc(sizeof(int) * 4 * cap);
    int nl = NF / 2 + NF % 2, nr = NF / 2;
    for (int q = 0; q < NL; q++) {
        uint64_t need = (rhoM + MM - LV[q]) % MM;
        uint32_t hh = (uint32_t)(need * 2654435761u) & (HSZ - 1);
        while (HK[hh] >= 0) { if (HV[hh] == need) { int r = HK[hh]; int x[4] = {0, 0, 0, 0};
                for (int t = 0; t < nl; t++) x[t] = LT[q][t]; for (int t = 0; t < nr; t++) x[nl + t] = RT[r][t];
                qsort(x, NF, sizeof(int), cmpi); int dup = 0;
                /* keep sorted tuples only once: require the generating split to be the lexicographic first one -> dedupe later */
                if (n < cap && patok(x)) { memcpy(C + 4 * n, x, sizeof(x)); n++; } (void)dup; }
            hh = (hh + 1) & (HSZ - 1); }
    }
    /* dedupe */
    if (n > 1) { qsort(C, n, 4 * sizeof(int), (int (*)(const void *, const void *))memcmp); }
    { int m = 0; for (int q = 0; q < n; q++) if (m == 0 || memcmp(C + 4 * (m - 1), C + 4 * q, 4 * sizeof(int))) { memmove(C + 4 * m, C + 4 * q, 4 * sizeof(int)); m++; } n = m; }
    int L = 32; int nextp[3] = {4, 5, 6}; int nextL[3] = {160, 480, 13920}; int nst = NF == 4 ? 2 : 3;
    for (int s = 0; s < nst && n; s++) {
        int ip = nextp[s], L2 = nextL[s], f = L2 / L; int lim = 1; for (int t = 0; t < NF; t++) lim *= f;
        int cap2 = 1 << 20; int *D = malloc(sizeof(int) * 4 * cap2); int m = 0;
        for (int q = 0; q < n; q++) for (int u = 0; u < lim; u++) { int uu = u, y[4] = {0, 0, 0, 0};
                for (int t = 0; t < NF; t++) { y[t] = C[4 * q + t] + L * (uu % f); uu /= f; }
                if (val2(y, ip) != rho[ip]) continue;
                if (m < cap2) { memcpy(D + 4 * m, y, sizeof(y)); m++; } else { fprintf(stderr, "cap2\n"); break; } }
        free(C); C = D; n = m; L = L2;
    }
    *out = C; *Lout = L; return n;
}
/* refine at 97 and 414721 (cell lift 27^3), tuples mod 480 (or 13920) unchanged.  returns # surviving (lift, tuple) */
static long refine(uint32_t a, uint32_t b, uint32_t g, const int *C, long n) {
    long surv = 0; uint32_t e97 = EP[7], e41 = EP[8];
    for (int la = 0; la < 27; la++) for (int lb = 0; lb < 27; lb++) for (int lc = 0; lc < 27; lc++) {
        uint64_t A = a + (uint64_t)T16 * la, B = b + (uint64_t)T16 * lb, Cc = g + (uint64_t)T16 * lc;
        uint32_t r97 = (uint32_t)((P3[7][A % O3[7]] + P3[7][B % O3[7]] + P3[7][Cc % O3[7]] + 97 * 3 - e97) % 97);
        uint32_t r41 = (uint32_t)(((uint64_t)P3[8][A % O3[8]] + P3[8][B % O3[8]] + P3[8][Cc % O3[8]] + 414721ULL * 3 - e41) % 414721);
        for (long q = 0; q < n; q++) { if (val2(C + 4 * q, 7) == r97 && val2(C + 4 * q, 8) == r41) { surv++;
            #pragma omp critical
            printf("STATE a=%llu b=%llu c=%llu modA=%d x=%d,%d,%d,%d modX=%d\n", (unsigned long long)A, (unsigned long long)B, (unsigned long long)Cc, 27 * T16, C[4 * q], C[4 * q + 1], C[4 * q + 2], NF > 3 ? C[4 * q + 3] : -1, NF == 4 ? 480 : 13920); } }
    }
    return surv;
}
int main(int argc, char **argv) {
    NF = atoi(argv[1]); MASK = atoi(argv[2]); CP = atoi(argv[3]); E18 = strtoul(argv[4], 0, 10);
    for (int i = 0; i < NP; i++) EP[i] = strtoul(argv[5 + i], 0, 10);
    int STEP = argc > 14 ? atoi(argv[14]) : 1; int plant = argc > 16;
    uint32_t A0 = plant ? strtoul(argv[15], 0, 10) : 0, B0 = plant ? strtoul(argv[16], 0, 10) : 0; if (A0 > B0) { uint32_t t = A0; A0 = B0; B0 = t; }
    NS1 = NF == 4 ? 6 : 7;
    for (int i = 0; i < NP; i++) { uint32_t p = PR[i]; O2[i] = ordr(2, p); O3[i] = ordr(3, p);
        P2[i] = malloc(4 * O2[i]); uint64_t x = 1; for (uint32_t t = 0; t < O2[i]; t++) { P2[i][t] = x; x = x * 2 % p; }
        P3[i] = malloc(4 * O3[i]); x = 1; for (uint32_t t = 0; t < O3[i]; t++) { P3[i][t] = x; x = x * 3 % p; } }
    for (int i = 0; i < NS1; i++) { uint32_t p = PR[i]; OK[i] = calloc(p, 1); int y[4] = {0, 0, 0, 0}; int o = O2[i];
        /* sorted tuples suffice: the value and the parity count are order-free */
        for (y[0] = 0; y[0] < o; y[0]++) for (y[1] = (NF > 1 ? y[0] : 0); y[1] < (NF > 1 ? o : 1); y[1]++)
        for (y[2] = (NF > 2 ? y[1] : 0); y[2] < (NF > 2 ? o : 1); y[2]++) for (y[3] = (NF > 3 ? y[2] : 0); y[3] < (NF > 3 ? o : 1); y[3]++)
            if (patok(y)) OK[i][val2(y, i)] = 1;
        long c = 0; for (uint32_t v = 0; v < p; v++) c += OK[i][v];
        printf("prime %u ord3 %u ord2 %u: %ld of %u residues reachable (NF %d ODDMASK %d)\n", p, O3[i], O2[i], c, p, NF, MASK); }
    for (int t = 0; t < 32; t++) P2M[t] = pw(2, t, MM);
    { uint64_t x = 1; for (int t = 0; t < T16; t++) { P3M[t] = x; x = x * 3 % MM; } }
    build_tables();
    LOG18 = malloc(4 * M18); for (uint32_t r = 0; r < M18; r++) LOG18[r] = -1;
    { uint64_t x = 1; for (int t = 0; t < T16; t++) { P3_18[t] = x; LOG18[x] = t; x = x * 3 % M18; } }
    uint64_t EM = (uint64_t)EP[0] /* placeholder */; (void)EM;
    /* E mod MM by CRT from E mod 5, 17, 257, 65537 */
    uint64_t EMM = 0; { uint32_t ps[4] = {5, 17, 257, 65537}; uint32_t es[4] = {EP[2], EP[3], EP[1], EP[0]};
        for (int i = 0; i < 4; i++) { uint64_t Mi = MM / ps[i]; uint64_t inv = pw(Mi % ps[i], ps[i] - 2, ps[i]);
            EMM = (EMM + (unsigned __int128)es[i] * Mi % MM * inv % MM) % MM; } }
    long long ncell = 0, kill[NP] = {0}, s1 = 0, s2 = 0, s3 = 0, nolog = 0, tup = 0;
    double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 16) reduction(+:ncell, s1, s2, s3, nolog, tup) reduction(+:kill[:NP])
    for (uint32_t a = CP; a < T16; a += 2 * STEP) {
        uint32_t rho[NP];
        for (uint32_t b = a; b < T16; b += 2) {
            if (plant && !(a == A0 && b == B0)) continue;
            ncell++;
            uint32_t R = (E18 + 2 * M18 - P3_18[a] - P3_18[b]) % M18;
            int32_t g = LOG18[R]; if (g < 0) { nolog++; continue; }
            int dead = 0;
            for (int i = 0; i < NS1; i++) { uint32_t p = PR[i];
                rho[i] = (uint32_t)(((uint64_t)P3[i][a % O3[i]] + P3[i][b % O3[i]] + P3[i][g % O3[i]] + p - EP[i] % p) % p);
                if (!OK[i][rho[i]]) { kill[i]++; dead = 1; break; } }
            if (dead) { if (plant) printf("PLANT killed at stage 1 by %u\n", PR[0]); continue; }
            s1++;
            for (int i = 0; i < NS1; i++) { uint32_t p = PR[i]; rho[i] = (uint32_t)(((uint64_t)P3[i][a % O3[i]] + P3[i][b % O3[i]] + P3[i][g % O3[i]] + p - EP[i] % p) % p); }
            uint64_t rhoM = (P3M[a] + P3M[b] + P3M[g] + 3 * MM - EMM) % MM;
            int *C; int L; long jt = joint(rho, rhoM, &C, &L);
            if (plant) printf("PLANT joint tuples mod %d: %ld\n", L, jt);
            if (jt) { s2++; tup += jt;
                long rf = refine(a, b, (uint32_t)g, C, jt);
                if (plant) printf("PLANT refine (97, 414721) surviving (lift, tuple) pairs: %ld\n", rf);
                if (rf) { s3++;
                    #pragma omp critical
                    printf("SURVIVOR a=%u b=%u gamma=%d joint tuples %ld (mod %d) refine pairs %ld\n", a, b, g, jt, L, rf); } }
            free(C);
        }
    }
    printf("cells %lld (unordered pairs of parity %d mod 2^16, a-step %d), no 2-adic log %lld, %.1f s\n", ncell, CP, STEP, nolog, omp_get_wtime() - t0);
    for (int i = 0; i < NS1; i++) printf("  killed first by %u: %lld\n", PR[i], kill[i]);
    printf("stage-1 survivors %lld; joint survivors (clock %d) %lld with %lld tuples; after refine at 97 + 414721: %lld\n", s1, NF == 4 ? 480 : 13920, s2, tup, s3);
    return 0;
}
