/* Build 448: the (e3, e7) relay family  y = 3 mod 8 -> (9y + e3)/8,  y = 7 mod 8 -> (9y + e7)/8   (e3 = 5, e7 = 1 mod 8).
   B32 = (5, 9); B32P = (5, -7).
   mode tree E3 E7 D : the 415 tree (root z = 0, phase 9^d, coin c = (3 - z) mod 4, children t = c, c + 4, tilt popcount)
        to depth D; prints per depth n: Z_n(1/2), Z_n(1/4), min S (cheapest surviving input weight), #nodes.
        Signed 128-bit arithmetic; every y fed to a step is >= 3 and grows, so no wrap occurs (checked: abort if y < 0).
   mode ladder E3 E7 KMAX : least positive y with K consecutive free steps (y = 3 mod 4 each step), exact branch-and-bound as
        freecarry447 (classes mod 2^(3k-1)), K <= KMAX; prints K m_K.
   mode ghost E3 E7 YMAX : every positive y < YMAX whose free run never ends within 4096 steps, by cycle detection; prints cycles. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef __int128 i128; typedef unsigned long long u64;
static long E3, E7;
static inline i128 step(i128 y){ return ((y & 7) == 3) ? (9*y + E3) / 8 : (9*y + E7) / 8; }  /* exact division (y in the right class) */
static double Z1[64], Z2[64]; static int mS[64]; static u64 NN[64]; static i128 PW[64]; static int D;
static void dfs(int d, int S, i128 z){
  Z1[d] += ldexp(1.0, -S); Z2[d] += ldexp(1.0, -2*S); if (S < mS[d]) mS[d] = S; NN[d]++;
  if (d == D) return;
  int c = (int)((3 - (int)(z & 3)) & 3);
  for (int q = 0; q < 2; q++){ int t = c + 4*q; i128 y = z + (i128)t * PW[d]; if (y < 0){ fprintf(stderr, "neg\n"); exit(1); }
    dfs(d + 1, S + __builtin_popcount(t), step(y)); } }
static int freelen(i128 y, int cap){ int k = 0; while (k < cap && y > 0 && (y & 3) == 3){ y = step(y); k++; } return k; }
static i128 best; static int K;
static void bb(int k, i128 r){
  if (r >= best) return;
  if (k == K){ if (r > 0) best = r; return; }
  int e = 3*k - 1; if (e >= 120 || ((i128)1 << e) >= best - r){ if (r > 0 && freelen(r, K) >= K) best = r; return; }
  i128 mod = (i128)1 << e;
  for (int a = 0; a < 8; a++){ i128 y = r + (i128)a*mod; if (y >= best) break; if (y > 0 && freelen(y, k + 1) == k + 1) bb(k + 1, y);
    else if (y == 0) { /* 0 is not positive; still its class may hold positive lifts: handled by a >= 1 */ } } }
static void pr(i128 x){ char b[60]; int i = 59, neg = x < 0; b[i] = 0; if (neg) x = -x; if (!x) b[--i] = '0'; while (x){ b[--i] = '0' + (int)(x % 10); x /= 10; } if (neg) b[--i] = '-'; printf("%s", b + i); }
int main(int argc, char **argv){
  E3 = atol(argv[2]); E7 = atol(argv[3]);
  if (!strcmp(argv[1], "tree")){
    D = atoi(argv[4]); PW[0] = 1; for (int i = 1; i < 64; i++) PW[i] = PW[i-1]*9;
    for (int i = 0; i < 64; i++){ mS[i] = 1 << 20; Z1[i] = Z2[i] = 0; NN[i] = 0; }
    dfs(0, 0, 0);
    for (int n = 0; n <= D; n++) printf("T %d %.17g %.17g %d %llu\n", n, Z1[n], Z2[n], mS[n], NN[n]); return 0; }
  if (!strcmp(argv[1], "ladder")){
    int KMAX = atoi(argv[4]);
    for (K = 1; K <= KMAX; K++){ best = (i128)1 << 100;
      /* F_1 = {3 mod 4}: start from class 3 mod 4 */ bb(1, 3);
      printf("K %d m_K ", K); pr(best); printf("\n"); fflush(stdout); } return 0; }
  if (!strcmp(argv[1], "ghost")){
    long YM = atol(argv[4]); int found = 0;
    for (long y0 = 1; y0 < YM; y0++){ i128 y = y0; i128 seen[4097]; int n = 0; int cyc = -1;
      while (n < 4096 && y > 0 && (y & 3) == 3){ for (int i = 0; i < n; i++) if (seen[i] == y){ cyc = i; break; } if (cyc >= 0) break; seen[n++] = y; y = step(y); }
      if (cyc >= 0 && seen[cyc] == y0){ printf("CYCLE len %d :", n - cyc); for (int i = cyc; i < n; i++){ printf(" "); pr(seen[i]); } printf("\n"); found++; } }
    printf("GHOSTS %d\n", found); return 0; }
  return 1; }
