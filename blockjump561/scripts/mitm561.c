/* Build 561: circlearc555/scripts/mitm555.c copied verbatim except ONE change: the hit buffer grows from 2^23 to 2^24 entries
   (the K0 = 69 window W < 2^159 is expected to return about 8.4 million corners, right at the old limit). */
/* Build 555: Build 544's 4-limb packed join (calendarzero544/scripts/mitm544.c, with its prefetch-ring fix), copied verbatim
   except for ONE change: an optional third argument 'W' selects the homogeneous W-chart cube, modulus 2^(3K-3) = 8^(K-1)
   instead of 2^(3K-1).  The join logic, ring, buckets and limb arithmetic are untouched.
   In the W chart: W0 = (y + 5)/4, the cube is { sum eps_t g_t mod 8^(K-1) }, g_t = -8^t 9^-(t+1), with r0 = 0, and a corner
   W < 2^(Bexp) is a start y = 4W - 5 < 2^(Bexp + 2).
   usage: mitm555 QB BB [W]   (stdin as in 544) */
/* Build 544: 4-limb (256-bit) port of Build 520's packed bucketed window join (exact up to n = 3K - 1 <= 256, i.e. K <= 85).
   Only the limb count changed (N3 -> N4, 3 -> 4 limbs in add/sub/lt/qkey/IO) plus a larger hit buffer; the join logic is 520's verbatim.
   Original 520 header follows.
   Build 520: packed bucketed window join for the projected hypercube
   F_K = { (r0 + sum_{t=0}^{K-2} eps_t D_t) mod 2^n },  n = 3K-1   (same cube and same stdin format as cubemitm508/mitmcube508.c).
   Input on stdin:  K Hh Bexp  then r0 and D_0..D_{K-2} as three 64-bit hex limbs each (low limb first).

   What changed against 508/511 (16-byte KEY u64 + IDX u32 arrays plus an equal-size radix scratch):
   * Coarse key.  q(x) = floor(x / 2^(n-QB)), the top QB = 58 bits of the n-bit residue.  It is monotone, so scanning the
     q-interval [q(T), q(T + 2^Bexp - 1)] for T = -a mod 2^n still cannot miss a partner; coarser keys only admit a few more
     near-misses, and every candidate is re-checked exactly in 192-bit limbs (as before).
   * Bucket split.  The top BB bits of q pick a bucket (BUCK holds 2^BB + 1 u32 offsets).  Inside the bucket only the low
     QB - BB bits of q are kept, packed with the Hh-bit high-switch mask into ONE u64:  entry = (q mod 2^(QB-BB)) << Hh | mask.
     Needs (QB - BB) + Hh <= 64.  For Hh = 30, BB = 28: 30 + 30 = 60 bits.  So 2^30 entries cost 8 GiB + 1 GiB of offsets.
   * In-place build, no scratch.  Pass 1 walks the high cube in Gray order and counts bucket sizes; a prefix sum gives the
     offsets; pass 2 walks it again and scatters every entry straight into its bucket; then each (tiny) bucket is sorted
     in place.  Peak memory = the table itself.
   * Prefetched stream.  The low half is walked in Gray order; each low sum's bucket offsets are prefetched PF sums ahead,
     and its bucket's entries PF/2 sums ahead, so the memory system keeps many lookups in flight.
   Output: every corner r < 2^Bexp with its full switch mask (hex), and counters, in 508's format. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <sys/mman.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128; typedef uint32_t u32;
#define NL 4
typedef struct { u64 w[NL]; } N3;
static int n, K, Hh, L, Bexp, QB = 58, BB = 28, LB; static N3 MASK, R0, D[96];
static inline N3 add(N3 a, N3 b){ N3 r; u128 c = 0; for (int i = 0; i < NL; i++){ c += (u128)a.w[i] + b.w[i]; r.w[i] = (u64)c; c >>= 64; }
  for (int i = 0; i < NL; i++) r.w[i] &= MASK.w[i]; return r; }
static inline N3 sub(N3 a, N3 b){ N3 r; u64 br = 0; for (int i = 0; i < NL; i++){ u128 x = (u128)a.w[i] - b.w[i] - br; r.w[i] = (u64)x; br = (x >> 64) ? 1 : 0; }
  for (int i = 0; i < NL; i++) r.w[i] &= MASK.w[i]; return r; }
static inline int lt(N3 a, N3 b){ for (int i = NL - 1; i >= 0; i--){ if (a.w[i] != b.w[i]) return a.w[i] < b.w[i]; } return 0; }
static int qs;  /* q(x) = floor(x / 2^qs), qs = n - QB */
static inline u64 qkey(N3 x){ int q = qs / 64, rr = qs % 64; u64 lo = x.w[q], hi = (q + 1 < NL) ? x.w[q+1] : 0;
  return rr ? (lo >> rr) | (hi << (64 - rr)) : lo; }
