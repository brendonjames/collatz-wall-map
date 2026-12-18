/* Build 528 P0: census of seven-bit weight 3:  1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,
   0 < f < g < h < i < j < k <= KMAX.  (The bottom bit 2^0 is forced: a sum of three odd numbers is odd.)
   A value is a candidate when its low 39 ternary digits are all 0 or 1 with at most three 1s (a sum of three powers of 3,
   possibly with a carry when two exponents agree, has that shape below its top digit... we keep digit 2 out only when
   the three exponents are distinct; equal exponents give 2*3^a or 3^(a+1), which the Python recheck covers by testing
   every candidate exactly).  To stay complete for equal exponents we accept low-39 digit patterns with digit sum <= 3
   using digits 0, 1, 2.  Candidates are printed for an exact big-integer check in Python.
   usage: census7bit528 KMAX */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
#define M39 4052555153018976267ULL
int main(int argc, char **argv) {
    int K = atoi(argv[1]);
    uint64_t *P = malloc(sizeof(uint64_t) * (K + 1)); P[0] = 1;
    for (int t = 1; t <= K; t++) { unsigned __int128 x = (unsigned __int128)P[t - 1] * 2; P[t] = (uint64_t)(x % M39); }
    long long cnt = 0, cand = 0; double t0 = omp_get_wtime();
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:cnt, cand)
    for (int k = 6; k <= K; k++) for (int j = 5; j < k; j++) { uint64_t s2 = P[k] + P[j] + 1; if (s2 >= M39) s2 -= M39;
      for (int i = 4; i < j; i++) { uint64_t s3 = s2 + P[i]; if (s3 >= M39) s3 -= M39;
        for (int h = 3; h < i; h++) { uint64_t s4 = s3 + P[h]; if (s4 >= M39) s4 -= M39;
          for (int g = 2; g < h; g++) { uint64_t s5 = s4 + P[g]; if (s5 >= M39) s5 -= M39;
            for (int f = 1; f < g; f++) {
              uint64_t v = s5 + P[f]; if (v >= M39) v -= M39; cnt++;
              int ds = 0; for (int d = 0; d < 39 && v; d++) { ds += v % 3; if (ds > 3) break; v /= 3; }
              if (ds <= 3) { cand++;
                  #pragma omp critical
                  printf("C %d %d %d %d %d %d\n", f, g, h, i, j, k); } } } } } }
    fprintf(stderr, "septuples %lld, candidates %lld, %.1f s\n", cnt, cand, omp_get_wtime() - t0);
    return 0;
}
