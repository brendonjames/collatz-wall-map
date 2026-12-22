/* Build 569: arbitrary-root relay-tree walker for the entry-delay atlas (same tree as jointtilt559/scripts/walk559.c, positive roots only).
   Node (z, depth s): letter c = (3 - z) mod 4, children z' = step(z + t 9^(E0+s)), t in {c, c+4}, weight popcount(t);
   step(y) = (9y+5)/8 if y = 3 mod 8 else (9y+9)/8 (B32) or (9y-7)/8 (B32P). Roots z0 > 0, so every image stays positive; unsigned 128-bit
   is exact while 9 * z < 2^128 (checked at every node: z < 2^124, else abort).
   usage: entry569 MACHINE(0|1) D E0 ROOTFILE OUT     ROOTFILE lines: "tag z0"; OUT lines: "R idx d u S count" (u = image mod 4), d = 1..D.
   Roots are processed in parallel (one OpenMP thread per root, dynamic). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define DM 32
#define SM 100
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
  FILE *f = fopen(argv[4], "r"); char tag[64], num[128]; u128 R[4096]; int n = 0;
  while (fscanf(f, "%63s %127s", tag, num) == 2) R[n++] = parse(num); fclose(f);
  FILE *o = fopen(argv[5], "w"); double t0 = omp_get_wtime();
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < n; i++){
    Acc *A = calloc(1, sizeof(Acc)); walk(A, R[i], 0, 0);
    #pragma omp critical
    { for (int d = 1; d <= D; d++) for (int u = 0; u < 4; u++) for (int s = 0; s < SM; s++) if (A->h[d][u][s]) fprintf(o, "R %d %d %d %d %llu\n", i, d, u, s, A->h[d][u][s]);
      fflush(o); }
    free(A); }
  fprintf(o, "END roots %d D %d E0 %d machine %d sec %.1f overflow %d\n", n, D, E0, mach, omp_get_wtime() - t0, ovf); fclose(o);
  return ovf; }
