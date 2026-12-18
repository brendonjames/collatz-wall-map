/* Build 417 E1: exact minimum positive starting value with K consecutive free (zero-digit) steps on the B32 relay
   (y = 3 mod 8 -> (9y+5)/8, y = 7 mod 8 -> (9y+9)/8; a step is free iff y = 3 mod 4).  Also the B32P relay
   (7-branch (9y-7)/8, positive ghost 7).
   F_k = { y : y, step(y), ..., step^(k-1)(y) all = 3 mod 4 } is a union of residue classes mod 2^(3k-1) (checked here:
   each class r of F_k mod 2^(3k-1) lifts to exactly 2 of its 8 lifts mod 2^(3k+2) that lie in F_(k+1)).
   m_K = the least positive element of F_K = the least class representative r in (0, 2^(3K-1)).
   Branch and bound: descendants of r are >= r, so prune r >= incumbent.  u128 arithmetic (exact for 3K + 2 <= 120).
   usage: free417 MACH KMAX   prints "K m_K nodes" lines and, for K <= 14, the class count of F_K. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int mach;
static inline u128 step(u128 y){
  if ((y & 7) == 3) return (9 * y + 5) >> 3;
  return mach == 0 ? (9 * y + 9) >> 3 : (9 * y - 7) >> 3; }
static int freelen(u128 y, int cap){ int k = 0; while (k < cap && (y & 3) == 3){ y = step(y); k++; } return k; }
static u128 best; static int K; static u64 nodes; static int lift_ok = 1;
/* r is a class of F_k mod 2^(3k-1) (k >= 1; F_1 = {3 mod 4}, modulus 2^2) */
static void dfs(int k, u128 r){
  nodes++;
  if (r >= best) return;
  if (k == K){ if (r > 0) best = r; return; }
  u128 mod = ((u128)1) << (3 * k - 1); int cnt = 0;
  for (int a = 0; a < 8; a++){
    u128 y = r + (u128)a * mod;
    if (freelen(y, k + 1) == k + 1){ cnt++; dfs(k + 1, y); } }
  if (cnt != 2) lift_ok = 0; }
static u64 count(int k, int kk, u128 r){
  if (k == kk) return 1; u128 mod = ((u128)1) << (3 * k - 1); u64 c = 0;
  for (int a = 0; a < 8; a++){ u128 y = r + (u128)a * mod; if (freelen(y, k + 1) == k + 1) c += count(k + 1, kk, y); }
  return c; }
static void pr128(u128 x){ char b[50]; int i = 49; b[i] = 0; if (!x) b[--i] = '0'; while (x){ b[--i] = '0' + (int)(x % 10); x /= 10; } printf("%s", b + i); }
int main(int argc, char **argv){
  mach = strcmp(argv[1], "B32") ? 1 : 0; int KMAX = atoi(argv[2]);
  for (K = 1; K <= KMAX; K++){
    best = ((u128)1) << (3 * K - 1); nodes = 0; lift_ok = 1; dfs(1, 3);
    printf("K %d m_K ", K); pr128(best); printf(" nodes %llu", nodes);
    if (K <= 14) printf(" classes %llu", count(1, K, 3));
    printf(" liftcheck %d\n", lift_ok); fflush(stdout); }
  return 0; }
