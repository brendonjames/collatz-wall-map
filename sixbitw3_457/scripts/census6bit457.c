/* Build 457 P0: census of six-bit numbers 1 + 2^g + 2^h + 2^i + 2^j + 2^k (0 < g < h < i < j < k <= KMAX; the f = 0 pin is
   PROVED: 3^a + 3^b + 3^c is odd) whose low 39 ternary digits are all 0/1 (filter mod 3^39); candidates printed for an
   exact check in Python.  A second mode (KMAX negative) runs f free too, on a smaller range, to TEST the pin.
   usage: census6bit457 KMAX    or    census6bit457 -KMAX  (all f, for the pin test) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
#define M39 4052555153018976267ULL
int main(int argc, char **argv) {
    int K = atoi(argv[1]), allf = K < 0; if (allf) K = -K;
    uint64_t *P = malloc(sizeof(uint64_t) * (K + 1)); P[0] = 1;
    for (int t = 1; t <= K; t++) { unsigned __int128 x = (unsigned __int128)P[t - 1] * 2; P[t] = (uint64_t)(x % M39); }
    long long cnt = 0, cand = 0; double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:cnt, cand)
    for (int k = 5; k <= K; k++) for (int j = 4; j < k; j++) { uint64_t s2 = P[k] + P[j]; if (s2 >= M39) s2 -= M39;
      for (int i = 3; i < j; i++) { uint64_t s3 = s2 + P[i]; if (s3 >= M39) s3 -= M39;
        for (int h = 2; h < i; h++) { uint64_t s4 = s3 + P[h]; if (s4 >= M39) s4 -= M39;
          for (int g = 1; g < h; g++) { uint64_t s5 = s4 + P[g]; if (s5 >= M39) s5 -= M39;
            for (int f = 0; f < (allf ? g : 1); f++) {
              uint64_t v = s5 + P[f]; if (v >= M39) v -= M39; cnt++;
              int ok = 1; for (int d = 0; d < 39; d++) { if (v % 3 == 2) { ok = 0; break; } v /= 3; }
              if (ok) { cand++;
                  #pragma omp critical
                  printf("C %d %d %d %d %d %d\n", f, g, h, i, j, k); } } } } } }
    fprintf(stderr, "sextuples %lld, candidates %lld, %.1f s\n", cnt, cand, omp_get_wtime() - t0);
    return 0;
}
