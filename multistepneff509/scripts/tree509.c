/* Build 509: one pass over the depth-28 tree (machines as 445/476).
   (a) exact shell counts: CNT[d][r][S] = # depth-d nodes with freerun(z_v) = r (capped at RC) and popcount sum S;
   (b) landing weights W[d][u][i] = sum of w_i^{S_v} over depth-d nodes with z_v = u mod 2^14 (w = 1/2, 1/4, 4/7, 16/49; doubles), for TV;
   (c) sliding block factor Q_8(v; 12) (476's definition) at depths 0..16 for rho = 1/2, 4/7; argmax node per depth with its
       freerun r(v), the max freerun over its 2 children and over its 4 grandchildren.
   usage: tree509 MACHINE out.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#include "common509.h"
#define MAXD 28
#define RC 20
#define SM 90
#define UB 14
#define HQ 12
#define KQ 8
#define GQ 4
static const double RH[2] = {0.5, 4.0/7.0}; static const double WV[4] = {0.5, 0.25, 4.0/7.0, 16.0/49.0};
static u128 PW[40]; static double PWR[2][4]; static double PWV[4][SM];
typedef struct { u64 cnt[MAXD+1][RC+1][SM]; double W[MAXD+1][1<<UB][4]; double qmax[17][2]; u64 qz[17][2]; int qr[17][2], qc[17][2], qg[17][2]; u64 qn[17][2]; double qsum[17][2]; } Acc;
typedef struct { double Z[2][HQ+1]; double A[2][KQ+1]; int r, mc; } Ret;   /* r = freerun of z, mc = max r over children */
static void dfs(Acc *T, int d, int S, u128 z, Ret *o){
  int r = fr64((u64)z, RC);
  T->cnt[d][r][S]++;
  { u64 u = (u64)z & ((1u << UB) - 1); for (int i = 0; i < 4; i++) T->W[d][u][i] += PWV[i][S]; }
  if (d == MAXD){ for (int q = 0; q < 2; q++){ for (int h = 0; h <= HQ; h++) o->Z[q][h] = (h == 0); o->A[q][0] = (GQ == 0); for (int j = 1; j <= KQ; j++) o->A[q][j] = 0; } o->r = r; o->mc = -1; return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int p0 = __builtin_popcount(c), p1 = __builtin_popcount(c + 4);
  Ret L, R; dfs(T, d+1, S + p0, stepz(z + (u128)c*PW[d]), &L); dfs(T, d+1, S + p1, stepz(z + (u128)(c+4)*PW[d]), &R);
  int hmax = MAXD - d; if (hmax > HQ) hmax = HQ;
  for (int q = 0; q < 2; q++){ double w0 = PWR[q][p0], w1 = PWR[q][p1];
    o->Z[q][0] = 1; for (int h = 1; h <= HQ; h++) o->Z[q][h] = (h <= MAXD - d) ? w0*L.Z[q][h-1] + w1*R.Z[q][h-1] : 0;
    o->A[q][0] = (GQ <= MAXD - d) ? o->Z[q][GQ]*o->Z[q][GQ] : 0;
    for (int j = 1; j <= KQ; j++) o->A[q][j] = w0*w0*L.A[q][j-1] + w1*w1*R.A[q][j-1];
    if (d + HQ <= MAXD && d <= 16){ double Q = o->A[q][KQ] / (o->Z[q][HQ]*o->Z[q][HQ]); T->qsum[d][q] += Q; T->qn[d][q]++;
      if (Q > T->qmax[d][q]){ T->qmax[d][q] = Q; T->qz[d][q] = (u64)z; T->qr[d][q] = r; T->qc[d][q] = L.r > R.r ? L.r : R.r; T->qg[d][q] = L.mc > R.mc ? L.mc : R.mc; } } }
  o->r = r; o->mc = L.r > R.r ? L.r : R.r; }
#define F 8
static int fS[1<<F]; static u128 fz[1<<F]; static int nf; static Ret FR[1<<F]; static int fidx;
static void gen(int d, int S, u128 z){ if (d == F){ fS[nf] = S; fz[nf] = z; nf++; return; }
  int c = (int)((3 - (int)(z & 3)) & 3); gen(d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d])); gen(d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d])); }
