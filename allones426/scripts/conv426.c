/* Build 426 E1: the fast rigorous cell engine (checkpoint idea, rebuilt).
   F_n(theta; mu) = sum_{A' in D_n} prod_{s=1..n} |2cos(pi(theta - mu A')/3^s)|  =  (f * prod_i (delta_0 + delta_{mu 3^i}))(theta),
   an n-fold two-point convolution of f(theta) = prod_s |2cos(pi theta/3^s)| (period 3^n).
   Cells [c/N, (c+1)/N), c < L = 3^n N.  ghat[c] = prod_s (exact max of the factor over the closed cell + 1e-12)  (same as
   tsup403), then U <- U + shift(U, (mu 3^i mod 3^n) N) for i = 0..n-1.  U[c] >= sup over the cell of F, identically to
   tsup403's sum over all 2^n shifts (same cell values, same integer shifts), at cost O(n L) instead of O(2^n L).
   Final max x (1 + 1e-9) for rounding.
   usage: conv426 n N mu1 [mu2 ...]      output: mu bound argcell theta */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double cellmax(double a, double b, double P){
  double ua = a / P, ub = b / P; if (floor(ua) != floor(ub) || ua == floor(ua)) return 2.0;
  double va = fabs(2 * cos(M_PI * ua)), vb = fabs(2 * cos(M_PI * ub)); return (va > vb ? va : vb); }
int main(int argc, char **argv){
  int n = atoi(argv[1]); long N = atol(argv[2]);
  long M = 1; for (int i = 0; i < n; i++) M *= 3; long L = M * N;
  double *U = malloc(sizeof(double) * L), *W = malloc(sizeof(double) * L);
  if (!U || !W) { fprintf(stderr, "alloc\n"); return 1; }
  for (int t = 3; t < argc; t++){ long mu = ((atol(argv[t]) % M) + M) % M;
    #pragma omp parallel for schedule(static)
    for (long i = 0; i < L; i++){ double a = (double)i / N, b = (double)(i + 1) / N, p = 1, P = 1;
      for (int s = 1; s <= n; s++){ P *= 3; p *= (cellmax(a, b, P) + 1e-12); } U[i] = p; }
    long p3 = 1;
    for (int i = 0; i < n; i++){ long sh = ((mu % M) * p3 % M) * N;
      #pragma omp parallel for schedule(static)
      for (long c = 0; c < L; c++){ long j = c - sh; if (j < 0) j += L; W[c] = U[c] + U[j]; }
      double *T = U; U = W; W = T; p3 = p3 * 3 % M; }
    double bm = 0; long bc = -1;
    for (long c = 0; c < L; c++) if (U[c] > bm){ bm = U[c]; bc = c; }
    printf("%ld %.10f %ld %.6f\n", mu, bm * (1 + 1e-9), bc, (double)bc / N); fflush(stdout); }
  return 0; }
