/* Build 413 tree engine.  Same machines, coin rule and tilt as walshfive407/tree407.c and key3ghost412/e2_desertmass412.c:
   depth-m node with image z (u128), phase h = P^m, coin c = least t with z + t h = 3 mod 4,
   children t = c, c + 4 with tilt 2^-popcount(t), next image step(z + t h).  Root z = 0 at depth 0.
   Per depth m = 0..28 it records, exactly:
     RES[m][z mod 2^14]  tilted mass, scaled by 2^84 (u128)
     CNT[m][S]           number of depth-m nodes with tilt exponent S   (so Z_m(rho) = sum_S CNT[m][S] rho^S exactly)
     CNTL[m][S]          number of depth-m nodes whose 1-step landing atom has exponent S + popcount(c)
   usage: tree413 MACH out.bin   (MACH = B32 | B32P | B52) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define MAXN 28
#define W 90
#define RB 14
static int mach; static u128 PW[70];
static u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3; }
static int coin(u128 y, u128 h){ for (int t = 0; t < 8; t++) if (((int)((y + (u128)t * h) & 3)) == 3) return t; return -1; }
typedef struct { u128 RES[MAXN + 1][1 << RB]; u64 CNT[MAXN + 1][W], CNTL[MAXN + 1][W]; } Acc;
static void dfs(Acc *A, int m, int S, u128 z){
  int c = coin(z, PW[m]);
  A->RES[m][(int)(z & ((1 << RB) - 1))] += ((u128)1) << (84 - S);
  A->CNT[m][S]++; A->CNTL[m][S + __builtin_popcount(c)]++;
  if (m == MAXN) return;
  for (int q = 0; q < 2; q++){ int t = c + 4 * q; dfs(A, m + 1, S + __builtin_popcount(t), step(z + (u128)t * PW[m])); }
}
#define D 10
typedef struct { int m, S; u128 z; } Node; static Node fr[1 << D]; static int nfr;
static void top(Acc *A, int m, int S, u128 z){
  if (m == D){ fr[nfr].m = m; fr[nfr].S = S; fr[nfr].z = z; nfr++; return; }
  int c = coin(z, PW[m]);
  A->RES[m][(int)(z & ((1 << RB) - 1))] += ((u128)1) << (84 - S);
  A->CNT[m][S]++; A->CNTL[m][S + __builtin_popcount(c)]++;
  for (int q = 0; q < 2; q++){ int t = c + 4 * q; top(A, m + 1, S + __builtin_popcount(t), step(z + (u128)t * PW[m])); }
}
int main(int argc, char **argv){
  u64 P;
  if (!strcmp(argv[1], "B32")) { mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")) { mach = 1; P = 9; } else { mach = 2; P = 25; }
  PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i - 1] * (u128)P;
  Acc *A = calloc(1, sizeof(Acc)); nfr = 0; top(A, 0, 0, 0);
  int nt = omp_get_max_threads(); Acc **acc = calloc(nt, sizeof(Acc *)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(Acc));
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nfr; i++) dfs(acc[omp_get_thread_num()], fr[i].m, fr[i].S, fr[i].z);
  for (int i = 0; i < nt; i++){
    for (size_t j = 0; j < sizeof(A->RES) / 16; j++) ((u128 *)A->RES)[j] += ((u128 *)acc[i]->RES)[j];
    for (size_t j = 0; j < sizeof(A->CNT) / 8; j++){ ((u64 *)A->CNT)[j] += ((u64 *)acc[i]->CNT)[j]; ((u64 *)A->CNTL)[j] += ((u64 *)acc[i]->CNTL)[j]; } }
  FILE *f = fopen(argv[2], "wb"); fwrite(A, sizeof(Acc), 1, f); fclose(f);
  fprintf(stderr, "%s: %d frontier nodes, Acc %zu bytes\n", argv[1], nfr, sizeof(Acc)); return 0; }