static N3 pow2(int e){ N3 r = {{0}}; r.w[e/64] = 1ULL << (e % 64); return r; }
static u64 *E; static u32 *BUCK; static u64 LOWMASK;   /* LOWMASK = 2^LB - 1, LB = QB - BB */
static N3 highsum(u32 m){ N3 x = {{0}}; for (int j = 0; j < Hh; j++) if (m >> j & 1) x = add(x, D[L + j]); return x; }
typedef struct { N3 r; u64 lowm; u32 him; } Hit;
static Hit *hits; static long nhits = 0, maxhits = 1 << 24;
static void *bigalloc(size_t bytes){ void *p = mmap(NULL, bytes, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  if (p == MAP_FAILED){ perror("mmap"); exit(1); }
#ifdef MADV_HUGEPAGE
  madvise(p, bytes, MADV_HUGEPAGE);
#endif
  return p; }
/* scan bucket range for entries whose q lies in [qlo, qhi] (no wrap) */
static inline void scanq(N3 a, u64 lowm, u64 qlo, u64 qhi, N3 Bnd, u64 *cc){
  u64 b0 = qlo >> LB, b1 = qhi >> LB;
  for (u64 b = b0; b <= b1; b++){
    u64 lo = (b == b0) ? (qlo & LOWMASK) : 0, hi = (b == b1) ? (qhi & LOWMASK) : LOWMASK;
    for (u64 i = BUCK[b]; i < BUCK[b + 1]; i++){
      u64 e = E[i], kq = e >> Hh; if (kq < lo) continue; if (kq > hi) break;
      (*cc)++; u32 m = (u32)(e & (((u64)1 << Hh) - 1));
      N3 r = add(a, highsum(m));
      if (lt(r, Bnd)){
        #pragma omp critical
        { if (nhits < maxhits){ hits[nhits].r = r; hits[nhits].lowm = lowm; hits[nhits].him = m; nhits++; } } } } } }
#define PF 32
/* Build 544 FIX: the ring must hold more than PF entries.  In 520 the ring had PF slots, so slot (g - PF) % PF == g % PF had just been
   overwritten by entry g when it was read: entries 0..PF-1 of every chunk were never joined and the last PF were joined twice
   (harmless only while a chunk has <= PF entries, i.e. L - 12 <= 5).  RS = 2 PF slots: write g % RS, read (g - PF) % RS. */
#define RS (2*PF)
int main(int argc, char **argv){
  if (argc > 1) QB = atoi(argv[1]); if (argc > 2) BB = atoi(argv[2]);
  if (scanf("%d %d %d", &K, &Hh, &Bexp) != 3) return 1;
  n = (argc > 3 && argv[3][0] == 'W') ? 3*K - 3 : 3*K - 1; L = K - 1 - Hh; LB = QB - BB; LOWMASK = ((u64)1 << LB) - 1;
  if (n > 64*NL || n < QB + 1 || LB + Hh > 64 || BB > 31){ fprintf(stderr, "bad parameters n %d QB %d BB %d Hh %d\n", n, QB, BB, Hh); return 1; }
  qs = n - QB;
  for (int i = 0; i < NL; i++){ int lo = 64*i; MASK.w[i] = (n >= lo + 64) ? ~0ULL : (n <= lo ? 0 : ((1ULL << (n - lo)) - 1)); }
  for (int i = 0; i < NL; i++) scanf("%llx", &R0.w[i]);
  for (int t = 0; t < K - 1; t++) for (int i = 0; i < NL; i++) scanf("%llx", &D[t].w[i]);
  double t0 = omp_get_wtime();
  size_t N = (size_t)1 << Hh, NB = (size_t)1 << BB;
  E = bigalloc(N * 8); BUCK = bigalloc((NB + 1) * 4); memset(BUCK, 0, (NB + 1) * 4); hits = malloc(sizeof(Hit) * maxhits);
  int cb = Hh >= 8 ? 8 : Hh; int nch = 1 << cb; size_t per = N >> cb;
  /* pass 1: bucket counts (BUCK[b+1] counts bucket b) */
  #pragma omp parallel for schedule(dynamic,1)
  for (int ch = 0; ch < nch; ch++){
    u32 base = (u32)ch << (Hh - cb); N3 x = highsum(base);
    for (size_t g = 0; g < per; g++){
      u32 gray = (u32)(g ^ (g >> 1));
      if (g){ u32 prev = (u32)((g-1) ^ ((g-1) >> 1)); int j = __builtin_ctz(gray ^ prev); x = (gray >> j & 1) ? add(x, D[L + j]) : sub(x, D[L + j]); }
      __atomic_fetch_add(&BUCK[(qkey(x) >> LB) + 1], 1, __ATOMIC_RELAXED); } }
  for (size_t b = 1; b <= NB; b++) BUCK[b] += BUCK[b - 1];
  /* pass 2: scatter; FILL[b] = next free slot of bucket b (reuse a temporary copy of the offsets) */
  u32 *FILL = bigalloc(NB * 4); memcpy(FILL, BUCK, NB * 4);
  #pragma omp parallel for schedule(dynamic,1)
  for (int ch = 0; ch < nch; ch++){
    u32 base = (u32)ch << (Hh - cb); N3 x = highsum(base);
    for (size_t g = 0; g < per; g++){
      u32 gray = (u32)(g ^ (g >> 1)); u32 m = base | gray;
      if (g){ u32 prev = (u32)((g-1) ^ ((g-1) >> 1)); int j = __builtin_ctz(gray ^ prev); x = (gray >> j & 1) ? add(x, D[L + j]) : sub(x, D[L + j]); }
      u64 q = qkey(x); u32 p = __atomic_fetch_add(&FILL[q >> LB], 1, __ATOMIC_RELAXED); E[p] = ((q & LOWMASK) << Hh) | m; } }
  munmap(FILL, NB * 4);
  /* sort each bucket (insertion sort; buckets hold N/NB entries on average) */
  size_t maxb = 0;
  #pragma omp parallel for schedule(dynamic, 4096) reduction(max:maxb)
  for (size_t b = 0; b < NB; b++){
    u64 lo = BUCK[b], hi = BUCK[b + 1]; if (hi - lo > maxb) maxb = hi - lo;
    for (u64 i = lo + 1; i < hi; i++){ u64 v = E[i]; u64 j = i; while (j > lo && E[j-1] > v){ E[j] = E[j-1]; j--; } E[j] = v; } }
  double t1 = omp_get_wtime();
  N3 Bnd = pow2(Bexp); u64 Qmax = qkey(MASK);
  /* stream: keep T = -a mod 2^n directly (one 3-limb add or subtract per Gray step), its bucket key once, and a conservative
     q-window [q(T), q(T) + ceil((2^Bexp - 1)/2^qs)] that contains q of every b in [T, T + 2^Bexp - 1] (floor is subadditive). */
  u64 qw = (Bexp >= qs) ? (((u64)1 << (Bexp - qs)) ) : 1;     /* >= ceil((2^Bexp - 1) / 2^qs) */
  int lcb = L >= 12 ? 12 : L; long lnch = 1L << lcb; size_t lper = (size_t)1 << (L - lcb);
  u64 cand = 0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:cand)
  for (long ch = 0; ch < lnch; ch++){
    u64 base = (u64)ch << (L - lcb); N3 a = R0; for (int j = 0; j < L; j++) if (base >> j & 1) a = add(a, D[j]);
    N3 zero = {{0}}; N3 T = sub(zero, a);
    u64 cc = 0; N3 ring[RS]; u64 rmask[RS], rq[RS];
    for (size_t g = 0; g < lper + PF; g++){
      if (g < lper){
        u64 gray = g ^ (g >> 1);
        if (g){ u64 prev = (g-1) ^ ((g-1) >> 1); int j = __builtin_ctzll(gray ^ prev); T = (gray >> j & 1) ? sub(T, D[j]) : add(T, D[j]); }
        u64 q = qkey(T); __builtin_prefetch(&BUCK[q >> LB]); int s0 = g % RS; ring[s0] = T; rmask[s0] = base | gray; rq[s0] = q; }
      if (g >= PF/2 && g - PF/2 < lper){ __builtin_prefetch(&E[BUCK[rq[(g - PF/2) % RS] >> LB]]); }
      if (g >= PF){
        int s3 = (g - PF) % RS; N3 T3 = ring[s3]; N3 a3 = sub(zero, T3); u64 q = rq[s3], qh = q + qw;
        if (qh <= Qmax) scanq(a3, rmask[s3], q, qh, Bnd, &cc);
        else { scanq(a3, rmask[s3], q, Qmax, Bnd, &cc); scanq(a3, rmask[s3], 0, qh - Qmax - 1, Bnd, &cc); } } }
    cand += cc; }
  double t2 = omp_get_wtime();
  if (nhits >= maxhits) fprintf(stderr, "HIT BUFFER FULL\n");
  printf("K %d n %d Hh %d L %d Bexp %d hits %ld cand %llu build %.1f join %.1f QB %d BB %d maxbucket %zu\n", K, n, Hh, L, Bexp, nhits, cand, t1 - t0, t2 - t1, QB, BB, maxb);
  for (long i = 0; i < nhits; i++) printf("H %016llx%016llx%016llx%016llx %llx %x\n", hits[i].r.w[3], hits[i].r.w[2], hits[i].r.w[1], hits[i].r.w[0], hits[i].lowm, hits[i].him);
  return 0; }
