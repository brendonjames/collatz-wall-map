/* Build 526: C meet-in-the-middle for one lifted split of the two-bit split sieve (the inner join of 454's run_split).
   Unknowns: t_j mod T for the k lifted slots.  Slot tables tab[j*T + t] = 3^(Y_j + L t) mod R (R = 2^K2 * key primes < 2^62).
   Find (t_0..t_{k-1}) with sum_j tab[j][t_j] == tgt (mod R), then check every verify prime p:
   sum_j vtab[v][j][t_j] == vtg[v] (mod p).
   Side A = slots 0..h-1 (h = k/2): all T^h sums, sorted, with a directory on the top DB bits of the sum.
   Side B = slots h..k-1: streamed (T^(k-h) combos), split over threads on the first B slot.
   first = 1: stop at the first fully verified tuple (a split is ALIVE or DEAD, as in 454).
   Returns the number of verified tuples found (>= 1 means ALIVE); sample[] gets one tuple. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
typedef struct { u64 s; uint64_t idx; } ent;
static int cmpent(const void *a, const void *b){ u64 x = ((const ent*)a)->s, y = ((const ent*)b)->s; return x < y ? -1 : x > y; }
static inline u64 addm(u64 a, u64 b, u64 R){ u64 s = a + b; return s >= R ? s - R : s; }
static inline u64 subm(u64 a, u64 b, u64 R){ return a >= b ? a - b : a + R - b; }
long mitm(int k, int T, u64 R, const u64 *tab, u64 tgt, int nv, const u64 *vmod, const u64 *vtab, const u64 *vtg, int first, int32_t *sample, int nth){
  if (k < 1 || k > 6) return -1;
  int h = k / 2; int kb = k - h;
  u64 NA = 1; for (int j = 0; j < h; j++) NA *= T;
  ent *A = malloc(sizeof(ent) * NA);
  for (u64 i = 0; i < NA; i++){ u64 s = 0, r = i; for (int j = 0; j < h; j++){ s = addm(s, tab[(u64)j * T + r % T], R); r /= T; } A[i].s = s; A[i].idx = i; }
  qsort(A, NA, sizeof(ent), cmpent);
  int DB = 1; while ((1ULL << DB) < NA * 2 && DB < 26) DB++;
  int bits = 64 - __builtin_clzll(R); int sh = bits > DB ? bits - DB : 0;
  uint32_t *dir = calloc(((u64)1 << DB) + 2, 4);   /* dir[b] = first index with (s >> sh) >= b */
  { u64 p = 0; for (u64 b = 0; b <= ((u64)1 << DB); b++){ while (p < NA && (A[p].s >> sh) < b) p++; dir[b] = (uint32_t)p; } }
  u64 NB1 = 1; for (int j = 1; j < kb; j++) NB1 *= T;   /* combos of B slots after the first */
  long found = 0; volatile int stop = 0;
  #pragma omp parallel for schedule(dynamic, 1) num_threads(nth) reduction(+:found)
  for (int t0 = 0; t0 < T; t0++){
    if (stop) continue;
    u64 base = tab[(u64)h * T + t0];
    for (u64 r = 0; r < NB1 && !stop; r++){
      u64 s = base, rr = r; int tb[6]; tb[0] = t0;
      for (int j = 1; j < kb; j++){ int t = rr % T; rr /= T; tb[j] = t; s = addm(s, tab[(u64)(h + j) * T + t], R); }
      u64 key = subm(tgt, s, R); u64 b = key >> sh;
      for (uint32_t q = dir[b]; q < dir[b + 1]; q++){ if (A[q].s != key) continue;
        int tt[6]; u64 ia = A[q].idx; for (int j = 0; j < h; j++){ tt[j] = ia % T; ia /= T; } for (int j = 0; j < kb; j++) tt[h + j] = tb[j];
        int ok = 1;
        for (int v = 0; v < nv && ok; v++){ u64 m = vmod[v], z = 0; for (int j = 0; j < k; j++) z = (z + vtab[((u64)v * k + j) * T + tt[j]]) % m; if (z != vtg[v]) ok = 0; }
        if (ok){ found++;
          #pragma omp critical
          { if (sample[0] < 0) for (int j = 0; j < k; j++) sample[j] = tt[j]; }
          if (first) stop = 1; } } } }
  free(A); free(dir); return found; }
