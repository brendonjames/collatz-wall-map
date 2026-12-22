/* Build 595: cut-depth subtree walker (a widened copy of subtreedelay569/scripts/entry569.c).
   Node (z, depth s): letter c = (3 - z) mod 4, children z' = step(z + t 9^(E0+s)), t in {c, c+4}, weight popcount(t);
   step(y) = (9y+5)/8 if y = 3 mod 8 else (9y+9)/8 (B32) or (9y-7)/8 (B32P).
   The roots are the 2^E0 depth-E0 nodes of the real root-0 tree, so the digit clock starts at E0 and every subtree is literally a piece
   of the depth-(E0+D) tree. Unsigned 128-bit, exact while z < 2^124 (checked at every node; abort flag).
   usage: subtree595 MACHINE D E0 ROOTFILE OUT    ROOTFILE lines "tag z0 S0"; OUT lines "R idx d u S count" (u = image mod 4), d = 1..D. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define DM 34
#define SM 128
static int mach, D, E0; static u128 P9[80]; static volatile int ovf = 0;
typedef struct { u64 h[DM+1][4][SM]; } Acc;
static inline u128 step(u128 y){ if ((y & 7) == 3) return (9*y + 5) >> 3; return mach ? (9*y - 7) >> 3 : (9*y + 9) >> 3; }
static void walk(Acc *A, u128 z, int s, int S){
  if (s == D) return;
  int c = (int)((3 - (int)(z & 3)) & 3);
  for (int b = 0; b < 2; b++){
    int t = c + 4*b; u128 y = z + (u128)t * P9[E0 + s]; if (y >> 124) ovf = 1;
    u128 zz = step(y); int SS = S + __builtin_popcount(t);
    A->h[s + 1][(int)(zz & 3)][SS]++; walk(A, zz, s + 1, SS); } }
static u128 parse(const char *p){ u128 v = 0; while (*p >= '0' && *p <= '9') v = v*10 + (u128)(*p++ - '0'); return v; }
int main(int argc, char **argv){
  mach = atoi(argv[1]); D = atoi(argv[2]); E0 = atoi(argv[3]); if (D > DM){ fprintf(stderr, "D too big\n"); return 1; }
  P9[0] = 1; for (int i = 1; i < 80; i++) P9[i] = P9[i-1] * 9;
  FILE *f = fopen(argv[4], "r"); char tag[64], num[128]; int s0; u128 R[4096]; int n = 0;
  while (fscanf(f, "%63s %127s %d", tag, num, &s0) == 3) R[n++] = parse(num); fclose(f);
  FILE *o = fopen(argv[5], "w"); double t0 = omp_get_wtime();
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < n; i++){
    Acc *A = calloc(1, sizeof(Acc)); walk(A, R[i], 0, 0);
    #pragma omp critical
    { for (int d = 1; d <= D; d++) for (int u = 0; u < 4; u++) for (int s = 0; s < SM; s++) if (A->h[d][u][s]) fprintf(o, "R %d %d %d %d %llu\n", i, d, u, s, A->h[d][u][s]);
      fprintf(o, "DONE %d %.1f\n", i, omp_get_wtime() - t0); fflush(o); }
    free(A); }
  fprintf(o, "END roots %d D %d E0 %d machine %d sec %.1f overflow %d\n", n, D, E0, mach, omp_get_wtime() - t0, ovf); fclose(o);
  return ovf; }
