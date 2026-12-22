/* Build 557: top-octal carry digit q(w) of every cube corner, by weight, and top-switch coset ratios.
   usage: qhist557 MACHINE(0=B32,1=B32P) DMAX RCOSET_DMAX OUTPREFIX
   For d = 2..DMAX: enumerate all 2^(d-1) masks (Gray code), lifted sum mod 8^d (128-bit), w = low d-1 octal digits, q = top digit.
   Writes OUT_q.txt lines "d q S count" (w != 0, S = popcount(w-2)) and "d Z0 count" for w = 0.
   For d <= RCOSET_DMAX and r = 1..6: cosets = fixed low switches eps_0..eps_(d-2-r), free top r switches.
   Coset ratio at x = (4/7)^2 and (11/19)^2 (floats, MEASURED; witnesses are re-checked exactly in Python): max over cosets with no w = 0. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static int pop128(u128 v){ return __builtin_popcountll((unsigned long long)v) + __builtin_popcountll((unsigned long long)(v >> 64)); }
static u128 inv9(u128 mod){ /* inverse of 9 mod 2^k by lifting */ u128 x = 1; for (int i = 0; i < 8; i++) x = x * (2 - 9 * x); return x & (mod - 1); }
int main(int argc, char **argv){
  int mach = atoi(argv[1]), DMAX = atoi(argv[2]), RCD = atoi(argv[3]); char fn[512];
  sprintf(fn, "%s_q.txt", argv[4]); FILE *fq = fopen(fn, "w");
  sprintf(fn, "%s_coset.txt", argv[4]); FILE *fc = fopen(fn, "w");
  int psiLo[8], psiHi[8];
  for (int q = 0; q < 8; q++){ int c2 = mach ? (q + 3) & 7 : (q + 7) & 7; psiLo[q] = (q == 0 || c2 == 0); psiHi[q] = (q == 1 || c2 == 1); }
  for (int d = 2; d <= DMAX; d++){
    u128 Md = (u128)1 << (3 * d), M = (u128)1 << (3 * (d - 1)), mask = Md - 1;
    u128 i9 = inv9(Md), G[64]; u128 p = 1, ip = i9;
    for (int t = 0; t < d - 1; t++){ u128 g = (Md - ((p * ip) & mask)) & mask; if (mach) g = (Md - ((3 * g) & mask)) & mask; G[t] = g; p <<= 3; ip = (ip * i9) & mask; }
    static unsigned long long cnt[8][200]; memset(cnt, 0, sizeof cnt); unsigned long long z0 = 0;
    unsigned long long N = 1ULL << (d - 1); u128 s = 0; unsigned long long gray = 0;
    for (unsigned long long i = 0; i < N; i++){
      if (i){ int b = __builtin_ctzll(i); if (gray >> b & 1) s = (s + Md - G[b]) & mask; else s = (s + G[b]) & mask; gray ^= 1ULL << b; }
      u128 w = s & (M - 1); int q = (int)(s >> (3 * (d - 1)));
      if (w == 0) z0++; else cnt[q][pop128(w - 2)]++;
    }
    for (int q = 0; q < 8; q++) for (int S = 0; S < 200; S++) if (cnt[q][S]) fprintf(fq, "%d %d %d %llu\n", d, q, S, cnt[q][S]);
    fprintf(fq, "%d Z0 %llu\n", d, z0); fflush(fq);
    if (d <= RCD){
      double xs[2] = {16.0/49, 121.0/361};
      for (int r = 1; r <= 6 && r <= d - 2; r++){
        double best[2] = {-1, -1}; unsigned long long arg[2] = {0, 0}; int nlow = d - 1 - r; unsigned long long NL = 1ULL << nlow;
        u128 sl = 0; unsigned long long gl = 0;
        for (unsigned long long i = 0; i < NL; i++){
          if (i){ int b = __builtin_ctzll(i); if (gl >> b & 1) sl = (sl + Md - G[b]) & mask; else sl = (sl + G[b]) & mask; gl ^= 1ULL << b; }
          double num[2] = {0, 0}, den[2] = {0, 0}; int bad = 0;
          for (unsigned long long j = 0; j < (1ULL << r); j++){
            u128 v = sl; for (int k = 0; k < r; k++) if (j >> k & 1) v = (v + G[nlow + k]) & mask;
            u128 w = v & (M - 1); int q = (int)(v >> (3 * (d - 1)));
            if (w == 0){ bad = 1; break; }
            int S = pop128(w - 2);
            for (int a = 0; a < 2; a++){ double x = xs[a], ws = __builtin_pow(x, S); num[a] += ws * (psiLo[q] + x * psiHi[q]) / (1 + x); den[a] += ws; }
          }
          if (bad) continue;
          for (int a = 0; a < 2; a++){ double R = num[a] / den[a]; if (R > best[a]){ best[a] = R; arg[a] = gl; } }
        }
        fprintf(fc, "%d %d %.9f %llu %.9f %llu\n", d, r, best[0], arg[0], best[1], arg[1]); fflush(fc);
      }
    }
    fprintf(stderr, "d %d done\n", d);
  }
  return 0;
}
