/* Build 583: two-bit census filter.  For 0 <= i < j <= J, the ternary digit sum of N = 2^i + 2^j is at least the digit sum of
   N mod 3^40 (the low 40 ternary digits of N are exactly the digits of N mod 3^40).  So a pair can have total digit sum w only if
   the low-40 digit sum is <= w.  Prints every pair (i, j) whose low-40 digit sum is <= WMAX; the exact digit sum is then computed
   in big integers by the driver.  3^40 < 2^64, and the sum of two residues < 2 * 3^40 < 2^65 is handled in 128 bits.
   usage: census583 IMIN IMAX J WMAX        (pairs with IMIN <= i <= IMAX, i < j <= J)                                     */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv){
  long imin = atol(argv[1]), imax = atol(argv[2]), J = atol(argv[3]); int WMAX = atoi(argv[4]);
  uint64_t M = 1; for (int k = 0; k < 40; k++) M *= 3;
  uint64_t *p2 = malloc(8 * (J + 1)); p2[0] = 1 % M; for (long e = 1; e <= J; e++) p2[e] = (uint64_t)(((u128)p2[e - 1] * 2) % M);
  long hits = 0, pairs = 0;
  #pragma omp parallel for schedule(dynamic, 16) reduction(+:hits, pairs)
  for (long i = imin; i <= imax; i++){
    for (long j = i + 1; j <= J; j++){
      pairs++;
      u128 s = (u128)p2[i] + p2[j]; uint64_t r = (uint64_t)(s % M); int ds = 0;
      for (int k = 0; k < 40 && ds <= WMAX; k++){ ds += r % 3; r /= 3; }
      if (ds <= WMAX){ hits++;
        #pragma omp critical
        printf("%ld %ld %d\n", i, j, ds); } } }
  fprintf(stderr, "pairs %ld hits %ld\n", pairs, hits); return 0; }