static void top(Acc *T, int d, int S, u128 z, Ret *o){   /* re-walk depths < F using the stored frontier results */
  if (d == F){ *o = FR[fidx++]; return; }
  int r = fr64((u64)z, RC); T->cnt[d][r][S]++;
  { u64 u = (u64)z & ((1u << UB) - 1); for (int i = 0; i < 4; i++) T->W[d][u][i] += PWV[i][S]; }
  int c = (int)((3 - (int)(z & 3)) & 3); int p0 = __builtin_popcount(c), p1 = __builtin_popcount(c + 4);
  Ret L, R; top(T, d+1, S + p0, stepz(z + (u128)c*PW[d]), &L); top(T, d+1, S + p1, stepz(z + (u128)(c+4)*PW[d]), &R);
  for (int q = 0; q < 2; q++){ double w0 = PWR[q][p0], w1 = PWR[q][p1];
    o->Z[q][0] = 1; for (int h = 1; h <= HQ; h++) o->Z[q][h] = w0*L.Z[q][h-1] + w1*R.Z[q][h-1];
    o->A[q][0] = o->Z[q][GQ]*o->Z[q][GQ]; for (int j = 1; j <= KQ; j++) o->A[q][j] = w0*w0*L.A[q][j-1] + w1*w1*R.A[q][j-1];
    double Q = o->A[q][KQ] / (o->Z[q][HQ]*o->Z[q][HQ]); T->qsum[d][q] += Q; T->qn[d][q]++;
    if (Q > T->qmax[d][q]){ T->qmax[d][q] = Q; T->qz[d][q] = (u64)z; T->qr[d][q] = r; T->qc[d][q] = L.r > R.r ? L.r : R.r; T->qg[d][q] = L.mc > R.mc ? L.mc : R.mc; } }
  o->r = r; o->mc = L.r > R.r ? L.r : R.r; }
int main(int argc, char **argv){
  setmach(argv[1]); PW[0] = 1; for (int i = 1; i < 40; i++) PW[i] = PW[i-1]*PP;
  for (int i = 0; i < 4; i++){ PWV[i][0] = 1; for (int s = 1; s < SM; s++) PWV[i][s] = PWV[i][s-1]*WV[i]; }
  for (int q = 0; q < 2; q++){ PWR[q][0] = 1; for (int s = 1; s < 4; s++) PWR[q][s] = PWR[q][s-1]*RH[q]; }
  double t0 = omp_get_wtime(); int nt = omp_get_max_threads();
  Acc **acc = calloc(nt, sizeof(Acc*)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(Acc));
  nf = 0; gen(0, 0, 0);
  #pragma omp parallel for schedule(dynamic,1)
  for (int i = 0; i < nf; i++) dfs(acc[omp_get_thread_num()], F, fS[i], fz[i], &FR[i]);
  Acc *T = acc[0];
  for (int t = 1; t < nt; t++){ Acc *B = acc[t];
    for (int d = 0; d <= MAXD; d++){ for (int r = 0; r <= RC; r++) for (int s = 0; s < SM; s++) T->cnt[d][r][s] += B->cnt[d][r][s];
      for (int u = 0; u < (1 << UB); u++) for (int i = 0; i < 4; i++) T->W[d][u][i] += B->W[d][u][i]; }
    for (int d = 0; d <= 16; d++) for (int q = 0; q < 2; q++){ T->qsum[d][q] += B->qsum[d][q]; T->qn[d][q] += B->qn[d][q];
      if (B->qmax[d][q] > T->qmax[d][q]){ T->qmax[d][q] = B->qmax[d][q]; T->qz[d][q] = B->qz[d][q]; T->qr[d][q] = B->qr[d][q]; T->qc[d][q] = B->qc[d][q]; T->qg[d][q] = B->qg[d][q]; } } }
  Ret root; fidx = 0; top(T, 0, 0, 0, &root);
  FILE *f = fopen(argv[2], "w"); fprintf(f, "MACHINE %s sec %.1f\n", argv[1], omp_get_wtime() - t0);
  for (int d = 0; d <= MAXD; d++) for (int r = 0; r <= RC; r++){ int any = 0; for (int s = 0; s < SM; s++) any |= T->cnt[d][r][s] != 0; if (!any) continue;
    fprintf(f, "N %d %d", d, r); for (int s = 0; s < SM; s++) fprintf(f, " %llu", T->cnt[d][r][s]); fprintf(f, "\n"); }
  for (int d = 0; d <= 16; d++) for (int q = 0; q < 2; q++) fprintf(f, "Q %d %d %.12g %.12g %llu %d %d %d\n", d, q, T->qmax[d][q], T->qsum[d][q]/T->qn[d][q], T->qz[d][q], T->qr[d][q], T->qc[d][q], T->qg[d][q]);
  fclose(f);
  char wn[512]; snprintf(wn, sizeof wn, "%s.W.bin", argv[2]); FILE *g = fopen(wn, "wb");
  for (int d = 0; d <= MAXD; d++) fwrite(T->W[d], sizeof(double), (1 << UB) * 4, g); fclose(g);
  printf("%s done %.1f s\n", argv[1], omp_get_wtime() - t0); return 0; }
