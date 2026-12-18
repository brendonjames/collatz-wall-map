/* Build 446: resonance calendar + ancestor-pair (ball-to-ball) second moment of the age-j sibling net.
   Kernel exactly as ancientspec416/lib416.py: ancestor image u (mod 2^(3j)), phase h = P^d mod 2^K (K = 5 + 3j), coin c = (3-u) mod 4,
   two sibling subtrees from t = c, c+4, pushed j-1 more levels (phase multiplied by P each level), leaf image mod 32, weight rho^S.
   D_j(u) = 32 Coll - Tot.  Float64 weights (at rho = 1/2 every value is an exact dyadic, all sums exact below 2^53 scale).
   mode "cal": print Dbar/Tbar for every phase residue h in the 9- (or 25-) orbit mod 2^K, i.e. d = 0 .. ord-1.
   mode "cov": for every (j, d) with d + j <= MMAX, the tree to depth d (root z = 0, 415's step rule, rho^2 weights) gives
     S = sum_v w_v^2 D(u_v), diag = sum_v w_v^4 D(u_v)^2, cross[a] = 2 sum over nodes x at depth d - a of S_L(x) S_R(x)
     (a = split age of the ancestor pair), same with D replaced by D - Dbar (the resonance-subtracted fluctuation), plus Z_n(rho^2).
   usage: cov446 cal MACH JMAX | cov446 cov MACH rho_num rho_den JMAX MMAX */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int mach; static u64 P;
static inline u64 stepm(u64 y){ /* exact on residues: input mod 2^K, caller re-reduces */
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;   /* y >= 1 here except y = 0 mod 8 -> (−7)>>3 handled below */
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
static inline u64 stepK(u64 y){ /* floor division semantics as numpy for B32P when 9y - 7 < 0 (y = 0) */
  if (mach == 1 && (y & 7) != 3 && 9*y < 7) return (u64)(-1LL); /* (9*0-7)//8 = -1 */
  return stepm(y); }
static inline u128 stepT(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
static double RW[64];
/* kernel for all u in [0, 2^(3j)) at phase h; returns D[u], and Tbar, Dbar */
static void kernel(int j, u64 h, double *D, double *Tbar, double *Dbar){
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
/* tree DFS to depth d with rho^2 weights; returns S (sum w^2 D) and S' (sum w^2 (D - Dbar)) for the subtree; accumulates cross terms */
static double *DT; static double DB; static int DEP, JJ; static double cross[64], crossf[64], diag, diagf; static double RW2[256];
static void dfs(int dep, int S, u128 z, double *s, double *sf){
  if (dep == DEP){ u64 u = (u64)z & ((1ULL << (3*JJ)) - 1); double w2 = RW2[S], v = DT[u];
    *s = w2*v; *sf = w2*(v - DB); diag += w2*w2*v*v; diagf += w2*w2*(v - DB)*(v - DB); return; }
  int c = (int)((3 - (int)(z & 3)) & 3); double a, af, b, bf; u128 ph = 1; for (int i = 0; i < dep; i++) ph *= P;
  dfs(dep+1, S + __builtin_popcount(c), stepT(z + (u128)c*ph), &a, &af);
  dfs(dep+1, S + __builtin_popcount(c+4), stepT(z + (u128)(c+4)*ph), &b, &bf);
  int age = DEP - dep; cross[age] += 2*a*b; crossf[age] += 2*af*bf; *s = a + b; *sf = af + bf; }
static double Zn[40];
static void zdfs(int dep, int S, u128 z, int MM){
  Zn[dep] += RW2[S]; if (dep == MM) return;
  int c = (int)((3 - (int)(z & 3)) & 3); u128 ph = 1; for (int i = 0; i < dep; i++) ph *= P;
  zdfs(dep+1, S + __builtin_popcount(c), stepT(z + (u128)c*ph), MM);
  zdfs(dep+1, S + __builtin_popcount(c+4), stepT(z + (u128)(c+4)*ph), MM); }
int main(int argc, char **argv){
  if (!strcmp(argv[2], "B32")){ mach = 0; P = 9; } else if (!strcmp(argv[2], "B32P")){ mach = 1; P = 9; } else { mach = 2; P = 25; }
  if (!strcmp(argv[1], "cal")){
    int JMAX = atoi(argv[3]); for (int s = 0; s < 64; s++) RW[s] = 1.0 / (double)(1ULL << s);
    for (int j = 1; j <= JMAX; j++){
      int K = 5 + 3*j; u64 mk = (1ULL << K) - 1; u64 h = 1; int ord = 0; double *D = malloc(sizeof(double) << (3*j));
      /* period of h = P^d mod 2^K */
      u64 x = P & mk; ord = 1; while (x != 1){ x = (x*P) & mk; ord++; }
      int dmax = ord; if (argc > 4 && atoi(argv[4]) < dmax) dmax = atoi(argv[4]);
      for (int d = 0; d < dmax; d++){ double Tb, Db; kernel(j, h, D, &Tb, &Db);
        printf("CAL %d %d %d %llu %.17g %.17g %.17g\n", j, ord, d, (unsigned long long)h, Tb, Db, Db/Tb); fflush(stdout); h = (h*P) & mk; }
      free(D); }
    return 0; }
  double rho = atof(argv[3]) / atof(argv[4]); int JMAX = atoi(argv[5]), MMAX = atoi(argv[6]);
  RW[0] = 1; for (int s = 1; s < 64; s++) RW[s] = RW[s-1]*rho; RW2[0] = 1; for (int s = 1; s < 256; s++) RW2[s] = RW2[s-1]*rho*rho;
  memset(Zn, 0, sizeof Zn); zdfs(0, 0, 0, MMAX);
  for (int n = 0; n <= MMAX; n++) printf("Z2 %d %.17g\n", n, Zn[n]);
  for (int j = 1; j <= JMAX; j++){
    int K = 5 + 3*j; u64 mk = (1ULL << K) - 1; DT = malloc(sizeof(double) << (3*j)); JJ = j;
    for (int d = 0; d + j <= MMAX; d++){
      u64 h = 1; for (int i = 0; i < d; i++) h = (h*P) & mk;
      double Tb, Db; kernel(j, h, DT, &Tb, &Db); DB = Db; DEP = d;
      memset(cross, 0, sizeof cross); memset(crossf, 0, sizeof crossf); diag = diagf = 0; double s, sf;
      dfs(0, 0, 0, &s, &sf);
      printf("COV %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g", j, d, d + j, Tb, Db, s, sf, diag, diagf);
      for (int a = 1; a <= d; a++) printf(" %.17g %.17g", cross[a], crossf[a]); printf("\n"); fflush(stdout); }
    free(DT); }
  return 0; }
