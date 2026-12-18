/* Build 426 E1: the two-branch ladder.  Uses the PROVED identity
     F_(d+1)(3x; 2 + u 3^d) = |2cos(pi x)| F_d(x; 2) + |2cos(pi (x - 2/3))| F_d(x - 2/3 - u 3^(d-1); 2)
   to bound the (d+1)-trit fiber from a rigorous cell table of the d-trit ridge fiber (conv426's U array, N cells per unit).
   x-cells have width 1/(kN), so x sits in ONE inner cell for branch 1; branch 2 spans at most two inner cells (max taken).
   The two weights get their exact max over the x-cell (+1e-12).  Final x (1 + 1e-9).
   usage: ladder426 d N k u1 [u2 ...]      (u = 0 gives the ridge at n = d+1, for comparison) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double cellmax(double a, double b, double P){
  double ua = a / P, ub = b / P; if (floor(ua) != floor(ub) || ua == floor(ua)) return 2.0;
  double va = fabs(2 * cos(M_PI * ua)), vb = fabs(2 * cos(M_PI * ub)); return (va > vb ? va : vb); }
int main(int argc, char **argv){
  int n = atoi(argv[1]); long N = atol(argv[2]); long k = atol(argv[3]);
  long M = 1; for (int i = 0; i < n; i++) M *= 3; long L = M * N;
  double *U = malloc(sizeof(double) * L), *W = malloc(sizeof(double) * L);
  #pragma omp parallel for schedule(static)
  for (long i = 0; i < L; i++){ double a = (double)i / N, b = (double)(i + 1) / N, p = 1, P = 1;
    for (int s = 1; s <= n; s++){ P *= 3; p *= (cellmax(a, b, P) + 1e-12); } U[i] = p; }
  long p3 = 1;
  for (int i = 0; i < n; i++){ long sh = ((2 % M) * p3 % M) * N;
    #pragma omp parallel for schedule(static)
    for (long c = 0; c < L; c++){ long j = c - sh; if (j < 0) j += L; W[c] = U[c] + U[j]; }
    double *T = U; U = W; W = T; p3 = p3 * 3 % M; }
  free(W);
  double rmax = 0; for (long c = 0; c < L; c++) if (U[c] > rmax) rmax = U[c];
  printf("# inner ridge table n = %d N = %ld: max %.10f\n", n, N, rmax * (1 + 1e-9));
  long p3d = M / 3;   /* 3^(d-1) */
  for (int t = 4; t < argc; t++){ long u = atol(argv[t]); long shU = ((u * p3d) % M) * N;
    double bm = 0; long bc = -1;
    #pragma omp parallel
    { double lb = 0; long lc = -1;
      #pragma omp for schedule(static)
      for (long c = 0; c < k * L; c++){
        double xlo = (double)c / (k * N), xhi = (double)(c + 1) / (k * N);
        double wa = cellmax(xlo, xhi, 1.0) + 1e-12, wb = cellmax(xlo - 2.0 / 3, xhi - 2.0 / 3, 1.0) + 1e-12;
        if (xlo - 2.0 / 3 < 0) wb = cellmax(xlo - 2.0 / 3 + 3, xhi - 2.0 / 3 + 3, 1.0) + 1e-12;
        long i1 = c / k;
        /* branch 2: x - 2/3 in units of 1/(3kN): [3c - 2kN, 3c + 3 - 2kN) -> inner cells of 3k units */
        long lo = 3 * c - 2 * k * N, hi = 3 * c + 2 - 2 * k * N;
        long jlo = (long)floor((double)lo / (3 * k)), jhi = (long)floor((double)hi / (3 * k));
        double v2 = 0;
        for (long j = jlo; j <= jhi; j++){ long jj = ((j - shU) % L + L) % L; if (U[jj] > v2) v2 = U[jj]; }
        double s = wa * U[i1] + wb * v2;
        if (s > lb){ lb = s; lc = c; } }
      #pragma omp critical
      { if (lb > bm){ bm = lb; bc = lc; } } }
    printf("u %ld (mu = 2 + %ld*3^%d at n = %d): bound %.10f at theta = %.6f\n", u, u, n, n + 1, bm * (1 + 1e-9), 3.0 * bc / (k * N)); fflush(stdout); }
  return 0; }
