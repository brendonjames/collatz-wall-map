/* Build 508: sorted-window join (top-bit meet-in-the-middle) for the projected hypercube
   F_K = { (r0 + sum_{t=0}^{K-2} eps_t D_t) mod 2^n },  n = 3K-1.
   Input on stdin:  K Hh Bexp  then r0 and D_0..D_{K-2} as three 64-bit hex limbs each (low limb first).
   Switches t < L = K-1-Hh are the low half (streamed, Gray code, 4 threads); t >= L the high half (stored, sorted by top-64-bit key).
   For every low sum a, every high sum b with (a + b) mod 2^n < 2^Bexp lies in the b-interval [T, T + 2^Bexp - 1] mod 2^n, T = -a mod 2^n.
   key(x) = floor(x / 2^s), s = max(0, n-64), is monotone, so scanning the key interval is exhaustive; every candidate is re-checked exactly
   in 192-bit limbs. Output: every corner r < 2^Bexp with its full switch mask (hex), and counters. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128; typedef uint32_t u32;
typedef struct { u64 w[3]; } N3;
static int n, K, Hh, L, Bexp, s; static N3 MASK, R0, D[70];
static inline N3 add(N3 a, N3 b){ N3 r; u128 c = 0; for (int i = 0; i < 3; i++){ c += (u128)a.w[i] + b.w[i]; r.w[i] = (u64)c; c >>= 64; }
  for (int i = 0; i < 3; i++) r.w[i] &= MASK.w[i]; return r; }
static inline N3 sub(N3 a, N3 b){ N3 r; u64 br = 0; for (int i = 0; i < 3; i++){ u128 x = (u128)a.w[i] - b.w[i] - br; r.w[i] = (u64)x; br = (x >> 64) ? 1 : 0; }
  for (int i = 0; i < 3; i++) r.w[i] &= MASK.w[i]; return r; }
static inline int lt(N3 a, N3 b){ for (int i = 2; i >= 0; i--){ if (a.w[i] != b.w[i]) return a.w[i] < b.w[i]; } return 0; }
static inline u64 key(N3 x){ /* floor(x / 2^s), s = n - 64 >= 0 or 0 */
  if (s == 0) return x.w[0];
  int q = s / 64, rr = s % 64; u64 lo = x.w[q], hi = (q + 1 < 3) ? x.w[q+1] : 0;
  return rr ? (lo >> rr) | (hi << (64 - rr)) : lo; }
static N3 pow2(int e){ N3 r = {{0,0,0}}; r.w[e/64] = 1ULL << (e % 64); return r; }
static u64 *KEY; static u32 *IDX; static u32 *BUCK; static int BB = 24;
static N3 highsum(u32 m){ N3 x = {{0,0,0}}; for (int j = 0; j < Hh; j++) if (m >> j & 1) x = add(x, D[L + j]); return x; }
typedef struct { N3 r; u64 lowm; u32 him; } Hit;
static Hit *hits; static long nhits = 0, maxhits = 1 << 20; static u64 ncand = 0;
static void radix(u64 *k, u32 *ix, size_t N){
  u64 *k2 = malloc(N * 8); u32 *i2 = malloc(N * 4); size_t cnt[65536];
  for (int pass = 0; pass < 4; pass++){
    int sh = 16 * pass; memset(cnt, 0, sizeof cnt);
    for (size_t i = 0; i < N; i++) cnt[(k[i] >> sh) & 65535]++;
    size_t acc = 0; for (int b = 0; b < 65536; b++){ size_t c = cnt[b]; cnt[b] = acc; acc += c; }
    for (size_t i = 0; i < N; i++){ size_t p = cnt[(k[i] >> sh) & 65535]++; k2[p] = k[i]; i2[p] = ix[i]; }
    memcpy(k, k2, N * 8); memcpy(ix, i2, N * 4); }
  free(k2); free(i2); }
static inline size_t lower(u64 kk, size_t N){ /* first index with KEY >= kk */
  u64 b = kk >> (64 - BB); size_t lo = BUCK[b], hi = BUCK[b + 1];
  while (lo < hi){ size_t mid = (lo + hi) >> 1; if (KEY[mid] < kk) lo = mid + 1; else hi = mid; } return lo; }
