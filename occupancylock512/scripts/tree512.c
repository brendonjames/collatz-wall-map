/* Build 512: one pass over the depth-30 digit tree (machines exactly as 445/476/509, shared code multistepneff509/scripts/common509.h).
   Per machine, exact integer counts:
     CNT[d][r][S]  # depth-d nodes whose image z has free run r (capped at RC) and popcount sum S
     INJ[d][r][S]  the same, restricted to nodes reached by a PAID digit t != 0 (the injection term of the F_r recursion)
     W[d][u][S]    # depth-d nodes with z = u mod 2^11 and popcount sum S (landing law for the k <= 4 certificates)
     MINZ[d][r]    least image z over depth-d nodes with free run exactly r (exact for B32 / B32P: z < 9^30 < 2^96)
     MAXZ[d]       largest image z at depth d
   usage: tree512 MACHINE out.bin out.txt     (out.bin: CNT, INJ, W as raw u64 arrays; out.txt: MINZ / MAXZ) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#include "common509.h"
#define MAXD 30
#define RC 40
#define SM 96
#define UB 11
typedef struct { u64 cnt[MAXD+1][RC+1][SM]; u64 inj[MAXD+1][RC+1][SM]; u64 W[MAXD+1][1<<UB][SM]; u128 minz[MAXD+1][RC+1]; u128 maxz[MAXD+1]; } Acc;
static u128 PW[64];
static inline int fr128(u128 z){ int k = 0; while (k < RC && (z & 3) == 3){ z = stepz(z); k++; } return k; }
static inline void rec(Acc *T, int d, int S, u128 z, int paid){
  int r = fr128(z); T->cnt[d][r][S]++; if (paid) T->inj[d][r][S]++;
  T->W[d][(u64)z & ((1u << UB) - 1)][S]++;
  if (z < T->minz[d][r]) T->minz[d][r] = z; if (z > T->maxz[d]) T->maxz[d] = z; }
static void dfs(Acc *T, int d, int S, u128 z, int paid){
  rec(T, d, S, z, paid); if (d == MAXD) return;
  int c = (int)((3 - (int)(z & 3)) & 3);
  dfs(T, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]), c != 0);
  dfs(T, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d]), 1); }
#define F 8
static int fS[1<<F], fP[1<<F]; static u128 fz[1<<F]; static int nf;
static void gen(Acc *T, int d, int S, u128 z, int paid){
  if (d == F){ fS[nf] = S; fz[nf] = z; fP[nf] = paid; nf++; return; }
  rec(T, d, S, z, paid);
  int c = (int)((3 - (int)(z & 3)) & 3);
  gen(T, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]), c != 0);
  gen(T, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d]), 1); }
int main(int argc, char **argv){
  setmach(argv[1]); PW[0] = 1; for (int i = 1; i < 64; i++) PW[i] = PW[i-1]*PP;
  double t0 = omp_get_wtime(); int nt = omp_get_max_threads();
  Acc **acc = calloc(nt, sizeof(Acc*));
  for (int i = 0; i < nt; i++){ acc[i] = calloc(1, sizeof(Acc)); memset(acc[i]->minz, 0xff, sizeof acc[i]->minz); }
  nf = 0; gen(acc[0], 0, 0, 0, 0);
  #pragma omp parallel for schedule(dynamic,1)
  for (int i = 0; i < nf; i++) dfs(acc[omp_get_thread_num()], F, fS[i], fz[i], fP[i]);
  Acc *T = acc[0];
  for (int t = 1; t < nt; t++){ Acc *B = acc[t];
    u64 *a = &T->cnt[0][0][0], *b = &B->cnt[0][0][0]; size_t n = (sizeof T->cnt + sizeof T->inj + sizeof T->W) / 8;
    for (size_t i = 0; i < n; i++) a[i] += b[i];
    for (int d = 0; d <= MAXD; d++){ for (int r = 0; r <= RC; r++) if (B->minz[d][r] < T->minz[d][r]) T->minz[d][r] = B->minz[d][r]; if (B->maxz[d] > T->maxz[d]) T->maxz[d] = B->maxz[d]; } }
  FILE *f = fopen(argv[2], "wb"); fwrite(T->cnt, 1, sizeof T->cnt, f); fwrite(T->inj, 1, sizeof T->inj, f); fwrite(T->W, 1, sizeof T->W, f); fclose(f);
  FILE *g = fopen(argv[3], "w"); fprintf(g, "MACHINE %s MAXD %d RC %d SM %d UB %d sec %.1f\n", argv[1], MAXD, RC, SM, UB, omp_get_wtime() - t0);
  for (int d = 0; d <= MAXD; d++){ fprintf(g, "MAXZ %d %llx %llx\n", d, (u64)(T->maxz[d] >> 64), (u64)T->maxz[d]);
    for (int r = 0; r <= RC; r++) if (T->minz[d][r] != ~(u128)0) fprintf(g, "MINZ %d %d %llx %llx\n", d, r, (u64)(T->minz[d][r] >> 64), (u64)T->minz[d][r]); }
  fclose(g); printf("%s done %.1f s\n", argv[1], omp_get_wtime() - t0); return 0; }
