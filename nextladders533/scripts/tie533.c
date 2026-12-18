/* Build 533 E2: the tie tube (491/462) run EXHAUSTIVELY over every integer z0 with seam m*: 8^(m*-1) < z0 <= 8^m* (491's seam rule,
   m* = smallest m with 8^m >= z0).  Twin map f(z) = (9z + d)/8, d = -z mod 8 centred in {-3..4}; gap e_t = f^t(z0 + 1) - f^t(z0), e_0 = 1;
   escape = first t with e_t >= 8; at level e the gap steps up iff the letter of z0 + e minus the letter of z0 pushes 9e + d_b - d_a past 8e.
   Exact in 128-bit integers (z grows by about 9/8 per step: below 2^100 for every t <= TM here).  Counts are exact, nothing sampled.
   Output: per post-seam age a = t - m* (a = -m*..TM-m*), level 1, 2, 3 visits and step-ups; escape histogram.
   usage: tie533 MSTAR TM */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef __int128 i128;
#define AMAX 400
static inline int let(i128 z){ int r = (int)(((-z) % 8 + 8) % 8); return r > 4 ? r - 8 : r; }
int main(int argc, char **argv){
  int M = atoi(argv[1]), TM = atoi(argv[2]);
  long long lo = 1; for (int i = 0; i < M - 1; i++) lo *= 8; long long hi = lo * 8;
  static unsigned long long V[4][AMAX], U[4][AMAX], H[AMAX + 2];
  #pragma omp parallel
  { unsigned long long v[4][AMAX], u[4][AMAX], h[AMAX + 2]; memset(v, 0, sizeof v); memset(u, 0, sizeof u); memset(h, 0, sizeof h);
    #pragma omp for schedule(dynamic, 4096)
    for (long long z0 = lo + 1; z0 <= hi; z0++){
      i128 a = z0; int e = 1, t = 0;
      while (t < TM && e < 8){
        int da = let(a), db = let(a + e); int ne = (9 * e + db - da) / 8;
        if (e <= 3){ v[e][t]++; if (ne > e) u[e][t]++; }
        a = (9 * a + da) / 8; e = ne; t++;
      }
      h[t]++;
    }
    #pragma omp critical
    { for (int e = 1; e <= 3; e++) for (int t = 0; t < TM; t++){ V[e][t] += v[e][t]; U[e][t] += u[e][t]; } for (int t = 0; t <= TM; t++) H[t] += h[t]; }
  }
  printf("mstar %d z0 in (%lld, %lld] count %lld TM %d\n", M, lo, hi, hi - lo, TM);
  for (int e = 1; e <= 3; e++){ printf("level %d", e); for (int t = 0; t < TM; t++) printf(" %llu/%llu", V[e][t], U[e][t]); printf("\n"); }
  printf("escape"); for (int t = 0; t <= TM; t++) printf(" %llu", H[t]); printf("\n");
  return 0; }
