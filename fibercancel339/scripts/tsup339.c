/* Build 339 E1: rigorous upper bound for the affine-fiber sup
     T_n(q) = sup_{theta real, mu unit mod 3^n} sum_{A' in D_n} prod_{s=1..n} |2cos(pi(theta - mu A')/3^s)|^q,
   D_n = {sum_{i<n} e_i 3^i : e_i in {0,1}} (2^n points).
   Cell method: theta-axis cut into cells [i/N,(i+1)/N), i < L = 3^n N (period 3^n).  Since mu A' is an integer,
   theta in cell c  =>  theta - mu A' in cell (c - mu A' N) mod L exactly.  On each cell every factor is replaced by its exact
   max over the cell (2 if the cell contains a multiple of 3^s, else the larger endpoint value), plus 1e-12, so
   ghat[i] >= sup_cell g.  Then sup_{theta in cell c} f(theta) <= sum_{A'} ghat[c - mu A' N].  Sums of positive doubles:
   relative rounding < 2^n * 2^-52; we multiply the final max by (1 + 1e-9).   mu and -mu give mirror images (theta -> -theta),
   so mu runs over units in [1, 3^n/2].
   usage: tsup339 n N q [dumpfile | @mulist]
     dumpfile: writes "mu bound" for every mu (used to prune deeper levels);
     @mulist : only the mu values listed in that file (the pruned survivors; mu and -mu both allowed).
   Pruning lemma (PROVED): f_{n,mu}(theta) <= T_a * f_{n-a, mu mod 3^(n-a)}(theta) pointwise, so a mu whose level-(n-a)
   class bound times T_a is below a value already attained need not be scanned. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double cellmax(double a, double b, double P){ /* max of |2cos(pi x / P)| on [a,b] */
  double ua = a / P, ub = b / P; if (floor(ua) != floor(ub) || ua == floor(ua)) return 2.0; /* contains an integer of x/P */
  double va = fabs(2 * cos(M_PI * ua)), vb = fabs(2 * cos(M_PI * ub)); return (va > vb ? va : vb); }
int main(int argc, char **argv){
  int n = atoi(argv[1]); long N = atol(argv[2]); double q = atof(argv[3]);
  long M = 1; for (int i = 0; i < n; i++) M *= 3; long L = M * N; int K = 1 << n;
  double *gh = malloc(sizeof(double) * L);
  for (long i = 0; i < L; i++){ double a = (double)i / N, b = (double)(i + 1) / N, p = 1, P = 1;
    for (int s = 1; s <= n; s++){ P *= 3; p *= pow(cellmax(a, b, P) + 1e-12, q); } gh[i] = p; }
  long *D = malloc(sizeof(long) * K);
  for (int m = 0; m < K; m++){ long v = 0, p = 1; for (int i = 0; i < n; i++){ if (m >> i & 1) v += p; p *= 3; } D[m] = v; }
  long nmu = 0; long *mus = malloc(sizeof(long) * M);
  if (argc > 4 && argv[4][0] == '@'){ FILE *f = fopen(argv[4] + 1, "r"); long mu; while (fscanf(f, "%ld", &mu) == 1) mus[nmu++] = ((mu % M) + M) % M; fclose(f); }
  else for (long mu = 1; 2 * mu <= M; mu++) if (mu % 3) mus[nmu++] = mu;
  double *best = calloc(nmu, sizeof(double)); long *bestc = calloc(nmu, sizeof(long));
  #pragma omp parallel for schedule(dynamic, 4)
  for (long t = 0; t < nmu; t++){ long mu = mus[t]; long *sh = malloc(sizeof(long) * K);
    for (int m = 0; m < K; m++) sh[m] = ((mu * D[m]) % M) * N;
    double bm = 0; long bc = -1;
    for (long c = 0; c < L; c++){ double s = 0; for (int m = 0; m < K; m++){ long j = c - sh[m]; if (j < 0) j += L; s += gh[j]; }
      if (s > bm){ bm = s; bc = c; } }
    best[t] = bm; bestc[t] = bc; free(sh); }
  if (argc > 4 && argv[4][0] != '@'){ FILE *f = fopen(argv[4], "w"); for (long t = 0; t < nmu; t++) fprintf(f, "%ld %.10f\n", mus[t], best[t] * (1 + 1e-9)); fclose(f); }
  double B = 0; long am = -1, ac = -1; for (long t = 0; t < nmu; t++) if (best[t] > B){ B = best[t]; am = mus[t]; ac = bestc[t]; }
  B *= (1 + 1e-9);
  printf("n %d N %ld q %.4f T_upper %.10f T^(1/n) %.8f argmu %ld argcell %ld theta_in [%.6f,%.6f)\n", n, N, q, B, pow(B, 1.0 / n), am, ac, (double)ac / N, (double)(ac + 1) / N);
  /* top 8 mu */
  for (int r = 0; r < 8; r++){ double b = -1; long bt = -1; for (long t = 0; t < nmu; t++) if (best[t] > b){ b = best[t]; bt = t; }
    if (bt < 0) break; printf("  top%d mu %ld bound %.6f theta~%.4f\n", r + 1, mus[bt], best[bt], (double)bestc[bt] / N); best[bt] = -2; }
  return 0; }
