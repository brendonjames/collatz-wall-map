/* Build 391 P0.1: census of four-bit numbers 2^h + 2^i + 2^j + 2^k (0 <= h < i < j < k <= KMAX) whose low 39 ternary digits
   are all 0/1 (filter mod 3^39); candidates printed for an exact check in Python.  usage: census4bit391 KMAX [h0] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
#define M39 4052555153018976267ULL   /* 3^39 */
int main(int argc, char **argv) {
    int K = atoi(argv[1]); int HF = argc > 2;   /* second argument: h = 0 only (the h = 0 pin) */ uint64_t *P = malloc(sizeof(uint64_t) * (K + 1)); P[0] = 1;
    for (int t = 1; t <= K; t++) { unsigned __int128 x = (unsigned __int128)P[t - 1] * 2; P[t] = (uint64_t)(x % M39); }
    long long cnt = 0, cand = 0; double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:cnt, cand)
    for (int k = 3; k <= K; k++) for (int j = 2; j < k; j++) for (int i = 1; i < j; i++) {
        uint64_t s3 = P[k] + P[j]; if (s3 >= M39) s3 -= M39; s3 += P[i]; if (s3 >= M39) s3 -= M39;
        for (int h = 0; h < (HF ? 1 : i); h++) {
            uint64_t v = s3 + P[h]; if (v >= M39) v -= M39; cnt++;
            int ok = 1; for (int d = 0; d < 39; d++) { if (v % 3 == 2) { ok = 0; break; } v /= 3; }
            if (ok) { cand++;
                #pragma omp critical
                printf("C %d %d %d %d\n", h, i, j, k); }
        }
    }
    fprintf(stderr, "quadruples %lld, candidates %lld, %.1f s\n", cnt, cand, omp_get_wtime() - t0);
    return 0;
}
