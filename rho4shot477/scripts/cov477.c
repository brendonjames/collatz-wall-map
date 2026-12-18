/* Build 477: the rho^4 shot-noise bound and the age-5 resonance calendar.
   Kernel, machines and tree exactly as ballcov446/cov446.c (itself ancientspec416's kernel).
   mode bound MACH rn rd JMAX MMAX : Z_n(rho^2), Z_n(rho^4) for n <= MMAX; for every (j, d), d + j <= MMAX:
        Dbar_j(d) and maxdev = max_u |D_j(u) - Dbar_j(d)| over u mod 2^(3j)  (float64, same arithmetic as 446).
   mode cal MACH J : EXACT integer calendar at age J over the full phase orbit (OpenMP over phases).  Weights 2^-S are carried as
        integers 2^(3J - S); per phase prints sumD, sumT (units 2^(-6J), sums over all u mod 2^(3J)).                              */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64; typedef __int128 i128; typedef long long i64;
static int mach; static u64 P;
static inline u64 stepm(u64 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
static inline u64 stepK(u64 y){ if (mach == 1 && (y & 7) != 3 && 9*y < 7) return (u64)(-1LL); return stepm(y); }
static inline u128 stepT(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
static double RW[64];
static void kernel(int j, u64 h, double *D, double *Tbar, double *Dbar){   /* verbatim logic of cov446 */
  int K = 5 + 3*j; u64 mod = 1ULL << K, mk = mod - 1; u64 N = 1ULL << (3*j);
  int nl = 1 << (j-1); u64 *zz = malloc(sizeof(u64)*nl*2); int *SS = malloc(sizeof(int)*nl*2);
  double st = 0, sd = 0;
  for (u64 u = 0; u < N; u++){
    int c = (int)((3 - (u & 3)) & 3); double side[2][32]; memset(side, 0, sizeof side); double tot[2] = {0, 0};
    for (int q = 0; q < 2; q++){
      int t = c + 4*q; int n = 1; zz[0] = stepK((u + (u64)t*(h & mk)) & mk) & mk; SS[0] = __builtin_popcount(t);
      u64 hh = (h * P) & mk;
      for (int i = 1; i < j; i++){
        for (int a = n - 1; a >= 0; a--){
          u64 z = zz[a]; int s = SS[a]; int cc = (int)((3 - (z & 3)) & 3);
          zz[2*a] = stepK((z + (u64)cc*hh) & mk) & mk; SS[2*a] = s + __builtin_popcount(cc);
          zz[2*a+1] = stepK((z + (u64)(cc+4)*hh) & mk) & mk; SS[2*a+1] = s + __builtin_popcount(cc+4); }
        n *= 2; hh = (hh * P) & mk; }
      for (int a = 0; a < n; a++){ side[q][zz[a] & 31] += RW[SS[a]]; tot[q] += RW[SS[a]]; } }
    double coll = 0; for (int r = 0; r < 32; r++) coll += side[0][r]*side[1][r];
    double T = tot[0]*tot[1]; D[u] = 32*coll - T; st += T; sd += D[u]; }
  *Tbar = st / N; *Dbar = sd / N; free(zz); free(SS); }
static void kernel_int(int j, u64 h, i128 *sumD, i128 *sumT){
  int K = 5 + 3*j; u64 mk = (1ULL << K) - 1; u64 N = 1ULL << (3*j);
  int nl = 1 << (j-1); u64 zz[64]; int SS[64]; (void)nl;
  i128 sd = 0, st = 0;
  for (u64 u = 0; u < N; u++){
    int c = (int)((3 - (u & 3)) & 3); i64 side[2][32]; memset(side, 0, sizeof side); i64 tot[2] = {0, 0};
    for (int q = 0; q < 2; q++){
      int t = c + 4*q; int n = 1; zz[0] = stepK((u + (u64)t*(h & mk)) & mk) & mk; SS[0] = __builtin_popcount(t);
      u64 hh = (h * P) & mk;
      for (int i = 1; i < j; i++){
        for (int a = n - 1; a >= 0; a--){
          u64 z = zz[a]; int s = SS[a]; int cc = (int)((3 - (z & 3)) & 3);
          zz[2*a] = stepK((z + (u64)cc*hh) & mk) & mk; SS[2*a] = s + __builtin_popcount(cc);
          zz[2*a+1] = stepK((z + (u64)(cc+4)*hh) & mk) & mk; SS[2*a+1] = s + __builtin_popcount(cc+4); }
        n *= 2; hh = (hh * P) & mk; }
      for (int a = 0; a < n; a++){ i64 w = 1LL << (3*j - SS[a]); side[q][zz[a] & 31] += w; tot[q] += w; } }
    i64 coll = 0; for (int r = 0; r < 32; r++) coll += side[0][r]*side[1][r];
    i64 T = tot[0]*tot[1]; sd += (i128)(32*coll - T); st += T; }
  *sumD = sd; *sumT = st; }
static void pr(i128 x){ char b[60]; int i = 59; b[i] = 0; int neg = x < 0; u128 v = neg ? (u128)(-x) : (u128)x; if (!v) b[--i] = '0'; while (v){ b[--i] = '0' + (int)(v % 10); v /= 10; } if (neg) b[--i] = '-'; printf("%s", b + i); }
static double RW2[256], RW4[256], Z2[40], Z4[40];
static void zdfs(int dep, int S, u128 z, int MM){
  Z2[dep] += RW2[S]; Z4[dep] += RW4[S]; if (dep == MM) return;
  int c = (int)((3 - (int)(z & 3)) & 3); u128 ph = 1; for (int i = 0; i < dep; i++) ph *= P;
  zdfs(dep+1, S + __builtin_popcount(c), stepT(z + (u128)c*ph), MM);
  zdfs(dep+1, S + __builtin_popcount(c+4), stepT(z + (u128)(c+4)*ph), MM); }
int main(int argc, char **argv){
  if (!strcmp(argv[2], "B32")){ mach = 0; P = 9; } else if (!strcmp(argv[2], "B32P")){ mach = 1; P = 9; } else { mach = 2; P = 25; }
  if (!strcmp(argv[1], "cal")){
    int j = atoi(argv[3]); int K = 5 + 3*j; u64 mk = (1ULL << K) - 1;
    u64 x = P & mk; int ord = 1; while (x != 1){ x = (x*P) & mk; ord++; }
    u64 *H = malloc(sizeof(u64)*ord); H[0] = 1; for (int d = 1; d < ord; d++) H[d] = (H[d-1]*P) & mk;
    i128 *SD = malloc(sizeof(i128)*ord), *ST = malloc(sizeof(i128)*ord);
    #pragma omp parallel for schedule(dynamic, 64)
    for (int d = 0; d < ord; d++) kernel_int(j, H[d], &SD[d], &ST[d]);
    printf("ORD %d %d\n", j, ord);
    for (int d = 0; d < ord; d++){ printf("CAL %d %d %llu ", j, d, (unsigned long long)H[d]); pr(SD[d]); printf(" "); pr(ST[d]); printf("\n"); }
    return 0; }
  double rho = atof(argv[3]) / atof(argv[4]); int JMAX = atoi(argv[5]), MMAX = atoi(argv[6]);
  RW[0] = 1; for (int s = 1; s < 64; s++) RW[s] = RW[s-1]*rho;
  RW2[0] = RW4[0] = 1; for (int s = 1; s < 256; s++){ RW2[s] = RW2[s-1]*rho*rho; RW4[s] = RW4[s-1]*rho*rho*rho*rho; }
  memset(Z2, 0, sizeof Z2); memset(Z4, 0, sizeof Z4); zdfs(0, 0, 0, MMAX);
  for (int n = 0; n <= MMAX; n++) printf("Z %d %.17g %.17g\n", n, Z2[n], Z4[n]);
  for (int j = 1; j <= JMAX; j++){
    int K = 5 + 3*j; u64 mk = (1ULL << K) - 1; double *DT = malloc(sizeof(double) << (3*j));
    for (int d = 0; d + j <= MMAX; d++){
      u64 h = 1; for (int i = 0; i < d; i++) h = (h*P) & mk;
      double Tb, Db; kernel(j, h, DT, &Tb, &Db); double mx = 0;
      for (u64 u = 0; u < (1ULL << (3*j)); u++){ double e = fabs(DT[u] - Db); if (e > mx) mx = e; }
      printf("B %d %d %d %.17g %.17g %.17g\n", j, d, d + j, Tb, Db, mx); fflush(stdout); }
    free(DT); }
  return 0; }
