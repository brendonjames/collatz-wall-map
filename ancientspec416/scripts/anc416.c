/* Build 416: ancestor laws at the squared tilt, high resolution.
   Same tree as key3lca414/lca414.c and key3golden415/tree415.c (coin c = (3 - z) mod 4, children t = c, c + 4,
   tilt rho^popcount(t), next image step(z + t P^d), root z = 0).  u128 wrap arithmetic: exact mod 2^(128 - 3d).
   For every depth d <= DMAX it accumulates the tilted mass mod 2^K (K = 21) at two squared tilts:
     W1[d][z mod 2^K] += (1/4)^S      (rho = 1/2)
     W2[d][z mod 2^K] += (16/49)^S    (rho = 4/7)
   in double precision.  usage: anc416 MACH DMAX out.bin   (writes W1 then W2, each (DMAX+1) x 2^K doubles) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define K 21
static int mach, DMAX; static u128 PW[70]; static double *W1, *W2, P1[100], P2[100];
static inline u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3; }
static void dfs(int d, int S, u128 z){
  size_t i = (size_t)d * (1u << K) + (size_t)(z & ((1u << K) - 1));
  W1[i] += P1[S]; W2[i] += P2[S];
  if (d == DMAX) return;
  int c = (int)((3 - (int)(z & 3)) & 3);
  dfs(d + 1, S + __builtin_popcount(c), step(z + (u128)c * PW[d]));
  dfs(d + 1, S + __builtin_popcount(c + 4), step(z + (u128)(c + 4) * PW[d])); }
int main(int argc, char **argv){
  u64 P;
  if (!strcmp(argv[1], "B32")) { mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")) { mach = 1; P = 9; } else { mach = 2; P = 25; }
  DMAX = atoi(argv[2]);
  PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i - 1] * (u128)P;
  P1[0] = P2[0] = 1; for (int s = 1; s < 100; s++){ P1[s] = P1[s - 1] * 0.25; P2[s] = P2[s - 1] * (16.0 / 49.0); }
  size_t N = (size_t)(DMAX + 1) << K; W1 = calloc(N, 8); W2 = calloc(N, 8);
  dfs(0, 0, 0);
  FILE *f = fopen(argv[3], "wb"); fwrite(W1, 8, N, f); fwrite(W2, 8, N, f); fclose(f); return 0; }
