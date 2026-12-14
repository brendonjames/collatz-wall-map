/* Build 371 COLD engine (written from scratch; shares no code with cyclotail341).
   For every class (c, K) and every sub-class t (n = c + o + g t, X = 2^n mod M), with M = 3^72 - 1 < 2^128:
     weight bound    Bw = wt(K) + S3(rep(X - K)),  rep in [1, M]   (N' = 2^n - K > 0 for n > 8, so residue 0 means M, digit sum 144)
     co-weight bound Bz = (13 - wt(K)) + min_e S3((Q_e - (X - K)) mod M), e = D - 13 mod 144, Q_e = 3^13 (3^e - 1)/2 mod M;
                     residue 0 is counted as 0 here (conservative: the upper zero sum may be empty).
   Usage: cold371 params.txt [lowW lowZ]   prints per-class minima, histograms, and every cell with Bw <= lowW or Bz <= lowZ.          */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
static u128 M, ST, Q[144]; static int L, NC; static long C;
static uint8_t T9[19683];
static const uint64_t P9 = 19683ULL;
static u128 P36;
static u128 rd(FILE *f) { char b[80]; if (fscanf(f, "%79s", b) != 1) { fprintf(stderr, "read\n"); exit(1); } u128 v = 0; for (char *p = b; *p; p++) v = v * 10 + (*p - '0'); return v; }
static inline int s3_64(uint64_t x) { int s = 0; while (x) { s += T9[x % P9]; x /= P9; } return s; }
static inline int s3(u128 v) { uint64_t hi = (uint64_t)(v / P36), lo = (uint64_t)(v % P36); return s3_64(hi) + s3_64(lo); }
static inline u128 addm(u128 a, u128 b) { u128 r = a + b; if (r < a || r >= M) r -= M; return r; }   /* M < 2^127 so no wrap issues */
static inline u128 mulm(u128 a, u128 b) { u128 r = 0; for (int i = 127; i >= 0; i--) { r = addm(r, r); if ((b >> i) & 1) r = addm(r, a); } return r; }
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r"); int lowW = argc > 2 ? atoi(argv[2]) : 40, lowZ = argc > 3 ? atoi(argv[3]) : 30;
    if (fscanf(f, "%d", &L) != 1) return 1; M = rd(f); ST = rd(f); if (fscanf(f, "%ld %d", &C, &NC) != 2) return 1;
    for (int i = 0; i < 19683; i++) { int x = i, s = 0; while (x) { s += x % 3; x /= 3; } T9[i] = s; }
    P36 = 1; for (int i = 0; i < 36; i++) P36 *= 3;
    int *cc = malloc(NC * sizeof(int)), *wk = malloc(NC * sizeof(int)); u128 *K = malloc(NC * sizeof(u128)), *X0 = malloc(NC * sizeof(u128));
    for (int i = 0; i < NC; i++) { if (fscanf(f, "%d", &cc[i]) != 1) return 1; K[i] = rd(f); if (fscanf(f, "%d", &wk[i]) != 1) return 1; X0[i] = rd(f); }
    for (int e = 0; e < 144; e++) Q[e] = rd(f);
    int *bw = malloc(NC * sizeof(int)), *bz = malloc(NC * sizeof(int)); long *zeroW = calloc(NC, sizeof(long)), *zeroZ = calloc(NC, sizeof(long));
    long hw[200] = {0}, hz[200] = {0};
    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < NC; i++) {
        u128 X = X0[i]; int mw = 1 << 30, mz = 1 << 30; long lhw[200] = {0}, lhz[200] = {0};
        for (long t = 0; t < C; t++) {
            u128 Y = (X >= K[i]) ? X - K[i] : X + (M - K[i]);
            int sw = (Y == 0) ? 2 * L : s3(Y), w = wk[i] + sw; if (w < mw) mw = w; lhw[w]++;
            if (Y == 0) zeroW[i]++;
            int mzt = 1 << 30, earg = -1;
            for (int e = 0; e < 144; e++) {
                u128 V = (Q[e] >= Y) ? Q[e] - Y : Q[e] + (M - Y);
                int s = (V == 0) ? 0 : s3(V); if (V == 0) zeroZ[i]++;
                if (s < mzt) { mzt = s; earg = e; }
            }
            int z = 13 - wk[i] + mzt; if (z < mz) mz = z; lhz[z]++;
            if (w <= lowW || z <= lowZ) {
                #pragma omp critical
                printf("cell c %d t %ld Bw %d Bz %d e %d\n", cc[i], t, w, z, earg);
            }
            X = mulm(X, ST);
        }
        bw[i] = mw; bz[i] = mz;
        #pragma omp critical
        { for (int k = 0; k < 200; k++) { hw[k] += lhw[k]; hz[k] += lhz[k]; } }
    }
    int gw = 1 << 30, gz = 1 << 30; long zw = 0, zz = 0;
    for (int i = 0; i < NC; i++) { printf("class c %d K %s wt %d Bw %d Bz %d\n", cc[i], "-", wk[i], bw[i], bz[i]); if (bw[i] < gw) gw = bw[i]; if (bz[i] < gz) gz = bz[i]; zw += zeroW[i]; zz += zeroZ[i]; }
    printf("GLOBAL weight floor %d  co-weight floor %d  zero residues: weight %ld co-weight %ld\n", gw, gz, zw, zz);
    printf("hist_cells_weight"); for (int k = 0; k < 200; k++) if (hw[k]) printf(" %d:%ld", k, hw[k]); printf("\n");
    printf("hist_cells_coweight"); for (int k = 0; k < 200; k++) if (hz[k]) printf(" %d:%ld", k, hz[k]); printf("\n");
    return 0;
}
