/* Build 332: exact depth-m polynomials of the relay residue tree, all 2^m words (no weight cap).
   P_m(u, v) = sum over words W in {L, L'}^m of u^{S2(r_W)} v^{handoffs(W)}, r_W = least residue running W.
   Machine 0 = B_{3,2}: digit base 8, z -> (9 (z + 9^m b) + e)/8, L: target 3, e = 5; L': target 7, e = 9.
   Machine 1 = B_5    : digit base 4, z -> (5 (z + 5^m b) + e)/4, L: target 3, e = 1; L': target 1, e = 3.
   z_m = image of r_W after m steps (fits in 128 bits for m <= 24 on both).  Output: lines "P m w count" and
   "PV m w h count" (m <= MV).  usage: polym332 MACHINE MMAX MV */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int MAC, MMAX, MV, B, BB, P;     /* B = digit bits, BB = 2^B, P = multiplier */
static unsigned long long C[30][130], CV[22][130][24], CZ[30][130][8];
static u128 PW[40];
static unsigned long long (*CZT)[30][130][8];
static void dfs(int m, u128 z, int w, int h, int last, unsigned long long (*c)[130], unsigned long long (*cv)[130][24]) {
    if (m >= 1) { c[m][w]++; if (m <= MV) cv[m][w][h]++; CZT[omp_get_thread_num()][m][w][(int)(z % BB)]++; }
    if (m == MMAX) return;
    for (int lp = 0; lp < 2; lp++) {
        int tgt = MAC == 0 ? (lp ? 7 : 3) : (lp ? 1 : 3), e = MAC == 0 ? (lp ? 9 : 5) : (lp ? 3 : 1);
        /* b with z + P^m b = tgt mod BB ; P^m is odd so invert mod BB */
        unsigned inv = 1, pm = (unsigned)(PW[m] % BB); for (int t = 0; t < BB; t++) if ((pm * t) % BB == 1) inv = t;
        unsigned b = ((unsigned)((tgt - (int)(z % BB)) % BB + BB) % BB) * inv % BB;
        u128 t = z + PW[m] * b, u = (u128)P * t + e;
        if (u % BB) { fprintf(stderr, "not divisible\n"); exit(3); }
        dfs(m + 1, u / BB, w + __builtin_popcount(b), h + (last >= 0 && last != lp), lp, c, cv);
    }
}
int main(int argc, char **argv) {
    MAC = atoi(argv[1]); MMAX = atoi(argv[2]); MV = atoi(argv[3]);
    B = MAC == 0 ? 3 : 2; BB = 1 << B; P = MAC == 0 ? 9 : 5;
    PW[0] = 1; for (int i = 1; i < 40; i++) PW[i] = PW[i - 1] * P;
    /* parallel over the 2^6 depth-6 prefixes: run sequential DFS to depth 6 collecting states */
    typedef struct { u128 z; int w, h, last; } st; st *F = malloc(sizeof(st) * 64); int nf = 0;
    /* simple BFS to depth 6 */
    st cur[64], nxt[64]; int nc = 1; cur[0].z = 0; cur[0].w = 0; cur[0].h = 0; cur[0].last = -1;
    for (int m = 0; m < 6; m++) { int nn = 0;
        for (int i = 0; i < nc; i++) for (int lp = 0; lp < 2; lp++) {
            int tgt = MAC == 0 ? (lp ? 7 : 3) : (lp ? 1 : 3), e = MAC == 0 ? (lp ? 9 : 5) : (lp ? 3 : 1);
            unsigned inv = 1, pm = (unsigned)(PW[m] % BB); for (int t = 0; t < BB; t++) if ((pm * t) % BB == 1) inv = t;
            unsigned b = ((unsigned)((tgt - (int)(cur[i].z % BB)) % BB + BB) % BB) * inv % BB;
            u128 t = cur[i].z + PW[m] * b, u = (u128)P * t + e;
            nxt[nn].z = u / BB; nxt[nn].w = cur[i].w + __builtin_popcount(b); nxt[nn].h = cur[i].h + (cur[i].last >= 0 && cur[i].last != lp); nxt[nn].last = lp; nn++;
            C[m + 1][nxt[nn - 1].w]++; CZ[m + 1][nxt[nn - 1].w][(int)(nxt[nn - 1].z % BB)]++; if (m + 1 <= MV) CV[m + 1][nxt[nn - 1].w][nxt[nn - 1].h]++;
        }
        memcpy(cur, nxt, sizeof(st) * nn); nc = nn; }
    for (int i = 0; i < nc; i++) F[nf++] = cur[i];
    int NT = omp_get_max_threads(); CZT = calloc(NT, sizeof(*CZT));
    unsigned long long (*cc)[30][130] = calloc(NT, sizeof(*cc)); unsigned long long (*ccv)[22][130][24] = calloc(NT, sizeof(*ccv));
    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < nf; i++) {
        int tid = omp_get_thread_num();
        /* dfs counts the node itself at depth 6 again: skip by starting children manually */
        st s = F[i];
        for (int lp = 0; lp < 2 && MMAX > 6; lp++) {
            int m = 6, tgt = MAC == 0 ? (lp ? 7 : 3) : (lp ? 1 : 3), e = MAC == 0 ? (lp ? 9 : 5) : (lp ? 3 : 1);
            unsigned inv = 1, pm = (unsigned)(PW[m] % BB); for (int t = 0; t < BB; t++) if ((pm * t) % BB == 1) inv = t;
            unsigned b = ((unsigned)((tgt - (int)(s.z % BB)) % BB + BB) % BB) * inv % BB;
            u128 t = s.z + PW[m] * b, u = (u128)P * t + e;
            dfs(7, u / BB, s.w + __builtin_popcount(b), s.h + (s.last >= 0 && s.last != lp), lp, cc[tid], ccv[tid]);
        }
    }
    for (int t = 0; t < NT; t++) for (int m = 0; m < 30; m++) for (int w = 0; w < 130; w++) { C[m][w] += cc[t][m][w]; if (m < 22) for (int h = 0; h < 24; h++) CV[m][w][h] += ccv[t][m][w][h]; }
    for (int t = 0; t < NT; t++) for (int m = 0; m < 30; m++) for (int w = 0; w < 130; w++) for (int a = 0; a < 8; a++) CZ[m][w][a] += CZT[t][m][w][a];
    for (int m = 1; m <= MMAX; m++) for (int w = 0; w < 130; w++) if (C[m][w]) printf("P %d %d %llu\n", m, w, C[m][w]);
    for (int m = 1; m <= MMAX; m++) for (int w = 0; w < 130; w++) for (int a = 0; a < BB; a++) if (CZ[m][w][a]) printf("PZ %d %d %d %llu\n", m, w, a, CZ[m][w][a]);
    for (int m = 1; m <= MV; m++) for (int w = 0; w < 130; w++) for (int h = 0; h < 24; h++) if (CV[m][w][h]) printf("PV %d %d %d %llu\n", m, w, h, CV[m][w][h]);
    return 0;
}
