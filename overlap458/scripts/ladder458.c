/* Build 458 E1: the multi-rung branch-and-bound ladder for one-trit-past-the-ridge caps T_(d+1)[exact d].
   Two PROVED identities (Build 426):
     ridge:   F_k(y; 2)  = |2cos(pi y/3)| F_(k-1)(y/3; 2) + |2cos(pi (y-2)/3)| F_(k-1)((y-2)/3; 2)
     defect:  F_(d+1)(3x; 2 + u 3^d) = |2cos(pi x)| F_d(x; 2) + |2cos(pi (x - 2/3))| F_d(x - 2/3 - u 3^(d-1); 2)
   An interval [a,b] at level k is bounded by recursing both branches (intervals shrink by 3 per level) down to a rigorous
   cell table of F_j(.; 2) (conv426's engine: N cells per unit, cell maxima of every factor, 2-point convolutions), where a
   range max over the covered cells is taken.  Weights use the exact max of |2cos(pi u)| over the u-interval (+1e-12);
   every division by 3 is widened by EPS for rounding.  Top level: x-cells of [0, 3^d); a cell whose bound is below TAU
   stops, otherwise it is bisected down to WMIN.  The cap is the max over final cells (a rigorous upper bound of the sup);
   FAIL counts final cells (width <= WMIN) whose bound is >= TARGET.  Final x (1 + 1e-9).
   Memory: two arrays of 3^j N doubles during the table build (j = 13, N = 64: 1.63 GB), then one.
   usage: ladder458 d u j N tau_frac wmin_log2 [target_base]     (target = target_base^(d+1), default 3.18809; tau = tau_frac*target) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
#define EPS 1e-7
static double *U; static long L, NC; static int J; static double *BLK1, *BLK2; static long NB1, NB2;
#define B1 64
#define B2 4096
static double cellmax(double a, double b, double P){
  double ua = a / P, ub = b / P; if (floor(ua) != floor(ub) || ua == floor(ua)) return 2.0;
  double va = fabs(2 * cos(M_PI * ua)), vb = fabs(2 * cos(M_PI * ub)); return (va > vb ? va : vb); }
static double wmax(double lo, double hi){ /* max |2cos(pi u)| over [lo,hi] */
  if (hi - lo >= 1.0 || floor(lo) != floor(hi) || lo == floor(lo)) return 2.0 + 1e-12;
  double va = fabs(2 * cos(M_PI * lo)), vb = fabs(2 * cos(M_PI * hi)); return (va > vb ? va : vb) + 1e-12; }
static double gmaxall;
static double rmax(long i0, long i1){ /* max U[i0..i1], 0 <= i0 <= i1 < L */
  double m = 0; long i = i0;
  while (i <= i1 && (i % B1)) { if (U[i] > m) m = U[i]; i++; }
  while (i + B1 - 1 <= i1 && (i % B2)) { if (BLK1[i / B1] > m) m = BLK1[i / B1]; i += B1; }
  while (i + B2 - 1 <= i1) { if (BLK2[i / B2] > m) m = BLK2[i / B2]; i += B2; }
  while (i + B1 - 1 <= i1) { if (BLK1[i / B1] > m) m = BLK1[i / B1]; i += B1; }
  while (i <= i1) { if (U[i] > m) m = U[i]; i++; }
  return m; }
static double tablemax(double a, double b){
  double c0 = floor(a * NC), c1 = floor(b * NC);
  if (c1 - c0 + 1 >= (double)L) return gmaxall;
  long i0 = (long)fmod(c0, (double)L); if (i0 < 0) i0 += L; long cnt = (long)(c1 - c0);
  long i1 = i0 + cnt;
  if (i1 < L) return rmax(i0, i1);
  double m1 = rmax(i0, L - 1), m2 = rmax(0, i1 - L); return m1 > m2 ? m1 : m2; }
static double bound(int k, double a, double b){   /* sup of F_k(y;2) over y in [a,b] */
  if (k == J) return tablemax(a, b);
  double a1 = a / 3 - EPS, b1 = b / 3 + EPS, a2 = (a - 2) / 3 - EPS, b2 = (b - 2) / 3 + EPS;
  return wmax(a1, b1) * bound(k - 1, a1, b1) + wmax(a2, b2) * bound(k - 1, a2, b2); }
