/* Build 445: depth-28 trees (same machines/coin rule as key3golden415/tree415.c) at rho in {1/2, 4/7}.
   Per node v (depth d, tilt exponent S) the DFS returns Z(v) = sum over horizon-28 leaves rho^(S_leaf - S_v),
   and A_k(v) = sum over descendants u at depth d+k of (rho^(S_u - S_v) Z(u))^2, k = 0..8 (A_0 = Z^2).
   Block factor Q_k(v) = A_k(v)/Z(v)^2 (= sum of squared mass shares of v's k-generation descendants).
   Records per (d, k, r): max_v Q_k(v); the Z-weighted mean of Q_k; max over "heavy" nodes W_v >= 1e-4, 1e-6
   (W_v = rho^S_v Z(v)/Z(root), normalised after the run from the root Z); mass carried by lopsided splits.
   Also the P0 squared-tilt coin statistics: weight rho^(2 S_v) of depth-d nodes by (run of preceding c = 0 coins, capped 7, this coin c),
   and same under rho and rho^4 weight.  Exact arithmetic on images (u128 wrap; low bits exact as in 415).  Floats (double) for masses. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define MAXD 28
#define NS 90
#define NR 2
#define KM 8
#define RC 8
static const double RHO[NR] = {0.5, 4.0/7.0};
static int mach; static u128 PW[70]; static double PWR[NR][4*NS];
static inline u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
typedef struct {
  double qmax[MAXD][KM+1][NR], qw[MAXD][KM+1][NR], wsum[MAXD][NR];
  double raw_ZS[MAXD][NR][NS];  /* for heavy test we need W_v = rho^S Z / Zroot; store max Q among nodes binned by log2(rho^S Z) */
  double qmaxbin[MAXD][KM+1][NR][64]; /* bin b = floor(-log2(rho^S Z)) clipped to 0..63 (pre-normalisation) */
  double lop[MAXD][NR];           /* rho^S Z mass of nodes with max(a,1-a) > 0.95 */
  double coin2[MAXD][RC][4][NR], coin1[MAXD][RC][4][NR], coin4[MAXD][RC][4][NR];
} St;
static void upd(St *T, int d, int S, double *Z, double A[NR][KM+1], double *a){
  for (int r = 0; r < NR; r++){
    double wv = PWR[r][S]*Z[r]; double m = a[r] > 0.5 ? a[r] : 1 - a[r];
    T->wsum[d][r] += wv; if (m > 0.95) T->lop[d][r] += wv;
    double lw = -log2(wv); int b = (int)floor(lw); if (b < 0) b = 0; if (b > 63) b = 63;
    for (int k = 1; k <= KM && d + k <= MAXD; k++){
      double q = A[r][k]/(Z[r]*Z[r]);
      if (q > T->qmax[d][k][r]) T->qmax[d][k][r] = q;
      if (q > T->qmaxbin[d][k][r][b]) T->qmaxbin[d][k][r][b] = q;
      T->qw[d][k][r] += wv*q; } } }