static void scan(N3 a, u64 lowm, u64 klo, u64 khi, size_t N, N3 Bnd, u64 *cc){
  for (size_t i = lower(klo, N); i < N && KEY[i] <= khi; i++){
    (*cc)++;
    N3 b = highsum(IDX[i]); N3 r = add(a, b);
    if (lt(r, Bnd)){
      #pragma omp critical
      { if (nhits < maxhits){ hits[nhits].r = r; hits[nhits].lowm = lowm; hits[nhits].him = IDX[i]; nhits++; } } } } }
int main(void){
  if (scanf("%d %d %d", &K, &Hh, &Bexp) != 3) return 1;
  n = 3*K - 1; L = K - 1 - Hh; s = n > 64 ? n - 64 : 0;
  for (int i = 0; i < 3; i++){ int lo = 64*i; MASK.w[i] = (n >= lo + 64) ? ~0ULL : (n <= lo ? 0 : ((1ULL << (n - lo)) - 1)); }
  for (int i = 0; i < 3; i++) scanf("%llx", &R0.w[i]);
  for (int t = 0; t < K - 1; t++) for (int i = 0; i < 3; i++) scanf("%llx", &D[t].w[i]);
  double t0 = omp_get_wtime();
  size_t N = (size_t)1 << Hh; KEY = malloc(N * 8); IDX = malloc(N * 4); hits = malloc(sizeof(Hit) * maxhits);
  /* high list via Gray code in 64 chunks */
  #pragma omp parallel for schedule(dynamic,1)
  for (int ch = 0; ch < 64; ch++){
    int cb = Hh >= 6 ? 6 : Hh; size_t per = N >> cb; if (ch >= (1 << cb)) continue;
    u32 base = (u32)ch << (Hh - cb); N3 x = highsum(base);
    for (size_t g = 0; g < per; g++){
      u32 gray = (u32)(g ^ (g >> 1)); u32 m = base | gray;
      if (g){ u32 prev = (u32)((g-1) ^ ((g-1) >> 1)); int j = __builtin_ctz(gray ^ prev); x = (gray >> j & 1) ? add(x, D[L + j]) : sub(x, D[L + j]); }
      KEY[base + g] = key(x); IDX[base + g] = m; } }
  radix(KEY, IDX, N);
  BUCK = malloc(sizeof(u32) * (((size_t)1 << BB) + 1));
  { size_t p = 0; for (u64 b = 0; b <= ((u64)1 << BB); b++){ while (p < N && (KEY[p] >> (64 - BB)) < b) p++; BUCK[b] = (u32)p; } }
  double t1 = omp_get_wtime();
  N3 Bnd = pow2(Bexp); N3 Bm1 = sub(Bnd, pow2(0)); N3 MaxV = MASK; u64 Mkey = key(MaxV);
  int cb = L >= 10 ? 10 : L; long nch = 1L << cb; size_t per = (size_t)1 << (L - cb);
  u64 cand = 0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:cand)
  for (long ch = 0; ch < nch; ch++){
    u64 base = (u64)ch << (L - cb); N3 a = R0; for (int j = 0; j < L; j++) if (base >> j & 1) a = add(a, D[j]);
    u64 cc = 0;
    for (size_t g = 0; g < per; g++){
      u64 gray = g ^ (g >> 1);
      if (g){ u64 prev = (g-1) ^ ((g-1) >> 1); int j = __builtin_ctzll(gray ^ prev); a = (gray >> j & 1) ? add(a, D[j]) : sub(a, D[j]); }
      N3 zero = {{0,0,0}}; N3 T = sub(zero, a); /* -a mod 2^n */
      N3 hi = add(T, Bm1);               /* T + B - 1 mod 2^n */
      if (!lt(hi, T)) scan(a, base | gray, key(T), key(hi), N, Bnd, &cc);
      else { scan(a, base | gray, key(T), Mkey, N, Bnd, &cc); scan(a, base | gray, 0, key(hi), N, Bnd, &cc); } }
    cand += cc; }
  double t2 = omp_get_wtime();
  printf("K %d n %d Hh %d L %d Bexp %d hits %ld cand %llu build %.1f join %.1f\n", K, n, Hh, L, Bexp, nhits, cand, t1 - t0, t2 - t1);
  for (long i = 0; i < nhits; i++) printf("H %016llx%016llx%016llx %llx %x\n", hits[i].r.w[2], hits[i].r.w[1], hits[i].r.w[0], hits[i].lowm, hits[i].him);
  return 0; }
