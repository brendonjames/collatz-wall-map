/* Build 359 E1: uniform j-bound for 1 + 2^j + 2^k = 3^a + 3^b + 3^c (a >= 1 branch, j >= 4 so a, b, c all odd; j, k even).
   Ghost pin: R = E - 3^a - 3^b = 3 (mod 8) (E = 1 for the real problem), so R = 3^gamma in Z_2 with gamma odd, and
   3^c - R = 2^j (1 + 2^m)  =>  j = 2 + v2(c - gamma).  j >= 18  =>  c = gamma (mod 2^16).
   Cells: unordered odd pairs {a, b} mod 2^16 (a = b allowed).  For each prime p with ord_p(3) | 2^16 the value
   rho_p = 3^a + 3^b + 3^gamma - E (mod p) must equal 2^j (1 + 2^m) with j, m even (residues mod ord_p(2)).
   Stage 1: each prime alone (bool table).  Stage 2 (survivors): joint (j, m) residues by explicit CRT lifting
   32 -> 160 (41) -> 480 (193) -> 13920 (59393).
   usage: jbound359 [E_mod_2^18 E_mod_5 E_mod_17 E_mod_41 E_mod_193 E_mod_257 E_mod_59393 E_mod_65537 [a0 b0]]
   (no args: E = 1).  With a0 b0 the program reports that cell's fate (planted control). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define T16 65536
#define M18 (1u << 18)
static const int NP = 7;
static const uint32_t PR[7] = {65537, 257, 59393, 5, 17, 41, 193};
static uint32_t O2[7];
static uint32_t *P3[7];          /* 3^x mod p, x mod 2^16 */
static uint8_t *OK[7];           /* OK[i][v]: some (j, m) even residues give 2^j (1 + 2^m) = v */
static uint32_t P3_18[T16];
static int32_t *LOG18;           /* odd-power residues mod 2^18 -> exponent mod 2^16 */
static uint32_t E18, EP[7];
static uint64_t pw(uint64_t b, uint64_t e, uint64_t m) { uint64_t r = 1 % m; b %= m; while (e) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
static uint32_t ordr(uint32_t g, uint32_t p) { uint32_t o = 1; uint64_t x = g % p; while (x != 1) { x = x * g % p; o++; } return o; }
/* joint test: returns number of surviving (j mod 13920, m mod 13920) pairs (capped) for residues rho[] */
static long joint(const uint32_t *rho, int verbose) {
    /* idx: 0 65537 (32), 1 257 (16), 2 59393 (232), 3 5 (4), 4 17 (8), 5 41 (20), 6 193 (96) */
    static __thread int J1[1024], M1[1024]; int n1 = 0;
    for (int j = 0; j < 32; j += 2) for (int m = 0; m < 32; m += 2) {
        int ok = 1;
        int ids[4] = {0, 1, 3, 4};
        for (int t = 0; t < 4 && ok; t++) { int i = ids[t]; uint32_t p = PR[i], o = O2[i];
            uint64_t v = pw(2, j % o, p) * ((1 + pw(2, m % o, p)) % p) % p; if (v != rho[i]) ok = 0; }
        if (ok) { J1[n1] = j; M1[n1] = m; n1++; }
    }
    long tot = 0;
    for (int s = 0; s < n1; s++) for (int a = 0; a < 5; a++) for (int b = 0; b < 5; b++) {
        int j160 = J1[s] + 32 * a, m160 = M1[s] + 32 * b; uint32_t p = 41, o = 20;
        if (pw(2, j160 % o, p) * ((1 + pw(2, m160 % o, p)) % p) % p != rho[5]) continue;
        for (int c = 0; c < 3; c++) for (int d = 0; d < 3; d++) {
            int j480 = j160 + 160 * c, m480 = m160 + 160 * d; uint32_t p2 = 193, o2 = 96;
            if (pw(2, j480 % o2, p2) * ((1 + pw(2, m480 % o2, p2)) % p2) % p2 != rho[6]) continue;
            for (int e = 0; e < 29; e++) for (int f = 0; f < 29; f++) {
                int jj = j480 + 480 * e, mm = m480 + 480 * f; uint32_t p3 = 59393, o3 = 232;
                if (pw(2, jj % o3, p3) * ((1 + pw(2, mm % o3, p3)) % p3) % p3 != rho[2]) continue;
                tot++; if (verbose && tot <= 5) printf("    surviving (j, m) mod 13920: (%d, %d)\n", jj, mm);
            }
        }
    }
    return tot;
}
int main(int argc, char **argv) {
    E18 = 1; for (int i = 0; i < NP; i++) EP[i] = 1;
    int plant = 0; uint32_t A0 = 0, B0 = 0;
    if (argc >= 9) { E18 = strtoul(argv[1], 0, 10); uint32_t tmp[7]; for (int i = 0; i < 7; i++) tmp[i] = strtoul(argv[2 + i], 0, 10);
        /* argv order 5 17 41 193 257 59393 65537 -> PR order */
        EP[0] = tmp[6]; EP[1] = tmp[4]; EP[2] = tmp[5]; EP[3] = tmp[0]; EP[4] = tmp[1]; EP[5] = tmp[2]; EP[6] = tmp[3]; }
    if (argc >= 11) { plant = 1; A0 = strtoul(argv[9], 0, 10); B0 = strtoul(argv[10], 0, 10); }
    for (int i = 0; i < NP; i++) {
        uint32_t p = PR[i]; O2[i] = ordr(2, p); uint32_t o3 = ordr(3, p);
        if (T16 % o3) { fprintf(stderr, "bad prime %u\n", p); return 1; }
        P3[i] = malloc(sizeof(uint32_t) * T16); uint64_t x = 1; for (int t = 0; t < T16; t++) { P3[i][t] = (uint32_t)x; x = x * 3 % p; }
        OK[i] = calloc(p, 1);
        for (uint32_t j = 0; j < O2[i]; j += 2) for (uint32_t m = 0; m < O2[i]; m += 2) OK[i][pw(2, j, p) * ((1 + pw(2, m, p)) % p) % p] = 1;
        long cnt = 0; for (uint32_t v = 0; v < p; v++) cnt += OK[i][v];
        printf("prime %u ord3 %u ord2 %u: %ld of %u residues reachable by 2^j(1+2^m), j, m even\n", p, o3, O2[i], cnt, p);
    }
    LOG18 = malloc(sizeof(int32_t) * M18); for (uint32_t r = 0; r < M18; r++) LOG18[r] = -1;
    { uint64_t x = 1; for (int t = 0; t < T16; t++) { P3_18[t] = (uint32_t)x; if (t & 1) { if (LOG18[x] != -1) { fprintf(stderr, "log clash\n"); return 1; } LOG18[x] = t; } x = x * 3 % M18; } }
    if (P3_18[T16 - 1] * 3ull % M18 != 1) { fprintf(stderr, "order of 3 mod 2^18 is not 2^16\n"); return 1; }
    long long ncell = 0, kill[7] = {0}, s1 = 0, s2 = 0, ghostfail = 0;
    long long plant_state = -1;
    double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 64) reduction(+:ncell, s1, s2, ghostfail) reduction(+:kill[:7])
    for (uint32_t a = 1; a < T16; a += 2) {
        uint32_t rho[7];
        for (uint32_t b = a; b < T16; b += 2) {
            ncell++;
            uint32_t R = (E18 + 2 * M18 - P3_18[a] - P3_18[b]) % M18;
            int32_t g = LOG18[R]; if (g < 0) { ghostfail++; continue; }
            int dead = 0;
            for (int i = 0; i < NP; i++) { uint32_t p = PR[i];
                rho[i] = (uint32_t)(((uint64_t)P3[i][a] + P3[i][b] + P3[i][g] + p - EP[i] % p) % p);
                if (!OK[i][rho[i]]) { kill[i]++; dead = 1; break; } }
            int isplant = plant && a == (A0 < B0 ? A0 : B0) && b == (A0 < B0 ? B0 : A0);
            if (dead) { if (isplant) { printf("PLANTED CELL KILLED at stage 1 (BUG)\n"); } continue; }
            s1++;
            for (int i = 0; i < NP; i++) { uint32_t p = PR[i]; rho[i] = (uint32_t)(((uint64_t)P3[i][a] + P3[i][b] + P3[i][g] + p - EP[i] % p) % p); }
            long jt = joint(rho, 0);
            if (isplant) { plant_state = jt; }
            if (jt) { s2++;
                #pragma omp critical
                { printf("SURVIVOR a=%u b=%u gamma=%d joint pairs %ld\n", a, b, g, jt); joint(rho, 1); } }
        }
    }
    printf("cells %lld (unordered odd pairs mod 2^16), log failures %lld, %.1f s\n", ncell, ghostfail, omp_get_wtime() - t0);
    for (int i = 0; i < NP; i++) printf("  killed first by %u: %lld\n", PR[i], kill[i]);
    printf("stage-1 survivors (every prime alone) %lld; stage-2 survivors (joint (j, m) over all primes) %lld\n", s1, s2);
    if (plant) printf("planted cell (%u, %u): joint state %lld surviving (j, m) pairs -> %s\n", A0, B0, plant_state, plant_state > 0 ? "SURVIVES (correct)" : "LOST (BUG)");
    if (!plant) printf(s2 == 0 ? "RESULT: every cell dies -> j <= 17 for every solution with a >= 1, j >= 4\n" : "RESULT: survivors remain\n");
    return 0;
}
