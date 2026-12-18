/* Build 509 P0: the k-step mass identity as an exact integer-polynomial identity.
   Z_{d+k}(x) = sum over depth-d nodes v of x^{S_v} M_k(z_v mod 2^(3k-1), P^d mod 2^(3k-1))(x),   d <= 24, k <= 6, d + k <= 30.
   M_k is taken from a table indexed ONLY by (z mod 2^(3k-1), phase); the left side is the depth-(d+k) count polynomial of the real tree.
   Equality of every coefficient proves the fiber law on every node at once and gives the N_eff ratio identity at every tilt.
   usage: ident509 MACHINE out.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#include "common509.h"
#define DT 30
#define DM 24
#define KM 6
#define SM 96
static unsigned char *TAB[KM+1][DM+1]; static int TL[KM+1];
typedef struct { u64 C[DT+1][SM]; u64 R[DM+1][KM+1][SM]; } Acc;
static u128 PW[DT+2];
static void dfs(Acc *A, int d, int S, u128 z){
  A->C[d][S]++;
  if (d <= DM) for (int k = 1; k <= KM && d + k <= DT; k++){ u64 u = (u64)z & ((1ULL << (3*k-1)) - 1); unsigned char *p = TAB[k][d] + u*TL[k]; for (int j = 0; j < TL[k]; j++) A->R[d][k][S+j] += p[j]; }
  if (d == DT) return;
  int c = (int)((3 - (int)(z & 3)) & 3);
  dfs(A, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]));
  dfs(A, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d])); }
#define F 8
static int fS[1<<F]; static u128 fz[1<<F]; static int nf;
static void gen(Acc *A, int d, int S, u128 z){
  if (d == F){ fS[nf] = S; fz[nf] = z; nf++; return; }
  A->C[d][S]++;
  for (int k = 1; k <= KM; k++){ u64 u = (u64)z & ((1ULL << (3*k-1)) - 1); unsigned char *p = TAB[k][d] + u*TL[k]; for (int j = 0; j < TL[k]; j++) A->R[d][k][S+j] += p[j]; }
  int c = (int)((3 - (int)(z & 3)) & 3);
  gen(A, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d])); gen(A, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d])); }
int main(int argc, char **argv){
  setmach(argv[1]); PW[0] = 1; for (int i = 1; i <= DT + 1; i++) PW[i] = PW[i-1]*PP;
  double t0 = omp_get_wtime();
  for (int k = 1; k <= KM; k++){ TL[k] = 3*k + 1; u64 n = 1ULL << (3*k - 1);
    for (int d = 0; d <= DM; d++){ TAB[k][d] = calloc(n * TL[k], 1); u64 h = (u64)(PW[d] & (n - 1));
      #pragma omp parallel for schedule(dynamic,1024)
      for (u64 u = 0; u < n; u++){ unsigned tmp[32] = {0}; subpoly(u, h, k, tmp, 0); for (int j = 0; j < TL[k]; j++) TAB[k][d][u*TL[k] + j] = (unsigned char)tmp[j]; } } }
  double t1 = omp_get_wtime();
  int nt = omp_get_max_threads(); Acc **acc = calloc(nt, sizeof(Acc*)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(Acc));
  nf = 0; gen(acc[0], 0, 0, 0);
  #pragma omp parallel for schedule(dynamic,1)
  for (int i = 0; i < nf; i++) dfs(acc[omp_get_thread_num()], F, fS[i], fz[i]);
  for (int t = 1; t < nt; t++){ for (int d = 0; d <= DT; d++) for (int s = 0; s < SM; s++) acc[0]->C[d][s] += acc[t]->C[d][s];
    for (int d = 0; d <= DM; d++) for (int k = 0; k <= KM; k++) for (int s = 0; s < SM; s++) acc[0]->R[d][k][s] += acc[t]->R[d][k][s]; }
  FILE *f = fopen(argv[2], "w");
  fprintf(f, "MACHINE %s tables %.1f s tree %.1f s\n", argv[1], t1 - t0, omp_get_wtime() - t1);
  for (int d = 0; d <= DT; d++){ fprintf(f, "C %d", d); for (int s = 0; s < SM; s++) fprintf(f, " %llu", acc[0]->C[d][s]); fprintf(f, "\n"); }
  for (int d = 0; d <= DM; d++) for (int k = 1; k <= KM && d + k <= DT; k++){ fprintf(f, "R %d %d", d, k); for (int s = 0; s < SM; s++) fprintf(f, " %llu", acc[0]->R[d][k][s]); fprintf(f, "\n"); }
  fclose(f); printf("%s done %.1f s\n", argv[1], omp_get_wtime() - t0); return 0; }
