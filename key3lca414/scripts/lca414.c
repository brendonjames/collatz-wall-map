/* Build 414 E1: exact last-common-ancestor split-age collision engine.
   Machines, coin rule and tilt exactly as key3wave413/tree413.c:
     depth-d node with image z, phase h = P^d, coin c = (3 - z) mod 4 (h = 1 mod 4), children t = c, c + 4,
     tilt 2^-popcount(t), next image step(z + t h).  Root z = 0 at depth 0.
   For a target depth M, a depth-first walk returns, for every subtree, the 32-bucket vector of its leaves
   (bucket = z mod 32, weight 2^(3M - S), an exact integer).  At an internal node of depth d = M - j it adds
     TOT[j]  += (sum v_L)(sum v_R)          (unordered pair mass at split age j, scale 2^(6M))
     COLL[j] += sum_r v_L[r] v_R[r]         (colliding unordered pair mass mod 32)
   and passes v_L + v_R upward.  DIAG = sum_leaves w^2.  All in exact 256-bit integers.
   With M = 28 it also records, at every node of every depth d <= 28 (full tree), exactly:
     R2[d][z mod 4096]  sum 2^(84 - S)        (rho = 1/2 tilted residue mass)
     R4[d][z mod 4096]  sum 2^(2(84 - S))     (rho = 1/4 tilted residue mass, 256-bit)
     CNT[d][S]          node counts by tilt exponent
   usage: lca414 MACH M out.txt   (MACH = B32 | B32P | B52) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64; typedef unsigned int u32;
typedef struct { u128 lo, hi; } u256;
static inline void add128(u256 *a, u128 x){ u128 o = a->lo; a->lo += x; if (a->lo < o) a->hi++; }
static inline void add256(u256 *a, u256 b){ add128(a, b.lo); a->hi += b.hi; }
static inline void addmul(u256 *a, u128 x, u128 y){
  u64 x0 = (u64)x, x1 = (u64)(x >> 64), y0 = (u64)y, y1 = (u64)(y >> 64);
  u128 p00 = (u128)x0 * y0, p01 = (u128)x0 * y1, p10 = (u128)x1 * y0, p11 = (u128)x1 * y1;
  add128(a, p00); add128(a, p01 << 64); a->hi += p01 >> 64; add128(a, p10 << 64); a->hi += p10 >> 64; a->hi += p11; }
static inline void addpow2(u256 *a, int e){ if (e >= 128) a->hi += ((u128)1) << (e - 128); else add128(a, ((u128)1) << e); }
#define MAXD 28
#define RBITS 12
static int mach, M, RECORD; static u128 PW[70];
static inline u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3; }
typedef struct { u128 v[32]; u32 mask; u128 sum; } Vec;
typedef struct { u256 TOT[MAXD + 1], COLL[MAXD + 1], DIAG; u128 R2[MAXD + 1][1 << RBITS]; u256 R4[MAXD + 1][1 << RBITS]; u64 CNT[MAXD + 1][90]; } Acc;
static void record(Acc *A, int d, int S, u128 z){
  if (!RECORD) return;
  int r = (int)(z & ((1 << RBITS) - 1));
  A->R2[d][r] += ((u128)1) << (84 - S); addpow2(&A->R4[d][r], 2 * (84 - S)); A->CNT[d][S]++; }
static void combine(Acc *A, int j, Vec *L, Vec *R, Vec *out){
  addmul(&A->TOT[j], L->sum, R->sum);
  u32 cm = L->mask & R->mask;
  while (cm){ int r = __builtin_ctz(cm); cm &= cm - 1; addmul(&A->COLL[j], L->v[r], R->v[r]); }
  u32 um = L->mask | R->mask; out->mask = um; out->sum = L->sum + R->sum;
  while (um){ int r = __builtin_ctz(um); um &= um - 1;
    out->v[r] = (((L->mask >> r) & 1) ? L->v[r] : 0) + (((R->mask >> r) & 1) ? R->v[r] : 0); } }
static void dfs(Acc *A, int d, int S, u128 z, Vec *out){
  record(A, d, S, z);
  if (d == M){ int b = (int)(z & 31); u128 w = ((u128)1) << (3 * M - S);
    out->mask = 1u << b; out->v[b] = w; out->sum = w; addmul(&A->DIAG, w, w); return; }
  int c = (int)((3 - (int)(z & 3)) & 3); Vec L, R;
  dfs(A, d + 1, S + __builtin_popcount(c), step(z + (u128)c * PW[d]), &L);
  dfs(A, d + 1, S + __builtin_popcount(c + 4), step(z + (u128)(c + 4) * PW[d]), &R);
  combine(A, M - d, &L, &R, out); }
/* parallel split at depth F */
#define F 8
typedef struct { int S; u128 z; } Node; static Node fr[1 << F]; static int nfr; static Vec *frv; static int fidx;
static void gen(Acc *A, int d, int S, u128 z){
  if (d == F){ fr[nfr].S = S; fr[nfr].z = z; nfr++; return; }
  record(A, d, S, z);
  int c = (int)((3 - (int)(z & 3)) & 3);
  gen(A, d + 1, S + __builtin_popcount(c), step(z + (u128)c * PW[d]));
  gen(A, d + 1, S + __builtin_popcount(c + 4), step(z + (u128)(c + 4) * PW[d])); }
