/* Build 415: full tree to depth 28, exact joint counts CNT[d][S][z mod 4096] (node itself), and the subtree-split
   statistics for the top-down collision recursion.
   Machines, coin rule and phases exactly as key3lca414/lca414.c and key3wave413/tree413.c:
     depth-d node with image z, phase h = P^d, coin c = (3 - z) mod 4, children t = c, c + 4,
     tilt exponent S += popcount(t), next image step(z + t h).  Root z = 0 at depth 0.
   All arithmetic is mod 2^128 (u128 wrap), which is exact for every low bit we read (each step loses 3 top bits,
   28 steps lose 84 < 116 of the 128).
   usage: tree415 MACH out_counts.bin out_alpha.txt   (MACH = B32 | B32P | B52)
   counts: uint32 array [29][85][4096] little-endian.
   alpha (horizon 28): for each depth d = 0..27 and each tilt rho in {1/2, 4/7, 9/16, 11/19}:
     max over depth-d nodes of max(a, 1 - a), a = Z_L / (Z_L + Z_R) (subtree masses seen from v, including the edge tilt),
     the Z-weighted mean of q(a) = a^2 + (1 - a)^2, the max over depth-d nodes of the subtree collision probability
     Pc(v) = sum w^2 / (sum w)^2, and (z mod 2^64, S) of the argmax node for exact recomputation.  Doubles. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64; typedef unsigned int u32;
#define MAXD 28
#define NS 85
#define RB 12
#define NR 4
static const double RHO[NR] = {0.5, 4.0 / 7.0, 9.0 / 16.0, 11.0 / 19.0};
static int mach; static u128 PW[70];
static inline u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3; }
typedef struct { double amax[MAXD][NR], qsum[MAXD][NR], wsum[MAXD][NR], pmax[MAXD][NR]; u64 az[MAXD][NR]; int aS[MAXD][NR]; } AStat;
typedef struct { u32 *cnt; AStat st; } Acc;
static double PWR[NR][NS];
/* returns subtree sums Z[r] = sum_leaves rho^(S_leaf - S_v) and Z2[r] with rho^2 */
static void dfs(Acc *A, int d, int S, u128 z, double *Z, double *Z2){
  A->cnt[((size_t)d * NS + S) * (1 << RB) + (size_t)(z & ((1 << RB) - 1))]++;
  if (d == MAXD){ for (int r = 0; r < NR; r++){ Z[r] = 1; Z2[r] = 1; } return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int p0 = __builtin_popcount(c), p1 = __builtin_popcount(c + 4);
  double ZL[NR], ZR[NR], ZL2[NR], ZR2[NR];
  dfs(A, d + 1, S + p0, step(z + (u128)c * PW[d]), ZL, ZL2);
  dfs(A, d + 1, S + p1, step(z + (u128)(c + 4) * PW[d]), ZR, ZR2);
  for (int r = 0; r < NR; r++){
    double l = PWR[r][p0] * ZL[r], rr = PWR[r][p1] * ZR[r];
    double l2 = PWR[r][2 * p0] * ZL2[r], r2 = PWR[r][2 * p1] * ZR2[r];
    Z[r] = l + rr; Z2[r] = l2 + r2;
    double a = l / Z[r], m = a > 0.5 ? a : 1 - a, q = a * a + (1 - a) * (1 - a), pc = Z2[r] / (Z[r] * Z[r]);
    double wv = PWR[r][S];
    A->st.qsum[d][r] += wv * Z[r] * q; A->st.wsum[d][r] += wv * Z[r];
    if (m > A->st.amax[d][r]){ A->st.amax[d][r] = m; A->st.az[d][r] = (u64)z; A->st.aS[d][r] = S; }
    if (pc > A->st.pmax[d][r]) A->st.pmax[d][r] = pc; } }
#define F 8
typedef struct { int S; u128 z; } Node; static Node fr[1 << F]; static int nfr;
static double FZ[1 << F][NR], FZ2[1 << F][NR];
static void gen(Acc *A, int d, int S, u128 z){
  if (d == F){ fr[nfr].S = S; fr[nfr].z = z; nfr++; return; }
  A->cnt[((size_t)d * NS + S) * (1 << RB) + (size_t)(z & ((1 << RB) - 1))]++;
  int c = (int)((3 - (int)(z & 3)) & 3);
  gen(A, d + 1, S + __builtin_popcount(c), step(z + (u128)c * PW[d]));
  gen(A, d + 1, S + __builtin_popcount(c + 4), step(z + (u128)(c + 4) * PW[d])); }
static int fidx;
static void top(Acc *A, int d, int S, u128 z, double *Z, double *Z2){
  if (d == F){ for (int r = 0; r < NR; r++){ Z[r] = FZ[fidx][r]; Z2[r] = FZ2[fidx][r]; } fidx++; return; }
  int c = (int)((3 - (int)(z & 3)) & 3); int p0 = __builtin_popcount(c), p1 = __builtin_popcount(c + 4);
  double ZL[NR], ZR[NR], ZL2[NR], ZR2[NR];
  top(A, d + 1, S + p0, step(z + (u128)c * PW[d]), ZL, ZL2);
  top(A, d + 1, S + p1, step(z + (u128)(c + 4) * PW[d]), ZR, ZR2);
  for (int r = 0; r < NR; r++){
    double l = PWR[r][p0] * ZL[r], rr = PWR[r][p1] * ZR[r];
    double l2 = PWR[r][2 * p0] * ZL2[r], r2 = PWR[r][2 * p1] * ZR2[r];
    Z[r] = l + rr; Z2[r] = l2 + r2;
    double a = l / Z[r], m = a > 0.5 ? a : 1 - a, q = a * a + (1 - a) * (1 - a), pc = Z2[r] / (Z[r] * Z[r]);
    double wv = PWR[r][S];
    A->st.qsum[d][r] += wv * Z[r] * q; A->st.wsum[d][r] += wv * Z[r];
    if (m > A->st.amax[d][r]){ A->st.amax[d][r] = m; A->st.az[d][r] = (u64)z; A->st.aS[d][r] = S; }
    if (pc > A->st.pmax[d][r]) A->st.pmax[d][r] = pc; } }
int main(int argc, char **argv){
  u64 P;
  if (!strcmp(argv[1], "B32")) { mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")) { mach = 1; P = 9; } else { mach = 2; P = 25; }
  PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i - 1] * (u128)P;
  for (int r = 0; r < NR; r++){ PWR[r][0] = 1; for (int s = 1; s < NS; s++) PWR[r][s] = PWR[r][s - 1] * RHO[r]; }
  size_t NC = (size_t)(MAXD + 1) * NS * (1 << RB);
  Acc *A = calloc(1, sizeof(Acc)); A->cnt = calloc(NC, sizeof(u32));
  nfr = 0; gen(A, 0, 0, 0);
  int nt = omp_get_max_threads(); Acc **acc = calloc(nt, sizeof(Acc *));
  for (int i = 0; i < nt; i++){ acc[i] = calloc(1, sizeof(Acc)); acc[i]->cnt = calloc(NC, sizeof(u32)); }
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nfr; i++) dfs(acc[omp_get_thread_num()], F, fr[i].S, fr[i].z, FZ[i], FZ2[i]);
  for (int t = 0; t < nt; t++){ Acc *B = acc[t];
    for (size_t i = 0; i < NC; i++) A->cnt[i] += B->cnt[i];
    for (int d = F; d < MAXD; d++) for (int r = 0; r < NR; r++){
      A->st.qsum[d][r] += B->st.qsum[d][r]; A->st.wsum[d][r] += B->st.wsum[d][r];
      if (B->st.amax[d][r] > A->st.amax[d][r]){ A->st.amax[d][r] = B->st.amax[d][r]; A->st.az[d][r] = B->st.az[d][r]; A->st.aS[d][r] = B->st.aS[d][r]; }
      if (B->st.pmax[d][r] > A->st.pmax[d][r]) A->st.pmax[d][r] = B->st.pmax[d][r]; } }
  double Z[NR], Z2[NR]; fidx = 0; top(A, 0, 0, 0, Z, Z2);
  FILE *f = fopen(argv[2], "wb"); fwrite(A->cnt, sizeof(u32), NC, f); fclose(f);
  f = fopen(argv[3], "w");
  for (int r = 0; r < NR; r++) fprintf(f, "ROOT %d %.17g Z %.17g Z2 %.17g\n", r, RHO[r], Z[r], Z2[r]);
  for (int d = 0; d < MAXD; d++) for (int r = 0; r < NR; r++)
    fprintf(f, "D %d %d amax %.17g qmean %.17g pmax %.17g az %llu aS %d\n", d, r, A->st.amax[d][r], A->st.qsum[d][r] / A->st.wsum[d][r], A->st.pmax[d][r], A->st.az[d][r], A->st.aS[d][r]);
  fclose(f); return 0; }
