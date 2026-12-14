/* Build 407 tree engine (B32 = B_{3,2}, B32P, B52 = B_{5,2}), same machines and coin rule as mirrorodd373/tree373.c.
   Records exact integer counts C[n][w][z_n mod 2^11] for n <= 28 (w = tilt exponent S_2 of the word, rho = 1/2 weight 2^-w).
   Images are u128 (low 128 - 3n bits exact).  usage: tree407 MACH MMAX out.bin */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int mach; static u128 PW[70]; static u64 P;
static int ok(u128 y){ return (int)(y & 3) == 3; }
static u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3; }
static int coin(u128 y, u128 h){ for (int t = 0; t < 8; t++) if (ok(y + (u128)t * h)) return t; return -1; }
#define MAXN 28
#define W 90
#define B11 2048
static int MMAX;
static void dfs(u64 *C, int m, int w, u128 y){
  C[((size_t)m * W + w) * B11 + (int)(y & (B11 - 1))]++;
  if (m == MMAX) return;
  int c = coin(y, PW[m]);
  for (int q = 0; q < 2; q++){ int t = c + 4 * q; dfs(C, m + 1, w + __builtin_popcount(t), step(y + (u128)t * PW[m])); }
}
typedef struct { int m, w; u128 y; } Node; static Node fr[1 << 12]; static int nfr;
static void front(u64 *C, int m, int w, u128 y, int D){
  if (m == D){ fr[nfr].m = m; fr[nfr].w = w; fr[nfr].y = y; nfr++; return; }
  C[((size_t)m * W + w) * B11 + (int)(y & (B11 - 1))]++;
  int c = coin(y, PW[m]);
  for (int q = 0; q < 2; q++){ int t = c + 4 * q; front(C, m + 1, w + __builtin_popcount(t), step(y + (u128)t * PW[m]), D); }
}
int main(int argc, char **argv){
  if (!strcmp(argv[1], "B32")) { mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")) { mach = 1; P = 9; } else { mach = 2; P = 25; }
  MMAX = atoi(argv[2]); PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i - 1] * (u128)P;
  size_t sz = (size_t)(MAXN + 1) * W * B11; u64 *g = calloc(sz, 8); nfr = 0; front(g, 0, 0, 0, 10);
  int nt = omp_get_max_threads(); u64 **hs = calloc(nt, sizeof(u64*)); for (int i = 0; i < nt; i++) hs[i] = calloc(sz, 8);
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nfr; i++) dfs(hs[omp_get_thread_num()], fr[i].m, fr[i].w, fr[i].y);
  for (int i = 0; i < nt; i++) for (size_t j = 0; j < sz; j++) g[j] += hs[i][j];
  FILE *f = fopen(argv[3], "wb"); fwrite(g, 8, sz, f); fclose(f); return 0; }