static void dfs(St *T, int d, int S, int run, u128 z, double *Z, double A[NR][KM+1]){
  if (d == MAXD){ for (int r = 0; r < NR; r++){ Z[r] = 1; A[r][0] = 1; for (int k = 1; k <= KM; k++) A[r][k] = 0; } return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int p0 = __builtin_popcount(c), p1 = __builtin_popcount(c + 4);
  int rr = run < RC-1 ? run : RC-1;
  for (int r = 0; r < NR; r++){ T->coin2[d][rr][c][r] += PWR[r][2*S]; T->coin1[d][rr][c][r] += PWR[r][S]; T->coin4[d][rr][c][r] += PWR[r][4*S]; }
  int nrun = (c == 0) ? run + 1 : 0;
  double ZL[NR], ZR[NR], AL[NR][KM+1], AR[NR][KM+1], a[NR];
  dfs(T, d+1, S+p0, nrun, step(z + (u128)c*PW[d]), ZL, AL);
  dfs(T, d+1, S+p1, nrun, step(z + (u128)(c+4)*PW[d]), ZR, AR);
  for (int r = 0; r < NR; r++){
    double l = PWR[r][p0]*ZL[r], g = PWR[r][p1]*ZR[r]; Z[r] = l + g; a[r] = l/Z[r];
    A[r][0] = Z[r]*Z[r];
    for (int k = 1; k <= KM; k++) A[r][k] = PWR[r][2*p0]*AL[r][k-1] + PWR[r][2*p1]*AR[r][k-1]; }
  upd(T, d, S, Z, A, a); }
#define F 8
typedef struct { int S, run; u128 z; } Node; static Node fr[1<<F]; static int nfr;
static double FZ[1<<F][NR], FA[1<<F][NR][KM+1];
static void gen(St *T, int d, int S, int run, u128 z){
  if (d == F){ fr[nfr].S = S; fr[nfr].z = z; fr[nfr].run = run; nfr++; return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int rr = run < RC-1 ? run : RC-1;
  for (int r = 0; r < NR; r++){ T->coin2[d][rr][c][r] += PWR[r][2*S]; T->coin1[d][rr][c][r] += PWR[r][S]; T->coin4[d][rr][c][r] += PWR[r][4*S]; }
  int nrun = (c == 0) ? run + 1 : 0;
  gen(T, d+1, S + __builtin_popcount(c), nrun, step(z + (u128)c*PW[d]));
  gen(T, d+1, S + __builtin_popcount(c+4), nrun, step(z + (u128)(c+4)*PW[d])); }
static int fidx;
static void top(St *T, int d, int S, u128 z, double *Z, double A[NR][KM+1]){
  if (d == F){ for (int r = 0; r < NR; r++){ Z[r] = FZ[fidx][r]; for (int k = 0; k <= KM; k++) A[r][k] = FA[fidx][r][k]; } fidx++; return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int p0 = __builtin_popcount(c), p1 = __builtin_popcount(c + 4);
  double ZL[NR], ZR[NR], AL[NR][KM+1], AR[NR][KM+1], a[NR];
  top(T, d+1, S+p0, step(z + (u128)c*PW[d]), ZL, AL);
  top(T, d+1, S+p1, step(z + (u128)(c+4)*PW[d]), ZR, AR);
  for (int r = 0; r < NR; r++){
    double l = PWR[r][p0]*ZL[r], g = PWR[r][p1]*ZR[r]; Z[r] = l + g; a[r] = l/Z[r];
    A[r][0] = Z[r]*Z[r];
    for (int k = 1; k <= KM; k++) A[r][k] = PWR[r][2*p0]*AL[r][k-1] + PWR[r][2*p1]*AR[r][k-1]; }
  upd(T, d, S, Z, A, a); }
static void merge(St *A, St *B){
  double *a = (double*)A, *b = (double*)B; size_t n = sizeof(St)/sizeof(double);
  /* qmax and qmaxbin fields need max; others add. Do field-wise. */
  for (int d = 0; d < MAXD; d++) for (int k = 0; k <= KM; k++) for (int r = 0; r < NR; r++){
    if (B->qmax[d][k][r] > A->qmax[d][k][r]) A->qmax[d][k][r] = B->qmax[d][k][r];
    for (int bb = 0; bb < 64; bb++) if (B->qmaxbin[d][k][r][bb] > A->qmaxbin[d][k][r][bb]) A->qmaxbin[d][k][r][bb] = B->qmaxbin[d][k][r][bb];
    A->qw[d][k][r] += B->qw[d][k][r]; }
  for (int d = 0; d < MAXD; d++) for (int r = 0; r < NR; r++){ A->wsum[d][r] += B->wsum[d][r]; A->lop[d][r] += B->lop[d][r];
    for (int x = 0; x < RC; x++) for (int c = 0; c < 4; c++){ A->coin2[d][x][c][r] += B->coin2[d][x][c][r]; A->coin1[d][x][c][r] += B->coin1[d][x][c][r]; A->coin4[d][x][c][r] += B->coin4[d][x][c][r]; } }
  (void)a; (void)b; (void)n; }
int main(int argc, char **argv){
  u64 P;
  if (!strcmp(argv[1], "B32")){ mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")){ mach = 1; P = 9; } else { mach = 2; P = 25; }
  PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i-1]*(u128)P;
  for (int r = 0; r < NR; r++){ PWR[r][0] = 1; for (int s = 1; s < 4*NS; s++) PWR[r][s] = PWR[r][s-1]*RHO[r]; }
  St *T = calloc(1, sizeof(St)); nfr = 0; gen(T, 0, 0, 0, 0);
  int nt = omp_get_max_threads(); St **acc = calloc(nt, sizeof(St*)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(St));
  #pragma omp parallel for schedule(dynamic,1)
  for (int i = 0; i < nfr; i++) dfs(acc[omp_get_thread_num()], F, fr[i].S, fr[i].run, fr[i].z, FZ[i], FA[i]);
  for (int t = 0; t < nt; t++) merge(T, acc[t]);
  double Z[NR], A[NR][KM+1]; fidx = 0; top(T, 0, 0, 0, Z, A);
  FILE *f = fopen(argv[2], "w");
  for (int r = 0; r < NR; r++){ fprintf(f, "ROOT %d %.17g Z %.17g A", r, RHO[r], Z[r]); for (int k = 0; k <= KM; k++) fprintf(f, " %.17g", A[r][k]); fprintf(f, "\n"); }
  for (int d = 0; d < MAXD; d++) for (int r = 0; r < NR; r++){
    fprintf(f, "W %d %d %.17g %.17g\n", d, r, T->wsum[d][r], T->lop[d][r]);
    for (int k = 1; k <= KM && d + k <= MAXD; k++){
      fprintf(f, "Q %d %d %d %.17g %.17g", d, k, r, T->qmax[d][k][r], T->qw[d][k][r]/T->wsum[d][r]);
      for (int b = 0; b < 64; b++) fprintf(f, " %.17g", T->qmaxbin[d][k][r][b]); fprintf(f, "\n"); }
    for (int x = 0; x < RC; x++){ fprintf(f, "C %d %d %d", d, x, r); for (int c = 0; c < 4; c++) fprintf(f, " %.17g %.17g %.17g", T->coin1[d][x][c][r], T->coin2[d][x][c][r], T->coin4[d][x][c][r]); fprintf(f, "\n"); } }
  fclose(f); return 0; }
