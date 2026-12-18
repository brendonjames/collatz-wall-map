/* Build 514: (1) the k-step mass floor G_k(x) = min over residues u mod 2^(3k-1) and phases h = P^d of M_k(u, h; x)
   (2) the worst-ancestor k-step paid-injection ratio
         R_k(r) = max_{u, h} [ sum over k-step paths whose LAST digit is paid and whose end image is in F_r  of x^cost ]
                           / [ x * 4^(-r) * M_(k-1)(u, h; x) ]
   computed exactly on residues u mod 2^(3(k+r)-1) (all of them) and every phase class.
   Machines as multistepneff509/common509.h (B32, B32P, B52).
   usage: inj514 floor MACH x KMAX         |   inj514 inj MACH x K R NPHASE                                            */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#include "common509.h"
static double X;
static double mass(u64 u, u64 h, int k, int n){   /* M_k(u,h;x) with residues mod 2^n, n >= 3k-1 */
  if (k == 0) return 1.0;
  u64 msk = (n >= 64) ? ~0ULL : ((1ULL << n) - 1);
  int c = (int)((3 - (int)(u & 3)) & 3); double s = 0;
  for (int t = c; t < 8; t += 4) s += pow(X, __builtin_popcount(t)) * mass(step64((u + (u64)t*h) & msk), h*PP, k - 1, n - 3);
  return s; }
static int R; 
static double inj(u64 u, u64 h, int k, int n, int paid){ /* weighted count of k-step ends in F_R reached by a paid last digit */
  if (k == 0){ if (!paid) return 0; u64 msk = (1ULL << n) - 1; return fr64(u & msk, R) >= R ? 1.0 : 0.0; }
  u64 msk = (1ULL << n) - 1; int c = (int)((3 - (int)(u & 3)) & 3); double s = 0;
  for (int t = c; t < 8; t += 4) s += pow(X, __builtin_popcount(t)) * inj(step64((u + (u64)t*h) & msk), h*PP, k - 1, n - 3, t != 0);
  return s; }
int main(int argc, char **argv){
  setmach(argv[2]); X = atof(argv[3]);
  if (!strcmp(argv[1], "floor")){
    int KM = atoi(argv[4]);
    for (int k = 1; k <= KM; k++){
      int n = 3*k - 1; u64 N = 1ULL << n; u64 msk = N - 1;
      /* phases: P^d mod 2^n; the orbit has length <= 2^(n-2); enumerate distinct ones */
      u64 *ph = malloc(sizeof(u64) << (n > 20 ? 20 : n)); int np = 0; u64 h = 1;
      do { ph[np++] = h; h = (h * PP) & msk; } while (h != 1 && np < (1 << 20));
      int npu = np > 4096 ? 4096 : np;   /* cap phases for large k (recorded) */
      double gmin = 1e300, gmean = 0; u64 au = 0, ah = 0;
      #pragma omp parallel
      { double lmin = 1e300, lsum = 0; u64 lu = 0, lh = 0;
        #pragma omp for schedule(dynamic, 1)
        for (int p = 0; p < npu; p++){ u64 hh = ph[(u64)p * np / npu];
          for (u64 u = 0; u < N; u++){ double m = mass(u, hh, k, n); lsum += m; if (m < lmin){ lmin = m; lu = u; lh = hh; } } }
        #pragma omp critical
        { gmean += lsum; if (lmin < gmin){ gmin = lmin; au = lu; ah = lh; } } }
      gmean /= (double)N * npu;
      printf("FLOOR %s x %.6f k %d phases %d/%d min %.10g (u %llu h %llu) mean %.10g gamma_k %.6f\n", argv[2], X, k, npu, np, gmin, au, ah, gmean, pow(gmin, 1.0/k));
      fflush(stdout); free(ph); }
    return 0; }
  int k = atoi(argv[4]); R = atoi(argv[5]); int NP = atoi(argv[6]);
  int n = 3*(k + R) - 1; u64 N = 1ULL << n; u64 msk = N - 1;
  double best = 0, mean = 0, wsum = 0; u64 bu = 0; int bd = 0; double hitfrac = 0;
  #pragma omp parallel
  { double lb = 0, ls = 0, lw = 0; u64 lu = 0; int ld = 0;
    #pragma omp for schedule(dynamic, 1)
    for (int d = 0; d < NP; d++){ u64 h = 1; for (int i = 0; i < d; i++) h = (h * PP) & msk;
      for (u64 u = 0; u < N; u++){ double a = inj(u, h, k, n, 0); double b = X * pow(4.0, -R) * mass(u, h, k - 1, n);
        double q = a / b; ls += a; lw += b; if (q > lb){ lb = q; lu = u; ld = d; } } }
    #pragma omp critical
    { mean += ls; wsum += lw; if (lb > best){ best = lb; bu = lu; bd = ld; } } }
  printf("INJ %s x %.6f k %d r %d residues 2^%d phases %d  max ratio %.6g (u %llu, d %d)  average ratio %.6g  4^r = %.0f\n", argv[2], X, k, R, n, NP, best, bu, bd, mean / wsum, pow(4.0, R));
  return 0; }