static int D; static long Ushift; static double P3d1;
static double topbound(double a, double b){        /* sup of F_(d+1)(3x; 2+u3^d) over x in [a,b] */
  double w1 = wmax(a - EPS, b + EPS), w2 = wmax(a - 2.0 / 3 - EPS, b - 2.0 / 3 + EPS);
  return w1 * bound(D, a - EPS, b + EPS) + w2 * bound(D, a - 2.0 / 3 - (double)Ushift * P3d1 - EPS, b - 2.0 / 3 - (double)Ushift * P3d1 + EPS); }
static double TAU, TARGET, WMIN; static long nfail, nleaf;
static double cert(double a, double b){
  double v = topbound(a, b);
  if (v < TAU) { 
    #pragma omp atomic
    nleaf++;
    return v; }
  if (b - a <= WMIN) {
    #pragma omp atomic
    nleaf++;
    if (v >= TARGET) {
      #pragma omp atomic
      nfail++; }
    return v; }
  double m = 0.5 * (a + b), v1 = cert(a, m), v2 = cert(m, b); return v1 > v2 ? v1 : v2; }
int main(int argc, char **argv){
  D = atoi(argv[1]); Ushift = atol(argv[2]); J = atoi(argv[3]); NC = atol(argv[4]); double tf = atof(argv[5]); int wl = atoi(argv[6]);
  double base = argc > 7 ? atof(argv[7]) : 3.18809;
  TARGET = pow(base, D + 1); TAU = tf * TARGET; WMIN = ldexp(1.0, -wl); P3d1 = pow(3.0, D - 1);
  long M = 1; for (int i = 0; i < J; i++) M *= 3; L = M * NC;
  U = malloc(sizeof(double) * L); double *W = malloc(sizeof(double) * L); if (!U || !W) { fprintf(stderr, "alloc\n"); return 1; }
  double t0 = omp_get_wtime();
  #pragma omp parallel for schedule(static)
  for (long i = 0; i < L; i++){ double a = (double)i / NC, b = (double)(i + 1) / NC, p = 1, P = 1;
    for (int s = 1; s <= J; s++){ P *= 3; p *= (cellmax(a, b, P) + 1e-12); } U[i] = p; }
  long p3 = 1;
  for (int i = 0; i < J; i++){ long sh = ((2 % M) * p3 % M) * NC;
    #pragma omp parallel for schedule(static)
    for (long c = 0; c < L; c++){ long j = c - sh; if (j < 0) j += L; W[c] = U[c] + U[j]; }
    double *T = U; U = W; W = T; p3 = p3 * 3 % M; }
  free(W);
  NB1 = (L + B1 - 1) / B1; NB2 = (L + B2 - 1) / B2; BLK1 = calloc(NB1, 8); BLK2 = calloc(NB2, 8); gmaxall = 0;
  for (long i = 0; i < L; i++){ if (U[i] > BLK1[i / B1]) BLK1[i / B1] = U[i]; if (U[i] > BLK2[i / B2]) BLK2[i / B2] = U[i]; if (U[i] > gmaxall) gmaxall = U[i]; }
  printf("# table F_%d(.;2), N = %ld cells/unit, %ld cells (%.2f GB during build), max %.10f, %.1f s\n", J, NC, L, 2.0 * L * 8 / 1e9, gmaxall * (1 + 1e-9), omp_get_wtime() - t0);
  long P3d = 1; for (int i = 0; i < D; i++) P3d *= 3;   /* x in [0, 3^d) */
  double best = 0; nfail = 0; nleaf = 0; double t1 = omp_get_wtime();
  #pragma omp parallel for schedule(dynamic, 4096) reduction(max:best)
  for (long c = 0; c < P3d; c++){ double v = cert((double)c, (double)c + 1); if (v > best) best = v; }
  best *= (1 + 1e-9);
  printf("d %d u %ld (mu = 2 + %ld*3^%d, n = %d): cap %.10f  target %.4f^%d = %.4f  ratio %.6f  T^(1/n) %.7f  leaves %ld  FAIL %ld  %s  (%.1f s)\n",
         D, Ushift, Ushift, D, D + 1, best, base, D + 1, TARGET, best / TARGET, pow(best, 1.0 / (D + 1)), nleaf, nfail, nfail ? "NOT CERTIFIED" : "CERTIFIED < target", omp_get_wtime() - t1);
  return 0; }
