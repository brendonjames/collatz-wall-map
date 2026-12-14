/* Build 391: the ghost-cell sieve, general form.
   Equation:  E + (sum of NF powers of 2, smallest exponent e1) = 3^a + 3^b + 3^c, with a, b of parity CP and c of the
   parity forced by R = E - 3^a - 3^b mod 8.  Ghost: R = 3^gamma in Z_2, and 3^c - R = 2^e1 * (odd), so
   e1 = 2 + v2(c - gamma); e1 >= 18 forces c = gamma (mod 2^16).
   Cells: unordered pairs {a, b} of residues mod 2^16 of parity CP (a = b allowed).
   Each prime p with ord_p(3) | 2^16: rho_p = 3^a + 3^b + 3^gamma - E mod p must be a sum of NF powers 2^x (x mod ord_p(2))
   with the parity pattern PAT:  PAT 1 = exactly one even (NF = 3), PAT 2 = one odd one even (NF = 2), PAT 3 = both odd
   (NF = 2), PAT 4 = both even (NF = 2).
   Stage 1: each prime alone (bool tables).  Stage 2: joint residue tuples, built at 65537 (clock 32), checked at
   257, 17, 5 (clocks dividing 32), then lifted to 160 (41), 480 (193), 13920 (59393).
   Rational ghosts: cells whose least representatives give an exact integer R = 3^g (g of the right parity, g >= 0)
   are reported separately (they can never die by congruence).
   usage: ibound391 NF PAT CP  E_mod_2^18 E_5 E_17 E_41 E_193 E_257 E_59393 E_65537  [E_exact (or 0)] [a0 b0 (plant)] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define T16 65536
#define M18 (1u << 18)
#define NP 7
static const uint32_t PR[NP] = {65537, 257, 59393, 5, 17, 41, 193};
static uint32_t O2[NP], EP[NP], E18; static uint32_t *P3[NP]; static uint8_t *OK[NP];
static int NF, PAT, CP; static uint32_t P3_18[T16]; static int32_t *LOG18;
static uint64_t pw(uint64_t b, uint64_t e, uint64_t m) { uint64_t r = 1 % m; b %= m; while (e) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
static uint32_t ordr(uint32_t g, uint32_t p) { uint32_t o = 1; uint64_t x = g % p; while (x != 1) { x = x * g % p; o++; } return o; }
static int patok(int *x) {   /* parities of residues (clock even, so parity is well defined) */
    if (NF == 3) { int ev = (x[0] % 2 == 0) + (x[1] % 2 == 0) + (x[2] % 2 == 0); return ev == 1; }
    int e0 = x[0] % 2 == 0, e1 = x[1] % 2 == 0;
    if (PAT == 2) return e0 + e1 == 1; if (PAT == 3) return e0 + e1 == 0; return e0 + e1 == 2;
}
static uint32_t val(int *x, int ip) { uint32_t p = PR[ip], o = O2[ip]; uint64_t s = 0; for (int t = 0; t < NF; t++) s += pw(2, x[t] % o, p); return (uint32_t)(s % p); }
/* joint: candidates mod L (int tuples), returns count surviving all primes at clock 13920 */
static long joint(const uint32_t *rho, int verbose) {
    int cap = 1 << 20; int *C = malloc(sizeof(int) * 3 * cap); int n = 0;
    int x[3];
    /* clock 32: all tuples with x0 <= x1 <= x2 */
    for (x[0] = 0; x[0] < 32; x[0]++) for (x[1] = x[0]; x[1] < 32; x[1]++) for (x[2] = (NF == 3 ? x[1] : 0); x[2] < (NF == 3 ? 32 : 1); x[2]++) {
        if (!patok(x)) continue;
        int ok = 1; int ids[4] = {0, 1, 3, 4};
        for (int t = 0; t < 4 && ok; t++) if (val(x, ids[t]) != rho[ids[t]]) ok = 0;
        if (ok) { memcpy(C + 3 * n, x, sizeof(x)); n++; }
    }
    int L = 32; int nextp[3] = {5, 6, 2}; int nextL[3] = {160, 480, 13920};
    for (int s = 0; s < 3 && n; s++) {
        int ip = nextp[s], L2 = nextL[s], f = L2 / L; int *D = malloc(sizeof(int) * 3 * cap); int m = 0;
        for (int q = 0; q < n; q++) {
            int lim = 1; for (int t = 0; t < NF; t++) lim *= f;
            for (int u = 0; u < lim; u++) { int uu = u, y[3] = {0, 0, 0};
                for (int t = 0; t < NF; t++) { y[t] = C[3 * q + t] + L * (uu % f); uu /= f; }
                if (val(y, ip) != rho[ip]) continue;
                if (m < cap) { memcpy(D + 3 * m, y, sizeof(y)); m++; } else { fprintf(stderr, "cap\n"); }
            }
        }
        free(C); C = D; n = m; L = L2;
    }
    if (verbose) for (int q = 0; q < n && q < 4; q++) printf("    surviving exponent residues mod 13920: (%d, %d, %d)\n", C[3 * q], C[3 * q + 1], NF == 3 ? C[3 * q + 2] : -1);
    free(C); return n;
}
int main(int argc, char **argv) {
    NF = atoi(argv[1]); PAT = atoi(argv[2]); CP = atoi(argv[3]); E18 = strtoul(argv[4], 0, 10);
    uint32_t tmp[7]; for (int i = 0; i < 7; i++) tmp[i] = strtoul(argv[5 + i], 0, 10);
    EP[0] = tmp[6]; EP[1] = tmp[4]; EP[2] = tmp[5]; EP[3] = tmp[0]; EP[4] = tmp[1]; EP[5] = tmp[2]; EP[6] = tmp[3];
    char *Eexact = argc > 12 ? argv[12] : "0";
    int plant = argc > 14; uint32_t A0 = plant ? strtoul(argv[13], 0, 10) : 0, B0 = plant ? strtoul(argv[14], 0, 10) : 0;
    for (int i = 0; i < NP; i++) {
        uint32_t p = PR[i]; O2[i] = ordr(2, p); uint32_t o3 = ordr(3, p); if (T16 % o3) { fprintf(stderr, "bad prime\n"); return 1; }
        P3[i] = malloc(4 * T16); uint64_t x = 1; for (int t = 0; t < T16; t++) { P3[i][t] = x; x = x * 3 % p; }
        OK[i] = calloc(p, 1); int y[3];
        for (y[0] = 0; y[0] < (int)O2[i]; y[0]++) for (y[1] = 0; y[1] < (int)O2[i]; y[1]++) for (y[2] = 0; y[2] < (NF == 3 ? (int)O2[i] : 1); y[2]++)
            if (patok(y)) OK[i][val(y, i)] = 1;
        long c = 0; for (uint32_t v = 0; v < p; v++) c += OK[i][v];
        printf("prime %u ord3 %u ord2 %u: %ld of %u residues reachable (NF %d PAT %d)\n", p, o3, O2[i], c, p, NF, PAT);
    }
    LOG18 = malloc(4 * M18); for (uint32_t r = 0; r < M18; r++) LOG18[r] = -1;
    { uint64_t x = 1; for (int t = 0; t < T16; t++) { P3_18[t] = x; LOG18[x] = t; x = x * 3 % M18; } }
    long long ncell = 0, kill[NP] = {0}, s1 = 0, s2 = 0, nolog = 0, wrongpar = 0; long long plant_state = -1;
    double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 64) reduction(+:ncell, s1, s2, nolog, wrongpar) reduction(+:kill[:NP])
    for (uint32_t a = CP; a < T16; a += 2) {
        uint32_t rho[NP];
        for (uint32_t b = a; b < T16; b += 2) {
            if (plant && !(a == (A0 < B0 ? A0 : B0) && b == (A0 < B0 ? B0 : A0))) continue;   /* plant mode: only the planted cell */
            ncell++;
            uint32_t R = (E18 + 2 * M18 - P3_18[a] - P3_18[b]) % M18;
            int32_t g = LOG18[R]; if (g < 0) { nolog++; continue; }
            int dead = 0;
            for (int i = 0; i < NP; i++) { uint32_t p = PR[i];
                rho[i] = (uint32_t)(((uint64_t)P3[i][a] + P3[i][b] + P3[i][g] + p - EP[i] % p) % p);
                if (!OK[i][rho[i]]) { kill[i]++; dead = 1; break; } }
            int isplant = plant && a == (A0 < B0 ? A0 : B0) && b == (A0 < B0 ? B0 : A0);
            if (dead) { if (isplant) printf("PLANTED CELL KILLED at stage 1 (BUG)\n"); continue; }
            s1++;
            for (int i = 0; i < NP; i++) { uint32_t p = PR[i]; rho[i] = (uint32_t)(((uint64_t)P3[i][a] + P3[i][b] + P3[i][g] + p - EP[i] % p) % p); }
            long jt = joint(rho, 0);
            if (isplant) plant_state = jt;
            if (jt) { s2++;
                #pragma omp critical
                { printf("SURVIVOR a=%u b=%u gamma=%d (gamma parity %d) joint tuples %ld\n", a, b, g, g & 1, jt); joint(rho, 1); } }
        }
    }
    printf("cells %lld (unordered pairs of parity %d mod 2^16), no 2-adic log %lld, %.1f s\n", ncell, CP, nolog, omp_get_wtime() - t0);
    for (int i = 0; i < NP; i++) printf("  killed first by %u: %lld\n", PR[i], kill[i]);
    printf("stage-1 survivors (every prime alone) %lld; stage-2 survivors (joint over all primes) %lld\n", s1, s2);
    if (plant) printf("planted cell (%u, %u): joint state %lld -> %s\n", A0, B0, plant_state, plant_state > 0 ? "SURVIVES (correct)" : "LOST (BUG)");
    return 0;
}
