/* Build 517: the age-j sibling kernel of ballcov446 / rho4shot477 (verbatim tree logic), generalised to collisions mod 2^b.
   D_j^(b)(u; h) = 2^b * sum_{r mod 2^b} side0[r] side1[r] - tot0 * tot1,  sides = the two sibling subtrees' j-step landings,
   weights 2^(3j - S) as exact integers (rho = 1/2).  b = 5 is the archived kernel.
   mode period MACH J NS : per-u checks on NS random (u, h): D(u; h + s 2^(3+3j)) == D(u; h) for s = 1..3 (period theorem),
                           and the halving identity D(u;h) + D(u; h + 2^(2+3j)) == 2 D^(4)(u; h)  (exact integers).
   mode calsum MACH J    : exact sums over one full period (h = P^d, d < 8^j) and all u, for b = 1..5.
   mode shell MACH J D0 D1 rho : per depth d in [D0, D1]: Dbar, max|D - Dbar| over all u, and per free-run shell r (of u mod 2^(3j),
                           capped at j): max|D - Dbar| and count; uniform RMS (doubles, weights rho^S as in 446).            */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned long long u64; typedef __int128 i128; typedef long long i64;
static int mach; static u64 P;
static inline u64 stepm(u64 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
static inline u64 stepK(u64 y){ if (mach == 1 && (y & 7) != 3 && 9*y < 7) return (u64)(-1LL); return stepm(y); }
static double RW[64];
/* leaves of the two sibling subtrees: residue mod 32 and popcount sum */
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
static i64 Dint(int j, u64 u, u64 h, int b){
  u64 z0[64], z1[64]; int S0[64], S1[64]; sides(j, u, h, z0, S0, z1, S1);
  i64 s0[32] = {0}, s1[32] = {0}, t0 = 0, t1 = 0; int n = 1 << (j - 1); u64 m = (1ULL << b) - 1;
  for (int a = 0; a < n; a++){ i64 w0 = 1LL << (3*j - S0[a]), w1 = 1LL << (3*j - S1[a]); s0[z0[a] & m] += w0; s1[z1[a] & m] += w1; t0 += w0; t1 += w1; }
  i64 coll = 0; for (u64 r = 0; r <= m; r++) coll += s0[r]*s1[r];
  return (i64)(1LL << b) * coll - t0*t1; }
static double Ddbl(int j, u64 u, u64 h){
  u64 z0[64], z1[64]; int S0[64], S1[64]; sides(j, u, h, z0, S0, z1, S1);
  double s0[32] = {0}, s1[32] = {0}, t0 = 0, t1 = 0; int n = 1 << (j - 1);
  for (int a = 0; a < n; a++){ s0[z0[a] & 31] += RW[S0[a]]; s1[z1[a] & 31] += RW[S1[a]]; t0 += RW[S0[a]]; t1 += RW[S1[a]]; }
  double coll = 0; for (int r = 0; r < 32; r++) coll += s0[r]*s1[r]; return 32*coll - t0*t1; }
static int frres(u64 u, int cap){ int k = 0; while (k < cap && (u & 3) == 3){ u = stepm(u); k++; } return k; }
int main(int argc, char **argv){
  if (!strcmp(argv[2], "B32")){ mach = 0; P = 9; } else if (!strcmp(argv[2], "B32P")){ mach = 1; P = 9; } else { mach = 2; P = 25; }
  int j = atoi(argv[3]); int K = 5 + 3*j; u64 mk = (1ULL << K) - 1; u64 N = 1ULL << (3*j);
  if (!strcmp(argv[1], "period")){
    int NS = atoi(argv[4]); srand(517 + j); long bad1 = 0, bad2 = 0;
    for (int it = 0; it < NS; it++){
      u64 u = (((u64)rand() << 31) ^ rand()) & (N - 1); u64 d = rand() % (1u << 20); u64 h = 1; u64 b = P, e = d;
      while (e){ if (e & 1) h = (h*b) & mk; b = (b*b) & mk; e >>= 1; }
      i64 D0 = Dint(j, u, h, 5);
      for (u64 s = 1; s < 4; s++) if (Dint(j, u, (h + (s << (3 + 3*j))) & mk, 5) != D0) bad1++;
      if (D0 + Dint(j, u, (h + (1ULL << (2 + 3*j))) & mk, 5) != 2*Dint(j, u, h, 4)) bad2++; }
    printf("PERIOD %s j %d samples %d  period-theorem violations %ld  halving-identity violations %ld\n", argv[2], j, NS, bad1, bad2); return 0; }
  if (!strcmp(argv[1], "calsum")){
    u64 per = 1ULL << (3*j); i128 tot[6] = {0};
    #pragma omp parallel
    { i128 loc[6] = {0};
      #pragma omp for schedule(dynamic, 16)
      for (u64 d = 0; d < per; d++){ u64 h = 1, b = P, e = d; while (e){ if (e & 1) h = (h*b) & mk; b = (b*b) & mk; e >>= 1; }
        for (u64 u = 0; u < N; u++) for (int bb = 1; bb <= 5; bb++) loc[bb] += Dint(j, u, h, bb); }
      #pragma omp critical
      for (int bb = 1; bb <= 5; bb++) tot[bb] += loc[bb]; }
    printf("CALSUM %s j %d period %llu", argv[2], j, per); for (int bb = 1; bb <= 5; bb++) printf("  b=%d: %lld", bb, (long long)tot[bb]); printf("\n"); return 0; }
  int D0 = atoi(argv[4]), D1 = atoi(argv[5]); double rho = atof(argv[6]); RW[0] = 1; for (int s = 1; s < 64; s++) RW[s] = RW[s-1]*rho;
  double *DD = malloc(sizeof(double)*N); int *SH = malloc(sizeof(int)*N);
  for (u64 u = 0; u < N; u++) SH[u] = frres(u, j);
  for (int d = D0; d <= D1; d++){
    u64 h = 1; for (int i = 0; i < d; i++) h = (h*P) & mk;
    #pragma omp parallel for schedule(static)
    for (u64 u = 0; u < N; u++) DD[u] = Ddbl(j, u, h);
    double mean = 0; for (u64 u = 0; u < N; u++) mean += DD[u]; mean /= N;
    double mx = 0, ss = 0, shmax[64] = {0}; long shn[64] = {0};
    for (u64 u = 0; u < N; u++){ double a = fabs(DD[u] - mean); if (a > mx) mx = a; ss += a*a; if (a > shmax[SH[u]]) shmax[SH[u]] = a; shn[SH[u]]++; }
    printf("SHELL %s j %d d %d Dbar %.10g maxdev %.10g rms %.10g", argv[2], j, d, mean, mx, sqrt(ss/N));
    for (int r = 0; r <= j; r++) printf(" r%d %ld %.10g", r, shn[r], shmax[r]); printf("\n"); fflush(stdout); }
  return 0; }
