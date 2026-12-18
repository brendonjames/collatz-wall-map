/* Build 518: Build 476's tree with the transfer state replaced by a FUEL GAUGE f = free run of the node image (capped FC = 10),
   plus node-wise height-derivative ratios Q_6(v;18)/Q_6(v;10).  Lines:  T r f fL fR h amin amax count   and   DQ d r maxratio maxdiff ratio_at_argmaxQ18.
   Original header: Build 476: horizon-free (sliding constant-height) block factors on the 415/445 trees.
   Machines, coin rule, tilt exactly as masssplit445/tree445.c: node image z, coin c = (3 - z) mod 4, children digits t = c, c + 4,
   child image step(z + t*P^d), tilt rho^popcount(t).  Leaves at depth 28.
   For every node v we keep Z_h(v) = tilted mass of v's subtree cut at height h (h = 0 .. 28 - depth), and for g in GS, j = 0..8
   A_j^g(v) = sum over descendants u, j levels down, of rho^(2(S_u - S_v)) Z_g(u)^2.
   Sliding block factor:  Q_k(v; H) = A_k^(H-k)(v) / Z_H(v)^2  (every node evaluated with the SAME remaining height H; needs d + H <= 28).
   Transfer data for E2: at every node u with remaining height h <= 18, state s(u) = (r, c) where r = run of cheap coins (c = 0) strictly
   before u (capped 7) and c = u's coin; the split a_h(u) = rho^p0 Z_(h-1)(L) / Z_h(u); record min/max of a over key (s, c_L, c_R, h).
   Output: lines  Q d k H r max  and  T r s cL cR h amin amax count.  doubles for masses. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define MAXD 28
#define NR 2
#define KM 8
#define NG 7
#define HT 18
static const int GS[NG] = {0, 2, 4, 6, 8, 10, 12};
#define NH 5
static const int KS[2] = {6, 8}; static const int HS[NH] = {8, 10, 12, 16, 18};
static const double RHO[NR] = {0.5, 4.0/7.0};
static int mach; static u128 PW[70]; static double PWR[NR][8];
static inline u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
#define FC 10
typedef struct { double Z[NR][MAXD+1]; double A[NR][NG][KM+1]; int c, chain, f; } Ret;
typedef struct {
  double qmax[MAXD+1][2][NH][NR]; int qch[MAXD+1][2][NH][NR]; double qbin[MAXD+1][2][NH][NR][64];
  double amin[NR][FC+1][FC+1][FC+1][HT+1], amax[NR][FC+1][FC+1][FC+1][HT+1]; u64 cnt[NR][FC+1][FC+1][FC+1][HT+1];
  double dqr[MAXD+1][NR], dqd[MAXD+1][NR], dqarg[MAXD+1][NR], q18max[MAXD+1][NR];
} St;
static double PWS[NR][200];
static int fuel(u128 z){ int k = 0; while (k < FC && (z & 3) == 3){ z = step(z); k++; } return k; }
static void combine(St *T, int d, int S, int run, int c, int p0, int p1, Ret *L, Ret *R, Ret *out, int f){
  int hmax = MAXD - d;
  for (int r = 0; r < NR; r++){
    double w0 = PWR[r][p0], w1 = PWR[r][p1];
    out->Z[r][0] = 1;
    for (int h = 1; h <= hmax; h++) out->Z[r][h] = w0*L->Z[r][h-1] + w1*R->Z[r][h-1];
    for (int gi = 0; gi < NG; gi++){
      int g = GS[gi];
      out->A[r][gi][0] = (g <= hmax) ? out->Z[r][g]*out->Z[r][g] : 0;
      for (int j = 1; j <= KM; j++) out->A[r][gi][j] = w0*w0*L->A[r][gi][j-1] + w1*w1*R->A[r][gi][j-1]; }
    for (int ki = 0; ki < 2; ki++) for (int hi = 0; hi < NH; hi++){
      int k = KS[ki], H = HS[hi]; if (d + H > MAXD || k > H) continue;
      int gi = -1; for (int q = 0; q < NG; q++) if (GS[q] == H - k) gi = q;
      double Q = out->A[r][gi][k] / (out->Z[r][H]*out->Z[r][H]);
      { double wv = PWS[r][S]*out->Z[r][MAXD-d]; int b = (int)floor(-log2(wv)); if (b < 0) b = 0; if (b > 63) b = 63; if (Q > T->qbin[d][ki][hi][r][b]) T->qbin[d][ki][hi][r][b] = Q; }
      if (Q > T->qmax[d][ki][hi][r]){ T->qmax[d][ki][hi][r] = Q; T->qch[d][ki][hi][r] = (c == 0) ? 1 + L->chain : 0; } }
    (void)run;
    if (d + 18 <= MAXD){ int g8 = -1, g12 = -1; for (int q = 0; q < NG; q++){ if (GS[q] == 12) g12 = q; if (GS[q] == 4) g8 = q; }
      double q18 = out->A[r][g12][6] / (out->Z[r][18]*out->Z[r][18]), q10 = out->A[r][g8][6] / (out->Z[r][10]*out->Z[r][10]);
      double rat = q18 / q10; if (rat > T->dqr[d][r]) T->dqr[d][r] = rat; if (q18 - q10 > T->dqd[d][r]) T->dqd[d][r] = q18 - q10;
      if (q18 > T->q18max[d][r]){ T->q18max[d][r] = q18; T->dqarg[d][r] = rat; } }
    for (int h = 1; h <= hmax && h <= HT; h++){
      double a = w0*L->Z[r][h-1] / out->Z[r][h];
      double *mn = &T->amin[r][f][L->f][R->f][h], *mx = &T->amax[r][f][L->f][R->f][h];
      u64 *ct = &T->cnt[r][f][L->f][R->f][h];
      if (*ct == 0 || a < *mn) *mn = a;
      if (*ct == 0 || a > *mx) *mx = a;
      (*ct)++; } }
  out->c = c; out->chain = (c == 0) ? 1 + L->chain : 0; out->f = f; }
static void leaf(Ret *o, u128 z){
  for (int r = 0; r < NR; r++){ o->Z[r][0] = 1; for (int gi = 0; gi < NG; gi++){ o->A[r][gi][0] = (GS[gi] == 0); for (int j = 1; j <= KM; j++) o->A[r][gi][j] = 0; } }
  o->c = (int)((3 - (int)(z & 3)) & 3); o->chain = 0; o->f = fuel(z); }
static void dfs(St *T, int d, int S, int run, u128 z, Ret *o){
  if (d == MAXD){ leaf(o, z); return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int p0 = __builtin_popcount(c), p1 = __builtin_popcount(c + 4);
  int nrun = (c == 0) ? run + 1 : 0; Ret L, R;
  dfs(T, d+1, S+p0, nrun, step(z + (u128)c*PW[d]), &L);
  dfs(T, d+1, S+p1, nrun, step(z + (u128)(c+4)*PW[d]), &R);
  combine(T, d, S, run, c, p0, p1, &L, &R, o, fuel(z)); }
#define F 8
typedef struct { int run, S; u128 z; } Node; static Node fr[1<<F]; static int nfr; static Ret FR[1<<F];
static void gen(int d, int S, int run, u128 z){
  if (d == F){ fr[nfr].z = z; fr[nfr].run = run; fr[nfr].S = S; nfr++; return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int nrun = (c == 0) ? run + 1 : 0;
  gen(d+1, S + __builtin_popcount(c), nrun, step(z + (u128)c*PW[d])); gen(d+1, S + __builtin_popcount(c+4), nrun, step(z + (u128)(c+4)*PW[d])); }
static int fidx;
static void top(St *T, int d, int S, int run, u128 z, Ret *o){
  if (d == F){ *o = FR[fidx++]; return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int p0 = __builtin_popcount(c), p1 = __builtin_popcount(c + 4);
  int nrun = (c == 0) ? run + 1 : 0; Ret L, R;
  top(T, d+1, S+p0, nrun, step(z + (u128)c*PW[d]), &L); top(T, d+1, S+p1, nrun, step(z + (u128)(c+4)*PW[d]), &R);
  combine(T, d, S, run, c, p0, p1, &L, &R, o, fuel(z)); }
static void merge(St *A, St *B){
  for (int d = 0; d <= MAXD; d++) for (int ki = 0; ki < 2; ki++) for (int hi = 0; hi < NH; hi++) for (int r = 0; r < NR; r++){
    if (B->qmax[d][ki][hi][r] > A->qmax[d][ki][hi][r]){ A->qmax[d][ki][hi][r] = B->qmax[d][ki][hi][r]; A->qch[d][ki][hi][r] = B->qch[d][ki][hi][r]; }
    for (int b = 0; b < 64; b++) if (B->qbin[d][ki][hi][r][b] > A->qbin[d][ki][hi][r][b]) A->qbin[d][ki][hi][r][b] = B->qbin[d][ki][hi][r][b]; }
  for (int d = 0; d <= MAXD; d++) for (int r = 0; r < NR; r++){ if (B->dqr[d][r] > A->dqr[d][r]) A->dqr[d][r] = B->dqr[d][r]; if (B->dqd[d][r] > A->dqd[d][r]) A->dqd[d][r] = B->dqd[d][r];
    if (B->q18max[d][r] > A->q18max[d][r]){ A->q18max[d][r] = B->q18max[d][r]; A->dqarg[d][r] = B->dqarg[d][r]; } }
  for (int r = 0; r < NR; r++) for (int a = 0; a <= FC; a++) for (int c = 0; c <= FC; c++) for (int x = 0; x <= FC; x++) for (int h = 0; h <= HT; h++){
    u64 cb = B->cnt[r][a][c][x][h]; if (!cb) continue; u64 *ca = &A->cnt[r][a][c][x][h];
    if (!*ca || B->amin[r][a][c][x][h] < A->amin[r][a][c][x][h]) A->amin[r][a][c][x][h] = B->amin[r][a][c][x][h];
    if (!*ca || B->amax[r][a][c][x][h] > A->amax[r][a][c][x][h]) A->amax[r][a][c][x][h] = B->amax[r][a][c][x][h];
    *ca += cb; } }
int main(int argc, char **argv){
  u64 P;
  if (!strcmp(argv[1], "B32")){ mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")){ mach = 1; P = 9; } else { mach = 2; P = 25; }
  PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i-1]*(u128)P;
  for (int r = 0; r < NR; r++){ PWR[r][0] = 1; for (int s = 1; s < 8; s++) PWR[r][s] = PWR[r][s-1]*RHO[r]; PWS[r][0] = 1; for (int s = 1; s < 200; s++) PWS[r][s] = PWS[r][s-1]*RHO[r]; }
  double t0 = omp_get_wtime();
  St *T = calloc(1, sizeof(St)); nfr = 0; gen(0, 0, 0, 0);
  int nt = omp_get_max_threads(); St **acc = calloc(nt, sizeof(St*)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(St));
  #pragma omp parallel for schedule(dynamic,1)
  for (int i = 0; i < nfr; i++) dfs(acc[omp_get_thread_num()], F, fr[i].S, fr[i].run, fr[i].z, &FR[i]);
  for (int t = 0; t < nt; t++) merge(T, acc[t]);
  Ret root; fidx = 0; top(T, 0, 0, 0, 0, &root);
  FILE *f = fopen(argv[2], "w");
  fprintf(f, "MACHINE %s sec %.1f\n", argv[1], omp_get_wtime() - t0);
  for (int r = 0; r < NR; r++){ fprintf(f, "ROOTZ %d", r); for (int h = 0; h <= MAXD; h++) fprintf(f, " %.17g", root.Z[r][h]); fprintf(f, "\n"); }
  for (int d = 0; d <= MAXD; d++) for (int ki = 0; ki < 2; ki++) for (int hi = 0; hi < NH; hi++) for (int r = 0; r < NR; r++)
    if (d + HS[hi] <= MAXD && KS[ki] <= HS[hi]) { fprintf(f, "Q %d %d %d %d %.17g %d", d, KS[ki], HS[hi], r, T->qmax[d][ki][hi][r], T->qch[d][ki][hi][r]); for (int b = 0; b < 64; b++) fprintf(f, " %.6g", T->qbin[d][ki][hi][r][b]); fprintf(f, "\n"); }
  for (int r = 0; r < NR; r++) for (int a = 0; a <= FC; a++) for (int c = 0; c <= FC; c++) for (int x = 0; x <= FC; x++) for (int h = 1; h <= HT; h++)
    if (T->cnt[r][a][c][x][h]) fprintf(f, "T %d %d %d %d %d %.17g %.17g %llu\n", r, a, c, x, h, T->amin[r][a][c][x][h], T->amax[r][a][c][x][h], (unsigned long long)T->cnt[r][a][c][x][h]);
  for (int d = 0; d + 18 <= MAXD; d++) for (int r = 0; r < NR; r++) fprintf(f, "DQ %d %d %.10g %.10g %.10g %.10g\n", d, r, T->dqr[d][r], T->dqd[d][r], T->dqarg[d][r], T->q18max[d][r]);
  fclose(f); printf("%s done %.1f s\n", argv[1], omp_get_wtime() - t0); return 0; }
