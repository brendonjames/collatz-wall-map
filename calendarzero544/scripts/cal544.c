/* Build 544: paired (u, h) shift for the coin-level calendar.  Kernel = calendarproof517/cal517.c's sibling tree, verbatim.
   Phi_beta(u, h) = ((u - c0 * 2^beta) mod 2^(3j), (h + 2^beta) mod 2^(5+3j)),   c0 = (3 - u) mod 4.
   Claims checked per pair (exact integers):
     (a) beta = 3j - 1:  leaf histogram mod 4 of sibling 0 unchanged, of sibling 1 rotated by +2;  hence
                          D^(2)(u,h) + D^(2)(Phi(u,h)) = 2 D^(1)(u,h)
     (b) beta = 3j - 2:  leaf histogram mod 2 of sibling 0 unchanged, of sibling 1 swapped;      hence
                          D^(1)(u,h) + D^(1)(Phi(u,h)) = 0
     plus: path weights (popcount sums) identical, totals identical.
   modes:  rand MACH J NS SEED      random (u, h = P^d) pairs
           exh  MACH J              every u mod 2^(3j) and every h = 1 mod 8 mod 2^(3+3j)
           ctrl MACH J BETA SIGN NS a "wrong" map (BETA, SIGN of the u-shift; SIGN 0 = h alone), counts identity failures   */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64; typedef long long i64;
