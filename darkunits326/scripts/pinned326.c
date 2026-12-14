/* Build 326 P0.1: Route B (s = 3k-1) pools, exact max over all units alpha mod N = 3^(2k-1).
   H_a(v) = |Q_a(v)| * |G_k(v)|,  Q_a(v) = sum_{B0 in D_(k-1)} e((v B0 - c a v^2 B0^2)/N),  c = 3^k * 2^-1 mod N,  a = alpha^-1 mod 3^(k-1),
   G_k(v) = prod_{t=1..k} (1 + e(v/3^t)).   v_A = alpha * A^-1 mod N.
   Pools:  Cantor  C_k = {1 + sum_{i=1}^{k-1} eps_i 3^i}  (2^(k-1) integers),
           pinned  P_k = {1 <= A < 3^k, 3 does not divide A}  (2*3^(k-1) integers),
           all     U   = all units v mod N  (Build 314).
   Output per k: tri = max_alpha sum_{A in C_k} H / 2^(3k-2);
                 Hoelder over C_k exactly, over P_k (pinned), over U (all) for r in RS:  (2^(k-1))^(1-1/r) (sum H^r)^(1/r) / 2^(3k-2);
                 Z2_pinned = max_alpha sum_{A in P_k} H^2 (and / 12^k, / 16^k);  L2Q = max_alpha mean_{P_k} |Q|^2 / 2^(k-1);
                 argmax alphas.   usage: pinned326 k [a_lo a_hi]  (a-range for parallel chunks; prints raw maxima as JSON-ish lines) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NR 7
static const double RS[NR] = {2.0, 2.5, 2.8, 3.0, 4.0, 6.0, 1e9};
static long long ipow(long long b, int e){ long long r = 1; while (e--) r *= b; return r; }
static long long inv_mod(long long a, long long m){ long long g = m, x = 0, x1 = 1, aa = a % m; if (aa < 0) aa += m;
  long long b = aa; while (b){ long long q = g / b, t = g - q * b; g = b; b = t; t = x - q * x1; x = x1; x1 = t; } x %= m; if (x < 0) x += m; return x; }
static long long mulmod(long long a, long long b, long long m){ return (long long)((__int128)a * b % m); }
int main(int argc, char **argv){
  int k = atoi(argv[1]);
  long long N = ipow(3, 2*k-1), q1 = ipow(3, k-1), P3k = ipow(3, k);
  long long alo = argc > 2 ? atoll(argv[2]) : 0, ahi = argc > 3 ? atoll(argv[3]) : q1;
  double *cs = malloc(sizeof(double) * N), *sn = malloc(sizeof(double) * N);
  for (long long x = 0; x < N; x++){ double th = 2 * M_PI * (double)x / (double)N; cs[x] = cos(th); sn[x] = sin(th); }
  float *Gabs = malloc(sizeof(float) * N);
  for (long long v = 0; v < N; v++){ double re = 1, im = 0; long long pt = 1;
    for (int t = 1; t <= k; t++){ pt *= 3; long long idx = mulmod(v % pt, N / pt, N); double fr = 1 + cs[idx], fi = sn[idx];
      double nr = re * fr - im * fi, ni = re * fi + im * fr; re = nr; im = ni; }
    Gabs[v] = (float)sqrt(re * re + im * im); }
  int nB0 = 1 << (k-1); long long *B0 = malloc(sizeof(long long) * nB0), *B0sq = malloc(sizeof(long long) * nB0);
  for (int m = 0; m < nB0; m++){ long long b = 0, p = 1; for (int i = 0; i < k-1; i++){ if (m >> i & 1) b += p; p *= 3; } B0[m] = b; B0sq[m] = mulmod(b, b, N); }
  int nC = 1 << (k-1); long long *Cinv = malloc(sizeof(long long) * nC);
  for (int m = 0; m < nC; m++){ long long A = 1, p = 3; for (int i = 0; i < k-1; i++){ if (m >> i & 1) A += p; p *= 3; } Cinv[m] = inv_mod(A, N); }
  long long nP = 2 * ipow(3, k-1); long long *Pinv = malloc(sizeof(long long) * nP); long long np = 0;
  for (long long A = 1; A < P3k; A++) if (A % 3) Pinv[np++] = inv_mod(A, N);
  long long c = mulmod(P3k % N, inv_mod(2, N), N);
  float *H = malloc(sizeof(float) * N), *Qa = malloc(sizeof(float) * N);
  double best_tri = 0, best_C[NR] = {0}, best_P[NR] = {0}, best_U[NR] = {0}, best_Z2 = 0, best_L2Q = 0, best_mu = 0;
  long long arg_tri = -1, arg_Z2 = -1, arg_P28 = -1, arg_mu = -1;
  for (long long a = alo; a < ahi; a++){
    if (a % 3 == 0 && k > 1) continue;
    long long ca = mulmod(c, a, N);
    for (long long v = 0; v < N; v++){ H[v] = 0; Qa[v] = 0; if (v % 3 == 0) continue;
      long long v2 = mulmod(v, v, N); double re = 0, im = 0;
      for (int m = 0; m < nB0; m++){ long long ph = (mulmod(v, B0[m], N) - mulmod(ca, mulmod(v2, B0sq[m], N), N)) % N; if (ph < 0) ph += N; re += cs[ph]; im += sn[ph]; }
      double q = sqrt(re * re + im * im); Qa[v] = (float)q; H[v] = (float)(q * Gabs[v]);
      double mu = H[v] / pow(2.0, 2*k-1); if (mu > best_mu){ best_mu = mu; arg_mu = v; } }
    for (int ri = 0; ri < NR; ri++){ double r = RS[ri], s = 0, mx = 0;
      for (long long v = 0; v < N; v++) if (v % 3){ if (r > 1e8){ if (H[v] > mx) mx = H[v]; } else s += pow(H[v], r); }
      double val = r > 1e8 ? pow(2.0, k-1) * mx / pow(2.0, 3*k-2) : pow(2.0, (k-1) * (1 - 1/r)) * pow(s, 1/r) / pow(2.0, 3*k-2);
      if (val > best_U[ri]) best_U[ri] = val; }
    /* alphas with alpha^-1 = a mod 3^(k-1):  alpha = ainv + 3^(k-1) t,  t in [0, 3^k) */
    long long ainv = k > 1 ? inv_mod(a, q1) : 1;
    for (long long t = 0; t < (k > 1 ? P3k : N); t++){
      long long al = (ainv + q1 * t) % N; if (al % 3 == 0) continue;
      double tri = 0, sC[NR] = {0}, mC[NR] = {0}, sP[NR] = {0}, mP = 0, z2 = 0, l2 = 0;
      for (int m = 0; m < nC; m++){ double h = H[mulmod(al, Cinv[m], N)]; tri += h;
        for (int ri = 0; ri < NR; ri++){ if (RS[ri] > 1e8){ if (h > mC[ri]) mC[ri] = h; } else sC[ri] += pow(h, RS[ri]); } }
      for (long long i = 0; i < nP; i++){ long long vv = mulmod(al, Pinv[i], N); double h = H[vv]; double q = Qa[vv];
        z2 += h * h; l2 += q * q; if (h > mP) mP = h;
        for (int ri = 0; ri < NR - 1; ri++) sP[ri] += (ri == 0 ? h * h : pow(h, RS[ri])); }
      tri /= pow(2.0, 3*k-2); if (tri > best_tri){ best_tri = tri; arg_tri = al; }
      for (int ri = 0; ri < NR; ri++){ double r = RS[ri];
        double vc = r > 1e8 ? pow(2.0, k-1) * mC[ri] / pow(2.0, 3*k-2) : pow(2.0, (k-1) * (1 - 1/r)) * pow(sC[ri], 1/r) / pow(2.0, 3*k-2);
        double vp = r > 1e8 ? pow(2.0, k-1) * mP / pow(2.0, 3*k-2) : pow(2.0, (k-1) * (1 - 1/r)) * pow(sP[ri], 1/r) / pow(2.0, 3*k-2);
        if (vc > best_C[ri]) best_C[ri] = vc; if (vp > best_P[ri]){ best_P[ri] = vp; if (ri == 2) arg_P28 = al; } }
      if (z2 > best_Z2){ best_Z2 = z2; arg_Z2 = al; }
      l2 = l2 / nP / pow(2.0, k-1); if (l2 > best_L2Q) best_L2Q = l2; }
  }
  printf("k %d alo %lld ahi %lld\n", k, alo, ahi);
  printf("tri %.10f arg %lld\nmu %.10f argv %lld\nZ2 %.6f arg %lld\nL2Q %.10f\n", best_tri, arg_tri, best_mu, arg_mu, best_Z2, arg_Z2, best_L2Q);
  for (int ri = 0; ri < NR; ri++) printf("r %g C %.10f P %.10f U %.10f\n", RS[ri], best_C[ri], best_P[ri], best_U[ri]);
  printf("argP28 %lld\n", arg_P28);
  return 0; }
