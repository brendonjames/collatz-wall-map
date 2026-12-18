/* Build 421: weight-only L = 72 sweep (from scratch, reads the parameter file written by carryjump371/cold_setup371.py).
   For each class (c, K) and sub-class t:  n = c + o72 + g t,  X = 2^n mod M (M = 3^72 - 1),
   Bw = wt(K) + S3(rep(X - K)), rep in [1, M] (residue 0 -> 144).  Prints the cell histogram and every cell with Bw <= TH as "Bw c n0".
   usage: sweep421 params.txt TH > out */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static u128 M, ST; static int L, NC; static long C; static uint8_t T9[19683]; static u128 P36;
static u128 rd(FILE *f) { char b[80]; if (fscanf(f, "%79s", b) != 1) exit(1); u128 v = 0; for (char *p = b; *p; p++) v = v * 10 + (*p - '0'); return v; }
static inline int s3_64(uint64_t x) { int s = 0; while (x) { s += T9[x % 19683]; x /= 19683; } return s; }
static inline int s3(u128 v) { return s3_64((uint64_t)(v / P36)) + s3_64((uint64_t)(v % P36)); }
static inline u128 addm(u128 a, u128 b) { u128 r = a + b; if (r >= M) r -= M; return r; }
static u128 STP[128];
static inline u128 mulST(u128 a) { u128 r = 0; for (int i = 0; i < 128; i++) { if ((ST >> i) & 1) r = addm(r, a); a = addm(a, a); } return r; }
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r"); int TH = atoi(argv[2]);
    if (fscanf(f, "%d", &L) != 1) return 1; M = rd(f); ST = rd(f); if (fscanf(f, "%ld %d", &C, &NC) != 2) return 1;
    for (int i = 0; i < 19683; i++) { int x = i, s = 0; while (x) { s += x % 3; x /= 3; } T9[i] = s; }
    P36 = 1; for (int i = 0; i < 36; i++) P36 *= 3;
    int *cc = malloc(NC * sizeof(int)), *wk = malloc(NC * sizeof(int)); u128 *K = malloc(NC * sizeof(u128)), *X0 = malloc(NC * sizeof(u128));
    for (int i = 0; i < NC; i++) { if (fscanf(f, "%d", &cc[i]) != 1) return 1; K[i] = rd(f); if (fscanf(f, "%d", &wk[i]) != 1) return 1; X0[i] = rd(f); }
    const unsigned long long o72 = 70607251260ULL, g = 1062882ULL;
    long hw[300] = {0};
    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < NC; i++) {
        u128 X = X0[i]; long lh[300] = {0};
        for (long t = 0; t < C; t++) {
            u128 Y = (X >= K[i]) ? X - K[i] : X + (M - K[i]);
            int w = wk[i] + ((Y == 0) ? 2 * L : s3(Y)); lh[w]++;
            if (w <= TH) {
                #pragma omp critical
                printf("%d %d %llu\n", w, cc[i], (unsigned long long)(cc[i] + o72 + g * (unsigned long long)t));
            }
            X = mulST(X);
        }
        #pragma omp critical
        for (int k = 0; k < 300; k++) hw[k] += lh[k];
    }
    fprintf(stderr, "hist_cells_weight"); for (int k = 0; k < 300; k++) if (hw[k]) fprintf(stderr, " %d:%ld", k, hw[k]); fprintf(stderr, "\n");
    return 0;
}
