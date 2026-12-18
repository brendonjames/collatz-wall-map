/* Build 451 E1: lens-prime hunt for the zero sector.  For a clock E, list every prime p < PMAX with ord_p(3) | E, ord_p(2) | E
   and v2(ord_p(3)) >= V (a 3-clock with a large 2-part).  Every such p is = 1 mod ord_p(3), so we scan p = k*d + 1 over the
   divisors d of E with v2(d) >= V and keep p whose exact 3-order is d.  usage: hunt451 PMAX V E1 [E2 ...] */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 pw(u64 b, u64 e, u64 m){ u64 r = 1 % m; b %= m; while (e){ if (e & 1) r = (u128)r*b % m; b = (u128)b*b % m; e >>= 1; } return r; }
static int isprime(u64 n){ if (n < 2) return 0; for (u64 q = 2; q < 50; q++) if (n % q == 0) return n == q;
  u64 d = n - 1; int s = 0; while (!(d & 1)){ d >>= 1; s++; }
  u64 A[7] = {2, 325, 9375, 28178, 450775, 9780504, 1795265022};
  for (int i = 0; i < 7; i++){ u64 a = A[i] % n; if (!a) continue; u64 x = pw(a, d, n); if (x == 1 || x == n - 1) continue; int ok = 0;
    for (int r = 1; r < s; r++){ x = (u128)x*x % n; if (x == n - 1){ ok = 1; break; } } if (!ok) return 0; } return 1; }
static u64 ordr(u64 g, u64 p, u64 E){ /* exact order of g mod p, given it divides E */
  u64 o = E; u64 f[32]; int nf = 0; u64 e = E; for (u64 q = 2; q*q <= e; q++) if (e % q == 0){ f[nf++] = q; while (e % q == 0) e /= q; } if (e > 1) f[nf++] = e;
  for (int i = 0; i < nf; i++) while (o % f[i] == 0 && pw(g, o / f[i], p) == 1) o /= f[i]; return o; }
int main(int argc, char **argv){
  u64 PMAX = strtoull(argv[1], 0, 10); int V = atoi(argv[2]);
  for (int ai = 3; ai < argc; ai++){
    u64 E = strtoull(argv[ai], 0, 10); printf("E %llu\n", E);
    for (u64 d = 1; d <= E; d++){ if (E % d) continue; if (__builtin_ctzll(d) < V) continue;
      for (u64 p = d + 1; p < PMAX; p += d){
        if (pw(3, d, p) != 1) continue; if (!isprime(p)) continue;
        if (pw(2, E, p) != 1) continue; if (ordr(3, p, E) != d) continue;
        printf("  p %llu ord3 %llu ord2 %llu\n", p, d, ordr(2, p, E)); fflush(stdout); } } }
  return 0; }
