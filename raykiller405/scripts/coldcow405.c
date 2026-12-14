/* Build 405 cold co-weight lifter (no code shared with the hot side).
   For each sub-class (c, n0 = c + o72 + 2*3^12 t) and each lift n = n0 + o72*k (k < F = lcm(o72,o78)/o72):
     B_L(e) = (13 - wt K) + S3((Q^L_e - (2^n - K)) mod 3^L - 1),  Q^L_e = 3^13 (3^e - 1)/2 mod 3^L - 1,  e < 2L, residue 0 -> 0;
     joint(n) = min over x mod lcm(144,156) = 1872 of max(B_72(x mod 144), B_78(x mod 156)).
   usage: coldcow405 F infile   (lines: c n0);  prints per cell: c n0 min_joint argmin_k and the count of lifts with joint < 40 */
#include <stdio.h>
#include <stdlib.h>
#include "cold405.h"
static u128 parse128(const char *s){ u128 x = 0; for (; *s; s++) x = x * 10 + (unsigned)(*s - '0'); return x; }
typedef struct { int L, v; u192 M; mont MT; u192 Q[160]; } Lctx;
static void setupL(Lctx *C, int L){
  C->L = L; u192 M = {{1, 0, 0}};
  for (int i = 0; i < L; i++){ u192 t; add192(&t, &M, &M); add192(&M, &t, &M); }
  u192 one = {{1, 0, 0}}; sub192(&M, &M, &one); C->M = M;
  u192 Mo = M; int v = 0; while (!(Mo.w[0] & 1)){ Mo.w[0] = (Mo.w[0] >> 1) | (Mo.w[1] << 63); Mo.w[1] = (Mo.w[1] >> 1) | (Mo.w[2] << 63); Mo.w[2] >>= 1; v++; }
  C->v = v; mont_setup(&C->MT, &Mo);
  /* Q_e = 3^13 * (1 + 3 + ... + 3^(e-1)) mod M, built by adding 3^(13+i) mod M (3^L = 1 mod M) */
  u192 acc = {{0, 0, 0}}; u192 p3[200]; p3[0] = (u192){{1, 0, 0}};
  for (int i = 1; i < L; i++){ u192 t; add192(&t, &p3[i - 1], &p3[i - 1]); add192(&p3[i], &t, &p3[i - 1]); }
  for (int e = 0; e < 2 * L; e++){
    C->Q[e] = acc;
    u192 t; uint64_t cy = add192(&t, &acc, &p3[(13 + e) % L]); if (cy || cmp192(&t, &M) >= 0){ u192 u; sub192(&u, &t, &M); t = u; } acc = t; } }
static void residue(Lctx *C, u192 *X, u128 n){ /* 2^n mod M = 2^v * (2^(n-v) mod Mo) */
  u192 y, x; pow2_mont(&C->MT, &y, n - C->v); from_mont(&C->MT, &x, &y);
  for (int i = 0; i < C->v; i++){ u192 t; add192(&t, &x, &x); x = t; } *X = x; }
static void bvec(Lctx *C, int *B, u128 n, uint64_t K, int wk){
  u192 X; residue(C, &X, n); u192 Ku = {{K, 0, 0}}, Y;
  if (cmp192(&X, &Ku) >= 0) sub192(&Y, &X, &Ku); else { u192 t; add192(&t, &X, &C->M); sub192(&Y, &t, &Ku); }
  for (int e = 0; e < 2 * C->L; e++){ u192 V; if (cmp192(&C->Q[e], &Y) >= 0) sub192(&V, &C->Q[e], &Y); else { u192 t; add192(&t, &C->Q[e], &C->M); sub192(&V, &t, &Y); }
    B[e] = 13 - wk + (iszero192(&V) ? 0 : s3_192(&V)); } }
int main(int argc, char **argv){
  s3_init(); long F = atol(argv[1]); const u128 o72 = 70607251260ULL;
  static Lctx A, Bc; setupL(&A, 72); setupL(&Bc, 78);
  FILE *f = fopen(argv[2], "r"); long c; char s[64]; int gmin = 1 << 30;
  while (fscanf(f, "%ld %63s", &c, s) == 2){
    u128 n0 = parse128(s); uint64_t K = 1, b = 2, P13 = 1594323; long e = c; while (e){ if (e & 1) K = K * b % P13; b = b * b % P13; e >>= 1; }
    int wk = s3_64(K); int B72[144], mn72 = 1 << 30; bvec(&A, B72, n0, K, wk); for (int i = 0; i < 144; i++) if (B72[i] < mn72) mn72 = B72[i];
    int best = 1 << 30; long argk = -1, below = 0;
    #pragma omp parallel for schedule(static) reduction(+:below)
    for (long k = 0; k < F; k++){ int B78[156]; bvec(&Bc, B78, n0 + o72 * (u128)k, K, wk); int jm = 1 << 30;
      for (int x = 0; x < 1872; x++){ int a = B72[x % 144], bb = B78[x % 156]; int m = a > bb ? a : bb; if (m < jm) jm = m; }
      if (jm < 40) below++;
      #pragma omp critical
      { if (jm < best){ best = jm; argk = k; } } }
    printf("cell c %ld L72 %d joint72+78 %d argk %ld below40 %ld\n", c, mn72, best, argk, below); fflush(stdout);
    if (best < gmin) gmin = best; }
  printf("FLOOR over cells: %d\n", gmin); return 0; }
