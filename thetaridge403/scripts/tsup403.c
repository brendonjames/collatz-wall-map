/* Build 403: 339's rigorous cell engine for the fiber sup, with an optional theta mask.
     F_n(theta; mu) = sum_{A' in D_n} prod_{s=1..n} |2cos(pi(theta - mu A')/3^s)|,   theta real (period 3^n).
   Cells [i/N,(i+1)/N), i < 3^n N.  On each cell every factor is replaced by its exact max over the closed cell
   (2 if the cell contains a multiple of 3^s, else the larger endpoint value) plus 1e-12, so the cell sum is an
   upper bound for sup_{theta in cell} F.  Final max multiplied by (1 + 1e-9) for rounding (sums of <= 2^n positive doubles).
   usage: tsup403 n N @mulist [maskfile]
     maskfile: 3^n*N bytes '0'/'1' (no separators); only cells marked 1 are scanned (theta restricted to their union).
   Output: one line per mu: mu bound argcell. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double cellmax(double a, double b, double P){
  double ua = a / P, ub = b / P; if (floor(ua) != floor(ub) || ua == floor(ua)) return 2.0;
  double va = fabs(2 * cos(M_PI * ua)), vb = fabs(2 * cos(M_PI * ub)); return (va > vb ? va : vb); }
int main(int argc, char **argv){
  int n = atoi(argv[1]); long N = atol(argv[2]);
  long M = 1; for (int i = 0; i < n; i++) M *= 3; long L = M * N; int K = 1 << n;
  double *gh = malloc(sizeof(double) * L);
  #pragma omp parallel for schedule(static)
  for (long i = 0; i < L; i++){ double a = (double)i / N, b = (double)(i + 1) / N, p = 1, P = 1;
    for (int s = 1; s <= n; s++){ P *= 3; p *= (cellmax(a, b, P) + 1e-12); } gh[i] = p; }
  long *D = malloc(sizeof(long) * K);
  for (int m = 0; m < K; m++){ long v = 0, p = 1; for (int i = 0; i < n; i++){ if (m >> i & 1) v += p; p *= 3; } D[m] = v; }
  long nmu = 0; long *mus = malloc(sizeof(long) * 4096);
  { FILE *f = fopen(argv[3] + 1, "r"); long mu; while (fscanf(f, "%ld", &mu) == 1) mus[nmu++] = ((mu % M) + M) % M; fclose(f); }
  char *mask = NULL;
  if (argc > 4){ mask = malloc(L); FILE *f = fopen(argv[4], "rb"); long got = fread(mask, 1, L, f); fclose(f);
    if (got != L){ fprintf(stderr, "mask size %ld != %ld\n", got, L); return 1; } }
  for (long t = 0; t < nmu; t++){ long mu = mus[t]; long *sh = malloc(sizeof(long) * K);
    for (int m = 0; m < K; m++) sh[m] = ((mu * D[m]) % M) * N;
    double bm = 0; long bc = -1;
    #pragma omp parallel
    { double lb = 0; long lc = -1;
      #pragma omp for schedule(static)
      for (long c = 0; c < L; c++){ if (mask && mask[c] != '1') continue;
        double s = 0; for (int m = 0; m < K; m++){ long j = c - sh[m]; if (j < 0) j += L; s += gh[j]; }
        if (s > lb){ lb = s; lc = c; } }
      #pragma omp critical
      { if (lb > bm){ bm = lb; bc = lc; } } }
    printf("%ld %.10f %ld %.6f\n", mu, bm * (1 + 1e-9), bc, (double)bc / N); fflush(stdout); free(sh); }
  return 0; }
