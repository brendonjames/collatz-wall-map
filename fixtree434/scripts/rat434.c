/* P0b: exhaustive search for rational self-encoding fixed points of the mx+1 chart.
   A rational fixed point has an eventually periodic word v w^inf (preperiod a = |v|, period p = |w|), and equals the 2-adic number
   with those bits: Q = r / s, s = 2^p - 1, r = int(v) (2^p - 1) - 2^a int(w).  Q is fixed iff its first a + p parities spell v w
   and T^(a+p)(Q) = T^a(Q) (then the word repeats forever).  T on numerators over the fixed odd denominator s:
   parity = r mod 2;  r -> (m r + s)/2 (odd), r/2 (even).  Exact in __int128 (|r| < 2^126 checked).
   usage: rat434 m LMAX    prints every fixed point found (as r/s reduced) with its minimal (a, p). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef __int128 i128;
static i128 gcd(i128 a, i128 b){ if (a < 0) a = -a; if (b < 0) b = -b; while (b){ i128 t = a % b; a = b; b = t; } return a; }
static void pr(i128 v){ char b[64]; int n = 0; int neg = v < 0; if (neg) v = -v; do { b[n++] = '0' + (int)(v % 10); v /= 10; } while (v); if (neg) putchar('-'); while (n) putchar(b[--n]); }
#define MAXF 4096
static i128 fr[MAXF], fs[MAXF]; static int fa[MAXF], fp[MAXF], nf = 0;
int main(int c, char **v){
  int m = atoi(v[1]), LMAX = atoi(v[2]); long long tested = 0; int ovf = 0;
  for (int L = 1; L <= LMAX; L++) for (int p = 1; p <= L; p++){
    int a = L - p; i128 s = ((i128)1 << p) - 1;
    for (long long vv = 0; vv < (1LL << a); vv++) for (long long ww = 0; ww < (1LL << p); ww++){
      i128 r = (i128)vv * s - ((i128)ww << a); tested++;
      i128 y = r, ya = 0; int ok = 1;
      for (int t = 0; t < a + p; t++){
        int bit = t < a ? (int)((vv >> t) & 1) : (int)((ww >> (t - a)) & 1);
        int par = (int)(y & 1); if (par < 0) par = -par;
        if (par != bit){ ok = 0; break; }
        if (t == a) ya = y;
        if (par){ if (y > ((i128)1 << 120) / m || y < -(((i128)1 << 120) / m)){ ovf = 1; ok = 0; break; } y = (m * y + s) / 2; } else y = y / 2;
      }
      if (!ok) continue;
      if (a == 0) ya = r;
      if (y != ya) continue;
      i128 g = gcd(r, s); i128 rr = r / g, ss = s / g; int dup = 0;
      for (int i = 0; i < nf; i++) if (fr[i] == rr && fs[i] == ss){ dup = 1; break; }
      if (!dup && nf < MAXF){ fr[nf] = rr; fs[nf] = ss; fa[nf] = a; fp[nf] = p; nf++; }
    } }
  printf("m %d  words with a + p <= %d tested: %lld  distinct rational fixed points: %d%s\n", m, LMAX, tested, nf, ovf ? "  (some overflow-guarded skips)" : "");
  for (int i = 0; i < nf; i++){ printf("  "); pr(fr[i]); printf("/"); pr(fs[i]); printf("   (a=%d, p=%d)\n", fa[i], fp[i]); }
  return 0; }
