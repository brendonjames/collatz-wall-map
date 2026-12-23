/* Build 632 Stage A: the Rung 3a small-m lattice pieces, m = 2..8, shift by shift and branch-pair by branch-pair, in C.
   Same bound as rungalattice622/scripts/lattice622.py (cells, eigenvector g, certified lam, push, pairing are read from the dump that
   lattice632.py writes with 622's setup block); only the interval path product R_m(. + s) is re-organised:
     R_m(z + s) <= sum over the 2^m branch words eps of prod_(t=0..m-1) K_(t+1)[A_(t+1) mod 3^(t+1)](cell),
     A_0 = s, A_(t+1) = A_t - 2 eps_t 3^t,  K_t[rho](cell) = upper bound of |2 cos(pi y)| over y in [(cl + rho)/3^t - W_t, (ch + rho)/3^t + W_t].
   (The level-t interval of the branch word is ((cell + A_t)/3^t); |cos(pi y)| has period 1 in y and (A - rho)/3^t is an integer, so only
   A mod 3^t matters.  W_t = 1e-13 (1/3 + ... + 1/3^(t-1)) + 4e-15 covers 622's own per-level widening and the float error of the argument.)
   Rounding: |2cos| tabulated in round-to-nearest with 622's margins (x (1 + 1e-12) + 1e-15); every product, sum and push runs under
   fesetround(FE_UPWARD) (all quantities are positive, so upward rounding gives upper bounds); denominators lam^r gmin are rounded DOWN.
   Output per shift s: c_s(r0) = max over cells of (L^r0 R_m(. + s)) / (lam^r0 g) for r0 = 8, 11, and per branch pair (s, s'):
     cap = max_cells [aU c_s gmaxA + bU c_s' gmaxB] / lam^(m+1)   (upward), with s' = s - u 3^(m-1) mod 3^m, u = 1, 2.
   usage: lattice632 CELLS.bin M CTRL(0|1) OUTPREFIX      CTRL = 1 lets s = 0 mod 3 (and s = 0, the window copy) back in: must NOT close. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <fenv.h>
#include <omp.h>
#pragma STDC FENV_ACCESS ON
static int N; static double LAM; static double *cl, *ch, *aU, *bU, *gmin, *gmaxc; static long *iA, *iB;
static double *Ktab[10]; static long P3[12];
static void rd(FILE *f, void *p, size_t sz, size_t n){ if (fread(p, sz, n, f) != n){ fprintf(stderr, "short read\n"); exit(1); } }
static double cint_hi(double lo, double hi){
  double va = fabs(2 * cos(M_PI * lo)), vb = fabs(2 * cos(M_PI * hi));
  double mx = (floor(hi) > floor(lo)) ? 2.0 : (va > vb ? va : vb);
  return mx * (1 + 1e-12) + 1e-15; }
int main(int argc, char **argv){
  FILE *f = fopen(argv[1], "rb"); int M = atoi(argv[2]); int CT = atoi(argv[3]); const char *pre = argv[4];
  rd(f, &N, sizeof(int), 1); rd(f, &LAM, sizeof(double), 1);
  cl = malloc(8 * N); ch = malloc(8 * N); aU = malloc(8 * N); bU = malloc(8 * N); gmin = malloc(8 * N); gmaxc = malloc(8 * N); iA = malloc(8 * N); iB = malloc(8 * N);
  rd(f, cl, 8, N); rd(f, ch, 8, N); rd(f, aU, 8, N); rd(f, bU, 8, N); rd(f, gmin, 8, N); rd(f, gmaxc, 8, N); rd(f, iA, 8, N); rd(f, iB, 8, N); fclose(f);
  P3[0] = 1; for (int i = 1; i < 12; i++) P3[i] = P3[i-1] * 3;
  double t0 = omp_get_wtime();
  /* K tables (round to nearest + 622's value margins) */
  fesetround(FE_TONEAREST);
  for (int t = 1; t <= M; t++){
    double W = 4e-15; for (int j = 1; j < t; j++) W += 1e-13 / (double)P3[j];
    Ktab[t] = malloc(sizeof(double) * (size_t)P3[t] * N);
    #pragma omp parallel for schedule(static)
    for (long r = 0; r < P3[t]; r++) for (int i = 0; i < N; i++){
      double lo = (cl[i] + (double)r) / (double)P3[t] - W, hi = (ch[i] + (double)r) / (double)P3[t] + W;
      Ktab[t][(size_t)r * N + i] = cint_hi(lo, hi); } }
  /* denominators rounded down */
  int R0[2] = {8, 11}; double *den[2];
  fesetround(FE_DOWNWARD);
  for (int k = 0; k < 2; k++){ den[k] = malloc(8 * N); double L = 1; for (int r = 0; r < R0[k]; r++) L *= LAM; for (int i = 0; i < N; i++) den[k][i] = L * gmin[i]; }
  double LM1 = 1; for (int r = 0; r < M + 1; r++) LM1 *= LAM;
  fesetround(FE_TONEAREST);
  double tK = omp_get_wtime() - t0;
  /* shifts */
  long Pm = P3[M]; long ns = 0; long *sv = malloc(sizeof(long) * Pm);
  for (long s = 0; s < Pm; s++) if ((s % 3 || CT) && (s || CT)) sv[ns++] = s;
  double *cs8 = calloc(Pm, 8), *cs11 = calloc(Pm, 8), *hmax = calloc(Pm, 8);
  #pragma omp parallel
  { fesetround(FE_UPWARD);
    double *H = malloc(8 * N), *phi = malloc(8 * N), *nphi = malloc(8 * N); double *stk[12]; for (int t = 0; t <= M; t++) stk[t] = malloc(8 * N);
    #pragma omp for schedule(dynamic, 1)
    for (long is = 0; is < ns; is++){
      long s = sv[is];
      for (int i = 0; i < N; i++) H[i] = 0;
      /* DFS over the 2^M branch words: stk[t] = product of the first t factors */
      for (int i = 0; i < N; i++) stk[0][i] = 1.0;
      long A[12]; A[0] = s; int eps[12]; int t = 0; eps[0] = -1;
      while (t >= 0){
        if (t == M){ for (int i = 0; i < N; i++) H[i] += stk[M][i]; t--; continue; }
        if (eps[t] >= 1){ t--; continue; }
        eps[t]++;
        A[t+1] = A[t] - 2L * eps[t] * P3[t];
        long rho = ((A[t+1] % P3[t+1]) + P3[t+1]) % P3[t+1];
        const double *K = Ktab[t+1] + (size_t)rho * N; double *a = stk[t], *b = stk[t+1];
        for (int i = 0; i < N; i++) b[i] = a[i] * K[i];
        t++; eps[t] = -1;
      }
      double hm = 0; for (int i = 0; i < N; i++) if (H[i] > hm) hm = H[i]; hmax[s] = hm;
      memcpy(phi, H, 8 * N);
      for (int r = 1; r <= 11; r++){
        for (int i = 0; i < N; i++) nphi[i] = (aU[i] * phi[iA[i]] + bU[i] * phi[iB[i]]) * (1 + 1e-12);
        double *tmp = phi; phi = nphi; nphi = tmp;
        if (r == 8 || r == 11){ double c = 0; double *dd = den[r == 8 ? 0 : 1];
          for (int i = 0; i < N; i++){ double v = phi[i] / dd[i]; if (v > c) c = v; }
          if (r == 8) cs8[s] = c; else cs11[s] = c; } }
    }
    free(H); free(phi); free(nphi); for (int t = 0; t <= M; t++) free(stk[t]); }
  double tS = omp_get_wtime() - t0 - tK;
  /* branch pairs (upward) */
  char fn[512]; snprintf(fn, sizeof fn, "%s_m%d%s.txt", pre, M, CT ? "_ctrl" : "");
  FILE *o = fopen(fn, "w");
  fprintf(o, "# lattice632 m %d ctrl %d N %d lam %.17g shifts %ld ktab_s %.1f shifts_s %.1f\n", M, CT, N, LAM, ns, tK, tS);
  for (long is = 0; is < ns; is++){ long s = sv[is]; fprintf(o, "S %ld %.17g %.17g %.17g\n", s, cs8[s], cs11[s], hmax[s]); }
  double *gA = malloc(8 * N), *gB = malloc(8 * N); for (int i = 0; i < N; i++){ gA[i] = gmaxc[iA[i]]; gB[i] = gmaxc[iB[i]]; }
  double best8 = 0, best11 = 0; long b8s = -1, b8t = -1, b11s = -1, b11t = -1;
  fesetround(FE_UPWARD);
  for (long is = 0; is < ns; is++){ long s = sv[is];
    for (int u = 1; u <= 2; u++){
      long s2 = (((s - u * P3[M-1]) % Pm) + Pm) % Pm;
      if (!((s2 % 3 || CT) && (s2 || CT))) continue;
      double v8 = 0, v11 = 0;
      for (int i = 0; i < N; i++){ double a = aU[i] * cs8[s] * gA[i] + bU[i] * cs8[s2] * gB[i]; if (a > v8) v8 = a;
                                   double b = aU[i] * cs11[s] * gA[i] + bU[i] * cs11[s2] * gB[i]; if (b > v11) v11 = b; }
      fprintf(o, "P %ld %ld %.17g %.17g\n", s, s2, v8, v11);
      if (v8 > best8){ best8 = v8; b8s = s; b8t = s2; } if (v11 > best11){ best11 = v11; b11s = s; b11t = s2; } } }
  /* divide by lam^(m+1) rounded down -> upward quotient */
  double cap8 = best8 / LM1, cap11 = best11 / LM1;
  fesetround(FE_TONEAREST);
  fprintf(o, "CAP r0 8 %.17g pair %ld %ld r0 11 %.17g pair %ld %ld\n", cap8, b8s, b8t, cap11, b11s, b11t);
  fclose(o);
  printf("m %d ctrl %d shifts %ld: cap(r0=8) %.9f pair (%ld,%ld)  cap(r0=11) %.9f pair (%ld,%ld)  [K tables %.1f s, shifts %.1f s]\n", M, CT, ns, cap8, b8s, b8t, cap11, b11s, b11t, tK, tS);
  return 0; }