static void top(Acc *A, int d, Vec *out){
  if (d == F){ *out = frv[fidx++]; return; }
  Vec L, R; top(A, d + 1, &L); top(A, d + 1, &R); combine(A, M - d, &L, &R, out); }
static void hex256(FILE *f, u256 a){
  fprintf(f, "%016llx%016llx%016llx%016llx", (u64)(a.hi >> 64), (u64)a.hi, (u64)(a.lo >> 64), (u64)a.lo); }
int main(int argc, char **argv){
  u64 P;
  if (!strcmp(argv[1], "B32")) { mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")) { mach = 1; P = 9; } else { mach = 2; P = 25; }
  M = atoi(argv[2]); RECORD = (M == MAXD);
  PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i - 1] * (u128)P;
  Acc *A = calloc(1, sizeof(Acc)); Vec root;
  if (M <= F + 2){ dfs(A, 0, 0, 0, &root); }
  else {
    nfr = 0; gen(A, 0, 0, 0); frv = calloc(nfr, sizeof(Vec));
    int nt = omp_get_max_threads(); Acc **acc = calloc(nt, sizeof(Acc *)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(Acc));
    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < nfr; i++) dfs(acc[omp_get_thread_num()], F, fr[i].S, fr[i].z, &frv[i]);
    for (int t = 0; t < nt; t++){ Acc *B = acc[t];
      for (int j = 0; j <= MAXD; j++){ add256(&A->TOT[j], B->TOT[j]); add256(&A->COLL[j], B->COLL[j]); }
      add256(&A->DIAG, B->DIAG);
      if (RECORD) for (int d = 0; d <= MAXD; d++){ for (int r = 0; r < (1 << RBITS); r++){ A->R2[d][r] += B->R2[d][r]; add256(&A->R4[d][r], B->R4[d][r]); }
        for (int s = 0; s < 90; s++) A->CNT[d][s] += B->CNT[d][s]; }
      free(B); }
    fidx = 0; top(A, 0, &root); }
  FILE *f = fopen(argv[3], "w");
  fprintf(f, "MACH %s M %d\nROOTSUM ", argv[1], M); hex256(f, (u256){root.sum, 0}); fprintf(f, "\nROOTVEC");
  for (int r = 0; r < 32; r++){ fprintf(f, " "); hex256(f, (u256){((root.mask >> r) & 1) ? root.v[r] : 0, 0}); }
  fprintf(f, "\nDIAG "); hex256(f, A->DIAG); fprintf(f, "\n");
  for (int j = 1; j <= M; j++){ fprintf(f, "J %d ", j); hex256(f, A->TOT[j]); fprintf(f, " "); hex256(f, A->COLL[j]); fprintf(f, "\n"); }
  if (RECORD){
    for (int d = 0; d <= MAXD; d++){
      fprintf(f, "CNT %d", d); for (int s = 0; s < 90; s++) fprintf(f, " %llu", A->CNT[d][s]); fprintf(f, "\n");
      fprintf(f, "R2 %d", d); for (int r = 0; r < (1 << RBITS); r++){ fprintf(f, " "); hex256(f, (u256){A->R2[d][r], 0}); } fprintf(f, "\n");
      fprintf(f, "R4 %d", d); for (int r = 0; r < (1 << RBITS); r++){ fprintf(f, " "); hex256(f, A->R4[d][r]); } fprintf(f, "\n"); } }
  fclose(f); return 0; }
