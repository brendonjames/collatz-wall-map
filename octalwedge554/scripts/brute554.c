/* Build 554: brute-force audit of the input-octal bijection. For every start T in [1, 8^E) (no tree at all), compute its free run
   f (consecutive T = 3 mod 4 steps, capped at RC) on the chosen machine; if f >= e, where e = number of octal digits of T,
   count it in OUT[e][min(f - e, RC)][popcount(T)].  The bijection predicts OUT == Build 553's INJ[e][r][S] exactly.
   usage: brute554 MACHINE E   (MACHINE = B32 | B32P | B52), prints "e r S count" lines.  Compiled and run in /tmp only. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define RC 64
static int mach;
static inline u128 st(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
int main(int argc, char **argv){
  mach = !strcmp(argv[1], "B32") ? 0 : !strcmp(argv[1], "B32P") ? 1 : 2; int E = atoi(argv[2]);
  u64 N = 1ULL << (3*E); int nt = omp_get_max_threads();
  u64 (*acc)[E + 1][RC + 1][3*E + 1] = calloc((size_t)nt, sizeof *acc);
  #pragma omp parallel for schedule(static, 1 << 16)
  for (u64 T = 1; T < N; T++){
    if ((T & 3) != 3) continue;
    int e = (64 - __builtin_clzll(T) + 2) / 3;
    u128 y = T; int f = 0; while (f < RC + e && (y & 3) == 3){ y = st(y); f++; }
    if (f < e) continue;
    int r = f - e; if (r > RC) r = RC;
    acc[omp_get_thread_num()][e][r][__builtin_popcountll(T)]++; }
  for (int e = 1; e <= E; e++) for (int r = 0; r <= RC; r++) for (int S = 0; S <= 3*E; S++){
    u64 s = 0; for (int t = 0; t < nt; t++) s += acc[t][e][r][S]; if (s) printf("%d %d %d %llu\n", e, r, S, s); }
  return 0; }
