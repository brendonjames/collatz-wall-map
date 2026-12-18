/* P0: the mx+1 self-encoding fixed-point tree.  pi_N(x) = sum_t d_t 2^t, d_t = parity of T^t(x), T(y) = (m y + 1)/2 (odd), y/2 (even).
   A level-n node is x mod 2^n with pi_n(x) = x mod 2^n; we carry Y = T^n(x) (x as its least representative) and U = # odd steps.
   Lift: bit n of pi(x + b 2^n) = parity(Y + b m^U) = parity(Y) xor b.  So the node splits (both children fixed) iff Y is even,
   and dies (no fixed child) iff Y is odd.  Child b carries Y' = T(Y + b m^U), U' = U + b.
   Exact in unsigned __int128 for N <= NMAX (guarded).  usage: fixtree434 m N    prints per level: n Fix(pi_n) splitters splitE splitO nodesE nodesO */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static int m, N; static u128 mp[200];
static long long fix[200], spl[200][2], nod[200][2]; static int ovf = 0;
static u128 T(u128 y){ return (y & 1) ? (m * y + 1) >> 1 : y >> 1; }
static void dfs(int n, u128 Y, int U){
  nod[n][U & 1]++; fix[n]++;
  if (n == N) return;
  if (Y & 1) return;
  spl[n][U & 1]++;
  for (int b = 0; b < 2; b++){
    u128 Yb = Y + (b ? mp[U] : 0);
    if (Yb < Y || Yb > (~(u128)0) / (u128)(2 * m)) { ovf = 1; continue; }
    dfs(n + 1, T(Yb), U + b); } }
int main(int c, char **v){
  m = atoi(v[1]); N = atoi(v[2]);
  mp[0] = 1; for (int i = 1; i < 200; i++) mp[i] = mp[i-1] * (u128)m;
  /* level 1: x = 0 (Y = 0, U = 0) and x = 1 (Y = T(1), U = 1) */
  dfs(1, 0, 0); dfs(1, T(1), 1);
  for (int n = 1; n <= N; n++) printf("%d %lld %lld %lld %lld %lld %lld\n", n, fix[n], spl[n][0] + spl[n][1], spl[n][0], spl[n][1], nod[n][0], nod[n][1]);
  if (ovf) printf("OVERFLOW (results above the first overflow level are lower bounds)\n");
  return 0; }
