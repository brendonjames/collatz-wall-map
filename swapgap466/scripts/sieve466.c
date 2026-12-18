/* Build 466: exact short-sum sieve for swap-distance collisions on the slice (L, U) of the m x + 1 ring.
   Words: weight-U binary words of length L, N(w) = sum_j m^(U-j) 2^(k_j) (k_1 < ... < k_U).  |D| = |2^L - m^U|.
   Two words at swap distance d differ by moving r ones (indices j_1 < ... < j_r) by signed shifts t_i (sum |t_i| = d):
     Delta N = sum_i s_i (2^|t_i| - 1) m^(a_i) 2^(b_i),  a_i = U - j_i strictly decreasing, b_i = min(old, new) strictly increasing.
   gcd(D, 2m) = 1, so D | Delta N  <=>  D | the same sum with a_last = 0 and b_first = 0 (a pure shift of exponents).
   A structure (t_i, s_i, index gaps g_i = a_i - a_(i+1), position gaps h_i = b_(i+1) - b_i) is REALIZABLE as a pair of real
   words iff  for consecutive moved ones: g = 1 -> they keep their order in BOTH words; g >= 2 -> the g - 1 untouched ones fit
   strictly between (max position of the earlier one) and (min position of the later one) in both words  and
   (U - 1 - sum g) + (sum h) + |t_r| <= L - 1  (room for the untouched ones before and after).
   This program enumerates EVERY realizable structure with d <= DMAX and tests D | Delta N exactly (mod D, 128-bit).
   So the first d with a hit is the exact collision gap d_0, and no hit up to DMAX PROVES d_0 > DMAX.
   usage: sieve466 m L U DMAX     prints: d hits first_example(t,s,g,h lists) per d */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static u128 D; static int L, U, DMAX, m;
static u128 PM[128], P2[128], CT[16];
static u128 TERM[8][72][72];  /* (2^t - 1) m^a 2^b mod D, precomputed */
static long long hits[16]; static int have[16];
static int T[16], S[16], G[16], H[16]; static int ex[16][4][16]; static int exr[16];
static u128 mulmod(u128 a, u128 b) { /* a,b < D < 2^70 : split b */
  u128 r = 0; a %= D;
  while (b) { if (b & 1) { r += a; if (r >= D) r -= D; } a <<= 1; if (a >= D) a -= D; b >>= 1; }
  return r; }
/* build from the LAST moved one backwards: last one has a = 0, b = Bt (chosen); earlier ones have larger a, smaller b.
   cur: residue so far; dleft: shift budget left; a: current a of the most recently placed (earlier) one; b: its b;
   sg: sum of index gaps; depth: number of ones placed */
static int Bt;
static void rec(int dleft, int a, int b, int sg, int depth, u128 cur) {
  if (b == 0) {  /* this one is the first moved one: close the structure */
    if (dleft != 0) return;
    if (a > U - 1) return;
    int tl = T[0];  /* T[0] is the LAST one's shift (placed first) */
    if ((U - 1 - sg) + Bt + tl > L - 1) return;
    if (cur == 0) {
      int d = 0; for (int i = 0; i < depth; i++) d += T[i];
      hits[d]++;
      if (!have[d]) { have[d] = 1; exr[d] = depth; for (int i = 0; i < depth; i++) { ex[d][0][i] = T[i]; ex[d][1][i] = S[i]; ex[d][2][i] = G[i]; ex[d][3][i] = H[i]; } }
    }
    return;
  }
  if (dleft == 0) return;
  /* place an earlier one: shift t, sign s, index gap g >= 1, position gap h >= t + g, new b = b - h >= 0 */
  for (int t = 1; t <= dleft; t++)
    for (int g = 1; a + g <= U - 1; g++)
      for (int h = 1; h <= b; h++) {
        int na = a + g, nb = b - h;
        u128 v = TERM[t][na][nb];
        for (int s = 0; s < 2; s++) {
          /* positions: earlier one (this) at nb, later one at b; S = +1 moved right (k = b, k' = b + t), -1 moved left */
          int tl2 = T[depth - 1], sl = S[depth - 1];
          int ke = nb + (s ? t : 0), kpe = nb + (s ? 0 : t);
          int kl = b + (sl < 0 ? tl2 : 0), kpl = b + (sl < 0 ? 0 : tl2);
          if (g == 1) { if (!(ke < kl && kpe < kpl)) continue; }
          else { int mxe = ke > kpe ? ke : kpe, mnl = kl < kpl ? kl : kpl; if (mnl - mxe < g) continue; }
          T[depth] = t; S[depth] = s ? -1 : 1; G[depth] = g; H[depth] = h;
          u128 nc; if (s) nc = cur >= v ? cur - v : cur + D - v; else { nc = cur + v; if (nc >= D) nc -= D; }
          rec(dleft - t, na, nb, sg + g, depth + 1, nc);
        }
      }
}
int main(int argc, char **argv) {
  m = atoi(argv[1]); L = atoi(argv[2]); U = atoi(argv[3]); DMAX = atoi(argv[4]);
  u128 pL = (u128)1 << L, mU = 1; for (int i = 0; i < U; i++) mU *= m;
  D = pL > mU ? pL - mU : mU - pL;
  PM[0] = 1 % D; for (int i = 1; i < 128; i++) PM[i] = mulmod(PM[i - 1], m);
  P2[0] = 1 % D; for (int i = 1; i < 128; i++) P2[i] = mulmod(P2[i - 1], 2);
  for (int t = 1; t < 16; t++) CT[t] = (((u128)1 << t) - 1) % D;
  for (int t = 1; t < 8; t++) for (int a = 0; a < 72; a++) for (int b = 0; b < 72; b++) TERM[t][a][b] = mulmod(mulmod(CT[t], PM[a]), P2[b]);
  for (int d = 1; d <= DMAX; d++) {
    /* the last moved one: shift tl, sign +1 (global sign), a = 0, b = Bt; Bt = sum of position gaps */
    for (int tl = 1; tl <= d; tl++)
      for (Bt = 0; Bt <= L - 1 - tl; Bt++) {
        T[0] = tl; S[0] = 1; G[0] = 0; H[0] = 0;
        u128 c0 = mulmod(CT[tl], P2[Bt]);
        if (d == tl) {          /* exactly one moved one: needs Bt == 0 to be the first too */
          if (Bt == 0) rec(0, 0, 0, 0, 1, c0);
        } else rec(d - tl, 0, Bt, 0, 1, c0);
      }
    /* rec counts only structures whose total shift equals the d it was launched for */
  }
  unsigned long long Dl = (unsigned long long)(D % ((u128)1 << 63)); (void)Dl;
  printf("m %d L %d U %d DMAX %d\n", m, L, U, DMAX);
  int first = 0;
  for (int d = 1; d <= DMAX; d++) {
    printf("d %d hits %lld", d, hits[d]);
    if (have[d]) {
      printf(" example(last->first) t:"); for (int i = 0; i < exr[d]; i++) printf("%d,", ex[d][0][i]);
      printf(" s:"); for (int i = 0; i < exr[d]; i++) printf("%d,", ex[d][1][i]);
      printf(" g:"); for (int i = 0; i < exr[d]; i++) printf("%d,", ex[d][2][i]);
      printf(" h:"); for (int i = 0; i < exr[d]; i++) printf("%d,", ex[d][3][i]);
      if (!first) first = d;
    }
    printf("\n");
  }
  if (first) printf("GAP d0 = %d (exact)\n", first); else printf("GAP d0 > %d (proved)\n", DMAX);
  return 0;
}
