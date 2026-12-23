/* Build 601: exact k-step corner multipliers (C version of kstep601.py, used for k = 4, 5).
   For every state (B mod 8^k, c = 9^s mod 8^k) sum over the 2^k switch strings of x^(sum pop Q), x = 16/49.
   Exact: value * 49^(3k) = sum_S n_S 16^S 49^(3k - S) is an integer (u128 for k <= 5).
   Output: max and min numerators with their states.  usage: kstep601 MACH K */
#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64; typedef long long i64;
static int mach, K; static u64 MOD; static u128 W[32];
static void rec(i64 b, u64 c, int depth, int S, u64 *cnt){
  if (depth == K){ cnt[S]++; return; }
  for (int e = 0; e < 2; e++){
    int Q; i64 nb;
    if (!mach){ Q = (int)(((-b - e) % 8 + 8) % 8); nb = 9*b + e + (i64)(c * (u64)Q % MOD); }
    else { Q = (int)(((3*e - b) % 8 + 8) % 8); nb = 9*b - 3*e + (i64)(c * (u64)Q % MOD); }
    nb = (nb / 8) % (i64)MOD; if (nb < 0) nb += MOD;
    rec(nb, c * 9 % MOD, depth + 1, S + __builtin_popcount(Q), cnt); } }
static void p128(u128 v){ char s[50]; int i = 49; s[i] = 0; if (!v){ printf("0"); return; } while (v){ s[--i] = '0' + (int)(v % 10); v /= 10; } printf("%s", s + i); }
int main(int argc, char **argv){
  mach = atoi(argv[1]); K = atoi(argv[2]); MOD = 1; for (int i = 0; i < K; i++) MOD *= 8;
  int T = 3 * K; for (int S = 0; S <= T; S++){ u128 v = 1; for (int i = 0; i < S; i++) v *= 16; for (int i = 0; i < T - S; i++) v *= 49; W[S] = v; }
  u64 *pw = malloc(sizeof(u64) * MOD); u64 np = 0, v = 1; do { pw[np++] = v; v = v * 9 % MOD; } while (v != 1);
  u128 gM = 0, gm = ~(u128)0; u64 aMB = 0, aMc = 0, amB = 0, amc = 0;
  #pragma omp parallel
  { u128 M = 0, m = ~(u128)0; u64 MB = 0, Mc = 0, mB = 0, mc = 0; u64 cnt[32];
    #pragma omp for schedule(dynamic, 64)
    for (u64 B = 0; B < MOD; B++) for (u64 j = 0; j < np; j++){
      for (int S = 0; S <= T; S++) cnt[S] = 0;
      rec((i64)B, pw[j], 0, 0, cnt);
      u128 val = 0; for (int S = 0; S <= T; S++) val += (u128)cnt[S] * W[S];
      if (val > M){ M = val; MB = B; Mc = pw[j]; } if (val < m){ m = val; mB = B; mc = pw[j]; } }
    #pragma omp critical
    { if (M > gM){ gM = M; aMB = MB; aMc = Mc; } if (m < gm){ gm = m; amB = mB; amc = mc; } } }
  printf("mach %d k %d states %llu max_num ", mach, K, (unsigned long long)(MOD * np)); p128(gM);
  printf(" at B=%llu c=%llu min_num ", (unsigned long long)aMB, (unsigned long long)aMc); p128(gm);
  printf(" at B=%llu c=%llu denom 49^%d\n", (unsigned long long)amB, (unsigned long long)amc, T);
  return 0; }
