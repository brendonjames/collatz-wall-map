/* Build 601: two-copy cross-stratum audit for the strata s0 = 1 and s0 = 2 (MEASURED; long double weights).
   Copy A = stratum s0 = 1 (e_1 = 1, e_2 free: two variants), copy B = stratum s0 = 2 (e_1 = 0, e_2 = 1).
   From step 3 on both copies are fed switch bits on the same absolute clock.  Every pair (corner of A, corner of B) at
   depth d either reads identical bits at steps 3..d-1 ("agree") or first disagrees at a step s* in 3..d-1.
   X(1,2 | d) = sum over pairs pA pB (8 [qA = qB] - 1), pA, pB the stratum-normalized weights x^pop(w-2).
   The engine splits X(1,2 | d) by s* exactly (as a sum), so the profile says how early column disagreement prices the cross term.
   Carry: B32 : Q = (-B - e) mod 8, B' = (9B + e + 9^s Q)/8 ; B32P: Q = (3e - B) mod 8, B' = (9B - 3e + 9^s Q)/8 ; q = (-B_d) mod 8.
   usage: twocopy601 MACH D OUT  (D <= 34) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef long double LD;
#define DM 36
static int mach, D; static u128 P9[64]; static LD XP[8];
typedef struct { LD A[DM][8], B[DM][8]; LD cross[DM][DM]; LD agree[DM]; } Res;
static inline void stepf(u128 B, int s, int e, u128 *nB, int *Q){
  if (!mach){ *Q = (int)((16 - (int)(B & 7) - e) & 7); *nB = (9*B + (u128)e + P9[s]*(u128)(*Q)) >> 3; }
  else { *Q = (int)((8 + 3*e - (int)(B & 7)) & 7); *nB = (9*B - (u128)(3*e) + P9[s]*(u128)(*Q)) >> 3; } }
static inline int qof(u128 B){ return (int)((8 - (int)(B & 7)) & 7); }
/* joint node at step s (bits for steps < s chosen): copy A has variants a[0..1] with weights wa, copy B state b with weight wb.
   The node itself is a depth-s node (word length s-1). */
static void addnode(Res *R, int d, u128 a0, LD w0, u128 a1, LD w1, u128 b, LD wb){
  int q0 = qof(a0), q1 = qof(a1), qb = qof(b);
  R->A[d][q0] += w0; R->A[d][q1] += w1; R->B[d][qb] += wb;
  R->agree[d] += wb * (w0 * (8 * (q0 == qb) - 1) + w1 * (8 * (q1 == qb) - 1)); }
/* child result buffers: heap for task levels, a per-thread pool (one pair per level) below; only rows d >= lev are zeroed */
static __thread Res *POOL = 0;
static Res *getres(int lev, int e, int heap){
  Res *r;
  if (heap) r = malloc(sizeof(Res));
  else { if (!POOL) POOL = malloc(sizeof(Res) * 2 * DM); r = &POOL[2 * lev + e]; }
  for (int d = lev; d <= D; d++){ memset(r->A[d], 0, sizeof(r->A[d])); memset(r->B[d], 0, sizeof(r->B[d])); r->agree[d] = 0;
    for (int t = lev - 1; t < d; t++) r->cross[d][t] = 0; }
  return r; }
static void walk(Res *R, int s, u128 a0, LD w0, u128 a1, LD w1, u128 b, LD wb, int depthTask){
  addnode(R, s, a0, w0, a1, w1, b, wb);
  if (s > D - 1) return;
  Res *C[2];
  for (int e = 0; e < 2; e++){
    C[e] = getres(s + 1, e, depthTask > 0);
    u128 n0, n1, nb; int Q0, Q1, Qb;
    stepf(a0, s, e, &n0, &Q0); stepf(a1, s, e, &n1, &Q1); stepf(b, s, e, &nb, &Qb);
    if (depthTask > 0){
      #pragma omp task firstprivate(e, n0, n1, nb, Q0, Q1, Qb) shared(C)
      walk(C[e], s + 1, n0, w0 * XP[__builtin_popcount(Q0)], n1, w1 * XP[__builtin_popcount(Q1)], nb, wb * XP[__builtin_popcount(Qb)], depthTask - 1);
    } else walk(C[e], s + 1, n0, w0 * XP[__builtin_popcount(Q0)], n1, w1 * XP[__builtin_popcount(Q1)], nb, wb * XP[__builtin_popcount(Qb)], 0);
  }
  if (depthTask > 0) {
  #pragma omp taskwait
  }
  for (int d = s + 1; d <= D; d++){
    /* pairs that first disagree at step s: A takes e, B takes 1 - e */
    LD c = 0;
    for (int e = 0; e < 2; e++){
      LD sa = 0, sb = 0, dot = 0;
      for (int q = 0; q < 8; q++){ sa += C[e]->A[d][q]; sb += C[1-e]->B[d][q]; dot += C[e]->A[d][q] * C[1-e]->B[d][q]; }
      c += 8 * dot - sa * sb; }
    R->cross[d][s] += c;
    for (int e = 0; e < 2; e++){
      for (int q = 0; q < 8; q++){ R->A[d][q] += C[e]->A[d][q]; R->B[d][q] += C[e]->B[d][q]; }
      R->agree[d] += C[e]->agree[d];
      for (int t = s + 1; t < d; t++) R->cross[d][t] += C[e]->cross[d][t]; } }
  if (depthTask > 0){ free(C[0]); free(C[1]); } }
int main(int argc, char **argv){
  mach = atoi(argv[1]); D = atoi(argv[2]); if (D > DM - 1){ fprintf(stderr, "D too big\n"); return 1; }
  P9[0] = 1; for (int i = 1; i < 64; i++) P9[i] = P9[i-1] * 9;
  for (int i = 0; i < 8; i++){ XP[i] = 1; for (int j = 0; j < i; j++) XP[i] *= 16.0L / 49.0L; }
  double t0 = omp_get_wtime();
  /* steps 1, 2 */
  u128 z = 0, a, a0, a1, b, t; int Q, Qa0, Qa1;
  stepf(z, 1, 1, &a, &Q);        /* copy A: e_1 = 1 */
  stepf(a, 2, 0, &a0, &Qa0); stepf(a, 2, 1, &a1, &Qa1);
  stepf(z, 1, 0, &t, &Q); stepf(t, 2, 1, &b, &Q);   /* copy B: e_1 = 0, e_2 = 1 (Q = first-switch digit) */
  Res *R = calloc(1, sizeof(Res));
  #pragma omp parallel
  #pragma omp single
  walk(R, 3, a0, XP[__builtin_popcount(Qa0)], a1, XP[__builtin_popcount(Qa1)], b, 1.0L, 9);
  FILE *o = fopen(argv[3], "w");
  for (int d = 3; d <= D; d++){
    LD SA = 0, SB = 0; for (int q = 0; q < 8; q++){ SA += R->A[d][q]; SB += R->B[d][q]; }
    LD tot = R->agree[d]; for (int s = 3; s < d; s++) tot += R->cross[d][s];
    fprintf(o, "D %d X12 %.15Le agree %.15Le", d, tot / (SA * SB), R->agree[d] / (SA * SB));
    for (int s = 3; s < d; s++) fprintf(o, " %.6Le", R->cross[d][s] / (SA * SB));
    fprintf(o, "\n"); }
  fprintf(o, "END mach %d D %d sec %.1f\n", mach, D, omp_get_wtime() - t0); fclose(o);
  return 0; }