static int mach; static u64 P;
static inline u64 stepm(u64 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
static inline u64 stepK(u64 y){ if (mach == 1 && (y & 7) != 3 && 9*y < 7) return (u64)(-1LL); return stepm(y); }
static void sides(int j, u64 u, u64 h, u64 *zz0, int *S0, u64 *zz1, int *S1){
  int K = 5 + 3*j; u64 mk = (1ULL << K) - 1; int c = (int)((3 - (u & 3)) & 3);
  for (int q = 0; q < 2; q++){
    u64 *zz = q ? zz1 : zz0; int *SS = q ? S1 : S0;
    int t = c + 4*q; int n = 1; zz[0] = stepK((u + (u64)t*(h & mk)) & mk) & mk; SS[0] = __builtin_popcount(t);
    u64 hh = (h * P) & mk;
    for (int i = 1; i < j; i++){
      for (int a = n - 1; a >= 0; a--){
        u64 z = zz[a]; int s = SS[a]; int cc = (int)((3 - (z & 3)) & 3);
        zz[2*a] = stepK((z + (u64)cc*hh) & mk) & mk; SS[2*a] = s + __builtin_popcount(cc);
        zz[2*a+1] = stepK((z + (u64)(cc+4)*hh) & mk) & mk; SS[2*a+1] = s + __builtin_popcount(cc+4); }
      n *= 2; hh = (hh * P) & mk; } } }
/* weighted leaf histograms mod 2^b */
static void hist(int j, u64 u, u64 h, int b, i64 *s0, i64 *s1){
  u64 z0[128], z1[128]; int S0[128], S1[128]; sides(j, u, h, z0, S0, z1, S1);
  for (int r = 0; r < 4; r++) s0[r] = s1[r] = 0; int n = 1 << (j - 1); u64 m = (1ULL << b) - 1;
  for (int a = 0; a < n; a++){ s0[z0[a] & m] += 1LL << (3*j - S0[a]); s1[z1[a] & m] += 1LL << (3*j - S1[a]); } }
static i64 Dfrom(int b, i64 *s0, i64 *s1){ i64 t0 = 0, t1 = 0, coll = 0; for (int r = 0; r < (1 << b); r++){ t0 += s0[r]; t1 += s1[r]; coll += s0[r]*s1[r]; } return (1LL << b)*coll - t0*t1; }
static i64 D(int j, u64 u, u64 h, int b){ i64 s0[4], s1[4]; hist(j, u, h, b, s0, s1); return Dfrom(b, s0, s1); }
/* red = 1: u2 reduced mod 2^(3j) (the cell set the calendar sums over); red = 0: u2 kept exact mod 2^(5+3j) (no wrap), so the
   per-sibling leaf shifts can be compared with no common rotation.  Reducing mod 2^(3j) adds a multiple of 2^(3j) to BOTH
   siblings' starting points, which lands at leaf bit 0 as a common shift and cannot change D (period-theorem bookkeeping). */
static int RED = 1;
static void phi(int j, int beta, int sign, u64 u, u64 h, u64 *u2, u64 *h2){
  u64 c0 = (3 - (u & 3)) & 3; u64 N = 1ULL << (3*j), mk = (1ULL << (5 + 3*j)) - 1; u64 rm = RED ? (N - 1) : mk;
  if (sign > 0) *u2 = (u - c0*(1ULL << beta)) & rm; else if (sign < 0) *u2 = (u + c0*(1ULL << beta)) & rm; else *u2 = u;
  *h2 = (h + (1ULL << beta)) & mk; }
/* returns bitmask of failures: 1 = hist-a, 2 = ident-a, 4 = hist-b, 8 = ident-b */
static int check(int j, u64 u, u64 h){
  int f = 0; u64 u2, h2; i64 a0[4], a1[4], b0[4], b1[4];
  RED = 0; phi(j, 3*j - 1, 1, u, h, &u2, &h2);
  hist(j, u, h, 2, a0, a1); hist(j, u2, h2, 2, b0, b1);
  for (int r = 0; r < 4; r++) if (b0[r] != a0[r] || b1[r] != a1[(r + 2) & 3]) f |= 1;
  RED = 1; phi(j, 3*j - 1, 1, u, h, &u2, &h2);
  if (D(j, u, h, 2) + D(j, u2, h2, 2) != 2*D(j, u, h, 1)) f |= 2;
  RED = 0; phi(j, 3*j - 2, 1, u, h, &u2, &h2);
  hist(j, u, h, 1, a0, a1); hist(j, u2, h2, 1, b0, b1);
  for (int r = 0; r < 2; r++) if (b0[r] != a0[r] || b1[r] != a1[r ^ 1]) f |= 4;
  RED = 1; phi(j, 3*j - 2, 1, u, h, &u2, &h2);
  if (D(j, u, h, 1) + D(j, u2, h2, 1) != 0) f |= 8;
  return f; }
static u64 rnd(u64 *s){ *s ^= *s << 13; *s ^= *s >> 7; *s ^= *s << 17; return *s; }
int main(int argc, char **argv){
  if (!strcmp(argv[2], "B32")){ mach = 0; P = 9; } else if (!strcmp(argv[2], "B32P")){ mach = 1; P = 9; } else { mach = 2; P = 25; }
  int j = atoi(argv[3]); u64 N = 1ULL << (3*j), mk = (1ULL << (5 + 3*j)) - 1;
  if (!strcmp(argv[1], "rand")){
    long NS = atol(argv[4]); u64 seed = 544000 + atol(argv[5]) + 1000*j + mach; long bad[16] = {0}; long tot = 0;
    #pragma omp parallel
    { u64 s = seed * 2654435761ULL + omp_get_thread_num() + 1; long lb[16] = {0};
      #pragma omp for
      for (long it = 0; it < NS; it++){
        u64 u = rnd(&s) & (N - 1); u64 d = rnd(&s) % (1ULL << 40); u64 h = 1, bb = P, e = d;
        while (e){ if (e & 1) h = (h*bb) & mk; bb = (bb*bb) & mk; e >>= 1; }
        int f = check(j, u, h); for (int k = 0; k < 4; k++) if (f >> k & 1) lb[k]++; }
      #pragma omp critical
      for (int k = 0; k < 4; k++) bad[k] += lb[k]; }
    tot = NS;
    printf("RAND %s j %d samples %ld  hist_a_fail %ld ident_a_fail %ld hist_b_fail %ld ident_b_fail %ld\n", argv[2], j, tot, bad[0], bad[1], bad[2], bad[3]); return 0; }
  if (!strcmp(argv[1], "exh")){
    u64 NH = 1ULL << (3*j); long bad[4] = {0}; i64 sum2 = 0, sum1 = 0;   /* h = 1 + 8k mod 2^(3+3j) */
    #pragma omp parallel
    { long lb[4] = {0}; i64 l2 = 0, l1 = 0;
      #pragma omp for schedule(dynamic, 64)
      for (u64 k = 0; k < NH; k++){ u64 h = 1 + 8*k;
        for (u64 u = 0; u < N; u++){ int f = check(j, u, h); for (int q = 0; q < 4; q++) if (f >> q & 1) lb[q]++; l2 += D(j, u, h, 2); l1 += D(j, u, h, 1); } }
      #pragma omp critical
      { for (int q = 0; q < 4; q++) bad[q] += lb[q]; sum2 += l2; sum1 += l1; } }
    printf("EXH %s j %d pairs %llu  hist_a_fail %ld ident_a_fail %ld hist_b_fail %ld ident_b_fail %ld  calsum_b2 %lld calsum_b1 %lld\n", argv[2], j, (unsigned long long)(N*NH), bad[0], bad[1], bad[2], bad[3], sum2, sum1); return 0; }
  if (!strcmp(argv[1], "ctrl")){
    int beta = atoi(argv[4]), sign = atoi(argv[5]); long NS = atol(argv[6]); u64 s = 99 + beta; long fa = 0, fb = 0, h1mod8 = 0;
    for (long it = 0; it < NS; it++){
      u64 u = rnd(&s) & (N - 1); u64 d = rnd(&s) % (1ULL << 30); u64 h = 1, bb = P, e = d;
      while (e){ if (e & 1) h = (h*bb) & mk; bb = (bb*bb) & mk; e >>= 1; }
      u64 u2, h2; phi(j, beta, sign, u, h, &u2, &h2); if ((h2 & 7) != 1) h1mod8++;
      if (D(j, u, h, 2) + D(j, u2, h2, 2) != 2*D(j, u, h, 1)) fa++;
      if (D(j, u, h, 1) + D(j, u2, h2, 1) != 0) fb++; }
    printf("CTRL %s j %d beta %d sign %d samples %ld  h_not_1mod8 %ld  identity(a)_fail %ld  identity(b)_fail %ld\n", argv[2], j, beta, sign, NS, h1mod8, fa, fb); return 0; }
  return 1; }
