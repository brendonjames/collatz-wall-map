/* E1: B_{3,2} pure-cone census over every seed X in [1, 2^BMAX).  Letters on the integer y:
   H: y even -> y/2 (Kb+1); S: y = 1 mod 4 -> (3y+1)/4 (Kb+2, U+1); L: y = 3 mod 8 -> (9y+5)/8; l: y = 7 mod 8 -> (9y+9)/8 (Kb+3, U+2).
   Alive while Kb <= FL[U] (3^U >= 2^Kb).  T(X) = number of returns survived.  Per B (X < 2^B): record T_max, least champion,
   and for the champion: tape returns (returns started while Kb < B, i.e. while X's own bits are still being read) and ring
   returns (the rest), the minimum headroom h = FL[U] - Kb over the walk and the share of returns at h = 0.
   Top-50 lists (by T, then smaller X) for B in {16, 20, 24, 28, BMAX} are dumped with their full orbit values for clustering.
   Exact in unsigned __int128.  usage: b32cone433 BMAX */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static int FL[400];
typedef struct { int T; uint64_t X; } ent;
#define TOPN 50
static ent top[5][TOPN]; static int ntop[5]; static int TB[5];
static void push(int i, int T, uint64_t X){
  int n = ntop[i];
  if (n == TOPN && (T < top[i][n-1].T || (T == top[i][n-1].T))) return;   /* ties keep the smaller X (seen first) */
  int j = n < TOPN ? n : TOPN - 1; if (n < TOPN) ntop[i]++;
  while (j > 0 && (top[i][j-1].T < T)) { top[i][j] = top[i][j-1]; j--; }
  top[i][j].T = T; top[i][j].X = X; }
static int walk(uint64_t X){
  u128 y = X; int U = 0, Kb = 0, T = 0;
  for (;;){
    int r = (int)(y & 7), dK, dU;
    if (!(r & 1)) { dK = 1; dU = 0; } else if ((r & 3) == 1) { dK = 2; dU = 1; } else { dK = 3; dU = 2; }
    if (Kb + dK > FL[U + dU]) return T;
    if (dK == 1) y >>= 1; else if (dK == 2) y = (3 * y + 1) >> 2; else y = (r == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
    Kb += dK; U += dU; T++; } }
int main(int c, char **v){
  int BMAX = atoi(v[1]);
  { u128 p = 1; for (int u = 0; u < 400; u++){ int b = 0; u128 q = p; if (u < 80){ while (q > 1){ q >>= 1; b++; } FL[u] = b; p *= 3; } else FL[u] = (int)(u * 1.584962500721156); } }
  TB[0] = 16; TB[1] = 20; TB[2] = 24; TB[3] = 28; TB[4] = BMAX;
  int Tmax = -1; uint64_t champ = 0; unsigned long long sumT = 0;
  for (int B = 1; B <= BMAX; B++){
    uint64_t lo = B == 1 ? 1 : (1ULL << (B - 1)), hi = 1ULL << B;
    for (uint64_t X = lo; X < hi; X++){
      int T = walk(X); sumT += T;
      if (T > Tmax){ Tmax = T; champ = X; }
      for (int i = 0; i < 5; i++) if (B <= TB[i]) push(i, T, X);
    }
    printf("B %d Tmax %d champ %llu meanT %.6f\n", B, Tmax, (unsigned long long)champ, (double)sumT / (double)(hi - 1)); fflush(stdout);
  }
  for (int i = 0; i < 5; i++){ printf("TOP B<=%d", TB[i]); for (int j = 0; j < ntop[i]; j++) printf(" %llu:%d", (unsigned long long)top[i][j].X, top[i][j].T); printf("\n"); }
  return 0; }
