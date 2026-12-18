/* Build 479: spatial statistics of F_K mod 2^(3K-1) on the relay y = 3 mod 8 -> (9y+E3)/8, y = 7 mod 8 -> (9y+E7)/8 (free iff y = 3 mod 4).
   Generates all 2^(K-1) class representatives r in [0, 2^(3K-1)) level by level (two children per class, exact u128), then for each K:
   sorted lower tail r_(1..16); minimum gap between distinct classes (linear, on the sorted reps; and circular mod 2^(3K-1)) with the
   branching level of the closest pair (largest l with r_a = r_b mod 2^(3l-1)); counts below 2^(2K+c), c = -2..4; the initial-run
   repulsion check r + e >= 8^a for classes whose word starts with a steps on one letter (e = that letter's offset).
   usage: fkspace479 E3 E7 KMAX                                                                                                     */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static long E3, E7;
static inline u128 step(u128 y){ return ((y & 7) == 3) ? (9*y + (u128)(__int128)E3) >> 3 : (9*y + (u128)(__int128)E7) >> 3; }
static inline int freelen(u128 y, int cap){ int k = 0; while (k < cap && (y & 3) == 3){ y = step(y); k++; } return k; }
static void pr(u128 x){ char b[50]; int i = 49; b[i] = 0; if (!x) b[--i] = '0'; while (x){ b[--i] = '0' + (int)(x % 10); x /= 10; } printf("%s", b + i); }
static int cmp(const void *a, const void *b){ u128 x = *(const u128*)a, y = *(const u128*)b; return x < y ? -1 : x > y; }
int main(int argc, char **argv){
  E3 = atol(argv[1]); E7 = atol(argv[2]); int KMAX = atoi(argv[3]);
  size_t cap = (size_t)1 << (KMAX - 1); u128 *cur = malloc(sizeof(u128) * cap), *nxt = malloc(sizeof(u128) * cap), *srt = malloc(sizeof(u128) * cap);
  size_t n = 1; cur[0] = 3;
  for (int K = 1; K <= KMAX; K++){
    if (K > 1){ size_t nn = 0; u128 mod = (u128)1 << (3*(K-1) - 1);
      for (size_t i = 0; i < n; i++) for (int a = 0; a < 8; a++){ u128 y = cur[i] + (u128)a*mod; if (freelen(y, K) == K) nxt[nn++] = y; }
      u128 *t = cur; cur = nxt; nxt = t; n = nn; }
    if (K < 2) continue;
    memcpy(srt, cur, sizeof(u128) * n); qsort(srt, n, sizeof(u128), cmp);
    u128 M = (u128)1 << (3*K - 1);
    u128 mg = M; size_t ia = 0; for (size_t i = 0; i + 1 < n; i++){ u128 g = srt[i+1] - srt[i]; if (g < mg){ mg = g; ia = i; } }
    u128 wrap = srt[0] + M - srt[n-1]; u128 cg = wrap < mg ? wrap : mg;
    int bl = 0; for (int l = 1; l <= K; l++){ u128 m = ((u128)1 << (3*l - 1)) - 1; if ((srt[ia] & m) == (srt[ia+1] & m)) bl = l; }
    printf("K %d n %zu tail", K, n); for (int i = 0; i < 16 && i < (int)n; i++){ printf(" "); pr(srt[i]); }
    printf(" mingap "); pr(mg); printf(" circgap "); pr(cg); printf(" pair "); pr(srt[ia]); printf(" "); pr(srt[ia+1]); printf(" branchlevel %d", bl);
    /* the 8 smallest gaps (sorted), and the smallest gap with both ends below M - 2^(K+2) (away from the shadows of the integer ghosts -5, -9) */
    { u128 g8[8]; size_t i8[8]; int ng = 0;
      for (size_t i = 0; i + 1 < n; i++){ u128 g = srt[i+1] - srt[i]; int pos = ng < 8 ? ng : 8;
        if (ng < 8 || g < g8[7]){ int j = ng < 8 ? ng : 7; while (j > 0 && g8[j-1] > g){ g8[j] = g8[j-1]; i8[j] = i8[j-1]; j--; } g8[j] = g; i8[j] = i; if (ng < 8) ng++; } (void)pos; }
      printf(" gaps8"); for (int q = 0; q < ng; q++){ int b = 0; for (int l = 1; l <= K; l++){ u128 m = ((u128)1 << (3*l - 1)) - 1; if ((srt[i8[q]] & m) == (srt[i8[q]+1] & m)) b = l; }
        printf(" "); pr(g8[q]); printf("@%d", b); }
      u128 lim = M - ((u128)1 << (K + 2)); u128 bg = M; size_t ib = 0;
      for (size_t i = 0; i + 1 < n; i++) if (srt[i+1] < lim){ u128 g = srt[i+1] - srt[i]; if (g < bg){ bg = g; ib = i; } }
      int b = 0; for (int l = 1; l <= K; l++){ u128 m = ((u128)1 << (3*l - 1)) - 1; if ((srt[ib] & m) == (srt[ib+1] & m)) b = l; }
      printf(" bulkgap "); pr(bg); printf("@%d", b); }
    printf(" below"); for (int c = -2; c <= 4; c++){ int e = 2*K + c; size_t cnt = 0; if (e >= 0 && e < 127){ u128 X = (u128)1 << e; while (cnt < n && srt[cnt] < X) cnt++; } printf(" %zu", cnt); }
    /* initial-run repulsion: a = length of the first run (on the first letter), need r + e_first = 0 mod 8^a and r + e_first >= 8^a */
    long worst_ok = 1; double tight = 1e300; int amax = 0;
    for (size_t i = 0; i < n; i++){ u128 y = cur[i]; int first = ((y & 7) == 7); int a = 0; u128 t = y;
      while (a < K - 1 && (((t & 7) == 7) == first) && (t & 3) == 3){ a++; t = step(t); }
      long e = first ? E7 : E3; u128 v = y + (u128)(__int128)e; u128 p8 = (u128)1 << (3*a);
      if (!(v % p8 == 0 && v >= p8)) worst_ok = 0;
      double r = (double)v / (double)p8; if (r < tight){ tight = r; } if (a > amax) amax = a; }
    printf(" initrun_ok %ld initrun_maxa %d initrun_min_ratio %.6f\n", worst_ok, amax, tight); fflush(stdout); }
  return 0; }
