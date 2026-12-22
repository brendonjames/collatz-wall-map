/* Build 556: d-uniform k-step shell profiles of the pre-seam digit tree.
   For machine M (B32 or B32P), block length k and shell cap R (k + R <= 5), with n = 3(k+R) - 1:
   every ancestor residue u mod 2^n and every phase h = 9^d mod 2^n (d = 0 .. 2^(n-3) - 1, the whole phase cycle, so the result holds at EVERY depth)
   gives an ancestor shell s = min(freerun(u), R) and a k-step profile: the 2^k leaves of the subtree (digits t = c, c+4 at each level, phase h 9^i at level i),
   each recorded as (popcount sum of its k digits, leaf shell min(freerun(leaf), R)). Leaves are exact mod 2^(n - 3k) = 2^(3R - 1), enough to read a free run up to R.
   Output: one line per distinct (s, profile): "s count  S0:r0 S1:r1 ..." with leaves sorted.  usage: shells556 MACHINE k R */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int mach, K, R, n; static u64 MSK;
static inline u64 st(u64 y){ if ((y & 7) == 3) return (9*y + 5) >> 3; return mach == 0 ? (9*y + 9) >> 3 : (9*y - 7) >> 3; }
static int frr(u64 y, int bits){ int k = 0; while (k < R && bits >= 2 && (y & 3) == 3){ y = st(y & ((1ULL << bits) - 1)); bits -= 3; k++; } return k; }
static int nl; static int lp[64], ls[64];
static void sub(u64 u, u64 h, int kk, int bits, int S){
  if (kk == 0){ lp[nl] = S; ls[nl] = frr(u, bits); nl++; return; }
  u64 m = (1ULL << bits) - 1; u &= m; h &= m; int c = (int)((3 - (u & 3)) & 3);
  for (int t = c; t < 8; t += 4) sub(st((u + (u64)t*h) & m), h*9, kk - 1, bits - 3, S + __builtin_popcount(t)); }
typedef struct { int s; int key[64]; long long cnt; } Ent;
static Ent *tab; static int ntab, cap;
#define HS (1u << 22)
static int *hidx;
static int cmpint(const void *a, const void *b){ return *(int*)a - *(int*)b; }
int main(int argc, char **argv){
  mach = strcmp(argv[1], "B32") ? 1 : 0; K = atoi(argv[2]); R = atoi(argv[3]); n = 3*(K + R) - 1; MSK = (1ULL << n) - 1;
  if (K + R > 5 || K < 1 || R < 1) return 1;
  int L = 1 << K; cap = 1 << 16; tab = malloc(sizeof(Ent) * cap); ntab = 0; hidx = malloc(sizeof(int) * HS); memset(hidx, 0xff, sizeof(int) * HS);
  u64 nph = 1ULL << (n - 3); u64 h = 1;
  for (u64 d = 0; d < nph; d++, h = (h*9) & MSK){
    for (u64 u = 0; u <= MSK; u++){
      int s = frr(u, n); nl = 0; sub(u, h, K, n, 0);
      int key[64]; for (int i = 0; i < L; i++) key[i] = lp[i]*16 + ls[i];
      qsort(key, L, sizeof(int), cmpint);
      u64 hv = 1469598103934665603ULL ^ (u64)s; for (int i = 0; i < L; i++){ hv ^= (u64)key[i]; hv *= 1099511628211ULL; }
      u64 slot = hv & (HS - 1); int f;
      while (1){ f = hidx[slot]; if (f < 0) break; if (tab[f].s == s && !memcmp(tab[f].key, key, L*sizeof(int))) break; slot = (slot + 1) & (HS - 1); }
      if (f < 0){ if (ntab == cap){ cap *= 2; tab = realloc(tab, sizeof(Ent)*cap); } f = ntab++; tab[f].s = s; memcpy(tab[f].key, key, L*sizeof(int)); tab[f].cnt = 0; hidx[slot] = f; if (ntab > HS/2){ fprintf(stderr, "hash full\n"); return 2; } }
      tab[f].cnt++; } }
  for (int i = 0; i < ntab; i++){ printf("%d %lld ", tab[i].s, tab[i].cnt); for (int j = 0; j < L; j++) printf(" %d:%d", tab[i].key[j] >> 4, tab[i].key[j] & 15); printf("\n"); }
  fprintf(stderr, "%s k %d R %d n %d phases %llu profiles %d\n", argv[1], K, R, n, nph, ntab); return 0; }
