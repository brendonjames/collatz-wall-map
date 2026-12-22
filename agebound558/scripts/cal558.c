/* Build 558: (i) full-period calendar polynomials of the age-j mod-4 collision term D_j^(2), j = 1..JMAX;
   (ii) eta_j(h): the largest |sum_leaves rho^S i^(h z)| / sum_leaves rho^S over every start residue u mod 2^(3j+2) and every phase 9^e (uniform-in-start Fourier ratio).
   usage: cal558 MACHINE(0=B32,1=B32P) JMAX OUT
   Output lines: "CAL j e coef" (exponent e of rho), "ETA j h value u P" (rho = 4/7, float, MEASURED; argmax re-checked exactly in Python). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned long long u64;
static int mach;
static u64 stepm(u64 y, u64 mask){ u64 r = (y & 7) == 3 ? 9*y + 5 : (mach ? 9*y - 7 : 9*y + 9); return (r >> 3) & mask; }
int main(int argc, char **argv){
  mach = atoi(argv[1]); int JMAX = atoi(argv[2]); FILE *f = fopen(argv[3], "w");
  double rho = 4.0/7;
  for (int j = 1; j <= JMAX; j++){
    int n = 3*j + 2; u64 mod = 1ULL << n, mask = mod - 1;
    long long cal[64]; memset(cal, 0, sizeof cal);
    double best[3] = {0, 0, 0}; u64 bu[3] = {0}, bp[3] = {0};
    int L = 1 << j; u64 *z = malloc(sizeof(u64) * L); int *S = malloc(sizeof(int) * L);
    u64 P = 1; u64 nph = 1ULL << (3*j - 1);
    for (u64 e = 0; e < nph; e++, P = (P * 9) & mask){
      for (u64 u = 0; u < mod; u++){
        int cnt = 1; z[0] = u; S[0] = 0; u64 ph = P;
        for (int s = 0; s < j; s++){
          u64 mk = (1ULL << (n - 3*s)) - 1, mk2 = (1ULL << (n - 3*s - 3)) - 1;
          for (int i = cnt - 1; i >= 0; i--){
            u64 zz = z[i]; int c = (int)((3 - zz) & 3);
            u64 n0 = (zz + (u64)c * ph) & mk, n1 = (zz + (u64)(c + 4) * ph) & mk;
            z[2*i] = stepm(n0, mk2); z[2*i+1] = stepm(n1, mk2);
            int s0 = S[i]; S[2*i] = s0 + __builtin_popcount(c); S[2*i+1] = s0 + __builtin_popcount(c + 4);
          }
          cnt *= 2; ph = (ph * 9) & mask;
        }
        /* leaves: index i; child of the root = top bit of i (bit j-1) */
        int half = L / 2;
        for (int a = 0; a < half; a++){
          /* leaf ordering: after the doubling loop, leaf index bits: the FIRST step is the HIGHEST bit */
          for (int b = half; b < L; b++){ int r0 = z[a] & 3, r1 = z[b] & 3; cal[S[a] + S[b]] += (r0 == r1 ? 3 : -1); }
        }
        for (int h = 1; h <= 2; h++){
          double re = 0, im = 0, tot = 0;
          for (int a = 0; a < L; a++){ double w = pow(rho, S[a]); int k = (int)((h * (z[a] & 3)) & 3); tot += w;
            if (k == 0) re += w; else if (k == 1) im += w; else if (k == 2) re -= w; else im -= w; }
          double v = sqrt(re*re + im*im) / tot; if (v > best[h]){ best[h] = v; bu[h] = u; bp[h] = e; }
        }
      }
    }
    for (int e = 0; e < 64; e++) if (cal[e]) fprintf(f, "CAL %d %d %lld\n", j, e, cal[e]);
    fprintf(f, "CALDONE %d\n", j);
    for (int h = 1; h <= 2; h++) fprintf(f, "ETA %d %d %.9f %llu %llu\n", j, h, best[h], bu[h], bp[h]);
    fflush(f); free(z); free(S); fprintf(stderr, "j %d done\n", j);
  }
  return 0;
}
