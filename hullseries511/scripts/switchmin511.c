/* Build 511 P0(a): exact s-switch minima m_K(s) for K = 2..28 on a relay (e3, e7).
   Every class of F_K is a switch word eps_0..eps_{K-2} (eps_t = 1 <=> letter L' at step t); its least positive member r < 2^(3K-1)
   is S mod 2^(3K-1) with S = -e3 + sum eps_t D_t, and r's own K-th letter is bit 3K-1 of S (the carry identity of Build 510);
   r + 2^(3K-1) carries the other K-th letter. So the least integer with a given full K-letter word is one of those two.
   Gray-code walk over all 2^(K-1) words; best[s] = least integer whose K-letter free word has exactly s letter switches.
   usage: switchmin511 e3 e7 Kmax   (D_t mod 2^(3K) passed on stdin per K, one hex u128 per line, high then low 64 bits) */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
int main(int argc, char **argv){
  int Kmax = atoi(argv[1]);
  for (int K = 2; K <= Kmax; K++){
    int n = 3*K; u128 M = ((u128)1 << n) - 1, half = ((u128)1 << (n - 1)) - 1; u128 D[64]; u64 hi, lo; u128 S;
    scanf("%llx %llx", &hi, &lo); S = (((u128)hi << 64) | lo) & M;
    for (int t = 0; t < K - 1; t++){ scanf("%llx %llx", &hi, &lo); D[t] = (((u128)hi << 64) | lo) & M; }
    u128 best[70]; for (int s = 0; s < 70; s++) best[s] = ~(u128)0;
    u64 N = 1ULL << (K - 1); u64 gray = 0;
    for (u64 g = 0; g < N; g++){
      if (g){ u64 ng = g ^ (g >> 1); int j = __builtin_ctzll(ng ^ gray); S = (ng >> j & 1) ? (S + D[j]) & M : (S - D[j]) & M; gray = ng; }
      u128 r = S & half; int last = (int)((S >> (n - 1)) & 1);
      u64 w = gray | ((u64)last << (K - 1));           /* full K-letter word of r */
      int sw = __builtin_popcountll((w ^ (w >> 1)) & ((1ULL << (K - 1)) - 1));
      if (r < best[sw]) best[sw] = r;
      u64 w2 = w ^ (1ULL << (K - 1)); int sw2 = __builtin_popcountll((w2 ^ (w2 >> 1)) & ((1ULL << (K - 1)) - 1));
      u128 r2 = r + ((u128)1 << (n - 1)); if (r2 < best[sw2]) best[sw2] = r2; }
    printf("K %d", K);
    for (int s = 0; s < K; s++){ if (best[s] == ~(u128)0) printf(" -"); else printf(" %llx:%llx", (u64)(best[s] >> 64), (u64)best[s]); }
    printf("\n"); fflush(stdout); }
  return 0; }
