/* Build 556 Stage P2: split-age (lowest-common-ancestor) decomposition of the off-diagonal term Omega_5(d).
   For an ancestor at depth e with image z (cell u = z mod 2^14) and phase h = 9^e, its two children (digits c, c+4) each grow
   j - 1 more levels. side_q[r](x) = sum over the leaves of child q of x^(popcount sum below the ancestor) [leaf image = r mod 32].
   D_j(u; h)(x) = 32 sum_r side_0[r] side_1[r] - tot_0 tot_1, a polynomial in x.
   Exactness of u mod 2^14 for j <= 4: the unknown bits of z above bit 13 shift both siblings by the same amount; at level i < j that shift sits
   at bit >= 14 - 3i >= 5 (no coin or letter reads it) and at the leaf it is a common shift mod 32, which cannot change a collision count.
   Output, for each depth e and age j (e + j <= 36, j <= 4): the polynomial P_(e,j)(x) = sum_u sum_S HIST[e][u][S] x^(2S) D_j(u; 9^e)(x)
   (so P evaluated at x = rho is sum over depth-e ancestors of rho^(2 S_a) D_j(a)), plus the uniform cell average U_(e,j)(x) = 2^-14 sum_u D_j(u; 9^e)(x),
   and, for j = 1..3, the full-period calendar sum  sum over e = 0 .. 2^(3+3j) - 1 of sum_u (u mod 2^(5+3j)... ) of D_j  (must vanish for j >= 2).
   usage: lca556 MACHINE hist.bin out.txt   (B32 or B32P; the hist file is any tree554/tree556 histogram) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64; typedef __int128 i128;
#define D 36
#define UB 14
#define SM 112
#define DEG (2*SM + 32)
static int mach;
static inline u64 st(u64 y){ if ((y & 7) == 3) return (9*y + 5) >> 3; return mach == 0 ? (9*y + 9) >> 3 : (9*y - 7) >> 3; }
#define MB 20
static const u64 MASK = (1ULL << MB) - 1;   /* arithmetic mod 2^20 is plenty: 14 cell bits + 4 levels */
/* leaves of one child subtree: start image y (already the child image), remaining levels kk, phase hh, popcount so far s */
static void leaves(u64 y, u64 hh, int kk, int s, long long side[32][16]){
  if (kk == 0){ side[y & 31][s]++; return; }
  int c = (int)((3 - (y & 3)) & 3);
  for (int t = c; t < 8; t += 4) leaves(st((y + (u64)t*hh) & MASK) & MASK, (hh*9) & MASK, kk - 1, s + __builtin_popcount(t), side); }
/* D_j(u; h) as a polynomial (coefficients d[0..6j]) */
static void Dj(u64 u, u64 h, int j, long long *d){
  long long s0[32][16], s1[32][16]; memset(s0, 0, sizeof s0); memset(s1, 0, sizeof s1);
  int c = (int)((3 - (u & 3)) & 3);
  leaves(st((u + (u64)c*h) & MASK) & MASK, (h*9) & MASK, j - 1, __builtin_popcount(c), s0);
  leaves(st((u + (u64)(c+4)*h) & MASK) & MASK, (h*9) & MASK, j - 1, __builtin_popcount(c+4), s1);
  long long t0[16] = {0}, t1[16] = {0};
  for (int r = 0; r < 32; r++) for (int a = 0; a < 16; a++){ t0[a] += s0[r][a]; t1[a] += s1[r][a]; }
  for (int i = 0; i <= 30; i++) d[i] = 0;
  for (int a = 0; a < 16; a++) for (int b = 0; b < 16; b++){
    long long col = 0; for (int r = 0; r < 32; r++) col += s0[r][a] * s1[r][b];
    d[a + b] += 32*col - t0[a]*t1[b]; } }
static void pr128(FILE *f, i128 v){ char buf[64]; int n = 0, neg = v < 0; unsigned __int128 a = neg ? -(unsigned __int128)v : (unsigned __int128)v;
  do { buf[n++] = '0' + (int)(a % 10); a /= 10; } while (a); if (neg) fputc('-', f); while (n) fputc(buf[--n], f); }
int main(int argc, char **argv){
  mach = strcmp(argv[1], "B32") ? 1 : 0;
  size_t NH = (size_t)(D+1) * (1u << UB) * SM; u64 *H = malloc(NH * 8); FILE *fi = fopen(argv[2], "rb");
  if (!H || !fi || fread(H, 8, NH, fi) != NH){ fprintf(stderr, "read\n"); return 1; } fclose(fi);
  FILE *fo = fopen(argv[3], "w");
  u64 ph[D+1]; ph[0] = 1; for (int e = 1; e <= D; e++) ph[e] = (ph[e-1]*9) & MASK;
  for (int j = 1; j <= 4; j++){
    for (int e = 0; e + j <= D; e++){
      i128 P[DEG] = {0}; i128 U[32] = {0};
      #pragma omp parallel
      { i128 Pl[DEG]; i128 Ul[32]; memset(Pl, 0, sizeof Pl); memset(Ul, 0, sizeof Ul); long long d[32];
        #pragma omp for schedule(static)
        for (u64 u = 0; u < (1u << UB); u++){
          Dj(u, ph[e], j, d);
          for (int i = 0; i <= 6*j; i++) Ul[i] += d[i];
          const u64 *hr = H + ((size_t)e << UB | u) * SM;
          for (int S = 0; S < SM; S++) if (hr[S]) for (int i = 0; i <= 6*j; i++) if (d[i]) Pl[2*S + i] += (i128)hr[S] * d[i]; }
        #pragma omp critical
        { for (int i = 0; i < DEG; i++) P[i] += Pl[i]; for (int i = 0; i < 32; i++) U[i] += Ul[i]; } }
      fprintf(fo, "P %d %d", e, j); for (int i = 0; i < DEG; i++){ fputc(' ', fo); pr128(fo, P[i]); } fputc('\n', fo);
      fprintf(fo, "U %d %d", e, j); for (int i = 0; i <= 6*j; i++){ fputc(' ', fo); pr128(fo, U[i]); } fputc('\n', fo); fflush(fo); }
    if (j <= 3){   /* full-period calendar: phases 9^e for e = 0 .. 2^(3+3j)-1, cells u mod 2^(5+3j) */
      long long per = 1LL << (3 + 3*j); u64 nc = 1ULL << (5 + 3*j); i128 Cs[32] = {0};
      #pragma omp parallel
      { i128 Cl[32]; memset(Cl, 0, sizeof Cl); long long d[32];
        #pragma omp for schedule(dynamic, 64)
        for (long long e = 0; e < per; e++){
          u64 h = 1; for (long long i = 0; i < e; i++) h = (h*9) & MASK;
          for (u64 u = 0; u < nc; u++){ Dj(u, h, j, d); for (int i = 0; i <= 6*j; i++) Cl[i] += d[i]; } }
        #pragma omp critical
        { for (int i = 0; i < 32; i++) Cs[i] += Cl[i]; } }
      fprintf(fo, "CAL %d", j); for (int i = 0; i <= 6*j; i++){ fputc(' ', fo); pr128(fo, Cs[i]); } fputc('\n', fo); fflush(fo); } }
  fclose(fo); fprintf(stderr, "%s done\n", argv[1]); return 0; }
