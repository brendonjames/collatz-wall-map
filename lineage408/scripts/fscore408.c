/* Build 408: copy of Build 374's fscore374.c plus (a) peak headroom H1 = max_{t in [max(b1, L1-120), L1]} (FL[U_t] - t) of every
   candidate, (b) burst3(): an exhaustive three-bit burst from one stem.  Build 374 header follows.
   Build 374: candidate scorer for the far-bit foresight beam (called from foresight374.py through ctypes).
   Fixed-width words of NW 64-bit limbs hold T^t(x) mod 2^(64 NW); each step of T consumes one valid bit.
   Restart identity (PROVED in 345): T^b(x + 2^b) = T^b(x) + 3^(U_b), so a candidate's orbit is the parent's up to time b.
   score(): for every b1 in [b1lo, b1hi], walk x' = x + 2^b1 from its restart state, record its snapshots, giving its cone life L1
   (or -1 if the valid bits ran out); then for every b2 in [max(b1+1, L1 - w2), L1] walk x'' = x' + 2^b2 from x''s snapshot
   (restart identity again, at time b2 on x''s orbit), giving L2.  Returns L1[i], best L2[i] and its b2.  Cone rule: step t+1 allowed
   iff t + 1 <= FL[U_(t+1)].  Out-of-bits walks report -1 and are redone exactly in Python. */
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <omp.h>
#define NW 12
#define MAXS 800
typedef unsigned __int128 u128;
static inline void step(uint64_t *y, int odd){
  if (odd){ u128 c = 1; for (int i = 0; i < NW; i++){ c += (u128)y[i] * 3; y[i] = (uint64_t)c; c >>= 64; } }
  for (int i = 0; i < NW - 1; i++) y[i] = (y[i] >> 1) | (y[i + 1] << 63); y[NW - 1] >>= 1; }
static inline void addw(uint64_t *y, const uint64_t *p){ u128 c = 0; for (int i = 0; i < NW; i++){ c += (u128)y[i] + p[i]; y[i] = (uint64_t)c; c >>= 64; } }
/* walk from (y, t, U) with v valid bits; optionally record snapshots (index t - t0); returns life or -1 */
static int walk(uint64_t *y, int t, int U, int v, const int *FL, uint64_t *snap, int *snapU, int t0, long long *steps){
  for (;;){
    if (snap && t - t0 < MAXS){ memcpy(snap + (size_t)(t - t0) * NW, y, NW * 8); snapU[t - t0] = U; }
    int o = (int)(y[0] & 1), U2 = U + o;
    if (t + 1 > FL[U2]) return t;
    if (v < 2) return -1;
    step(y, o); t++; U = U2; v--; (*steps)++;
    if (snap && t - t0 >= MAXS) return -1; } }
int nw(void){ return NW; }
static int HWIN = 120;
void set_hwin(int h){ HWIN = h; }
long long score(int n, int t0, const uint64_t *lows, const int *Us, const uint64_t *P3, const int *FL, int b1lo, int b1hi, int w2,
                int *outL1, int *outL2, int *outB2, int *outV1, int *outH1){
  long long tot = 0;
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:tot)
  for (int b1 = b1lo; b1 <= b1hi; b1++){
    long long st = 0; int i = b1 - b1lo;
    uint64_t *snap = malloc((size_t)MAXS * NW * 8); int *snapU = malloc(MAXS * sizeof(int));
    uint64_t y[NW]; memcpy(y, lows + (size_t)(b1 - t0) * NW, NW * 8); int U = Us[b1 - t0];
    addw(y, P3 + (size_t)U * NW);
    int L1 = walk(y, b1, U, 64 * NW, FL, snap, snapU, b1, &st);
    outL1[i] = L1; outL2[i] = -2; outB2[i] = -1; outV1[i] = 0; outH1[i] = -1;
    if (L1 >= 0){ int lo = L1 - HWIN; if (lo < b1) lo = b1; int H = -1; for (int t = lo; t <= L1; t++){ int h = FL[snapU[t - b1]] - t; if (h > H) H = h; } outH1[i] = H; }
    if (L1 >= 0 && w2 >= 0){
      int lo = L1 - w2; if (lo < b1 + 1) lo = b1 + 1;
      int best = -2, bb = -1;
      for (int b2 = lo; b2 <= L1; b2++){
        int k = b2 - b1; uint64_t z[NW]; memcpy(z, snap + (size_t)k * NW, NW * 8); int U2 = snapU[k];
        addw(z, P3 + (size_t)U2 * NW);
        int L2 = walk(z, b2, U2, 64 * NW - k, FL, 0, 0, 0, &st);
        if (L2 < 0) { outV1[i]++; continue; }
        if (L2 > best) { best = L2; bb = b2; } }
      outL2[i] = best; outB2[i] = bb; }
    free(snap); free(snapU); tot += st; }
  return tot; }

/* burst3: stem with life L (snapshots lows/Us from time t0 = b1lo), new bits b1 < b2 < b3 with b1 in [b1lo, L], b2 in [max(b1+1, L1-w), L1],
   b3 in [max(b2+1, L2-w), L2] (each window = the last w+1 times of the parent's life, the far-bit rule).  Every walk is exact on
   64*NW-bit words with validity tracked; a walk that runs out of bits is skipped and counted in *skipped.  Returns steps; writes
   the top M (L3, b1, b2, b3) found (one best per (b1, b2) pair is kept, then the global top M by L3). */
typedef struct { int L3, b1, b2, b3; } bres;
static int cmpb(const void *a, const void *b){ const bres *x = a, *y = b; if (x->L3 != y->L3) return y->L3 - x->L3; if (x->b1 != y->b1) return x->b1 - y->b1;
    if (x->b2 != y->b2) return x->b2 - y->b2; return x->b3 - y->b3; }
long long burst3(int t0, const uint64_t *lows, const int *Us, const uint64_t *P3, const int *FL, int b1lo, int b1hi, int w,
                 int M, int *out, long long *skipped){
  int nb = b1hi - b1lo + 1; if (nb <= 0) return 0;
  long long tot = 0, sk = 0; int per = 4 * (w + 1) + 8;
  bres *all = malloc((size_t)nb * per * sizeof(bres)); int *cnt = calloc(nb, sizeof(int));
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:tot, sk)
  for (int b1 = b1lo; b1 <= b1hi; b1++){
    long long st = 0; int i = b1 - b1lo; bres *mine = all + (size_t)i * per; int nm = 0;
    uint64_t *snap1 = malloc((size_t)MAXS * NW * 8); int *snapU1 = malloc(MAXS * sizeof(int));
    uint64_t *snap2 = malloc((size_t)MAXS * NW * 8); int *snapU2 = malloc(MAXS * sizeof(int));
    uint64_t y[NW]; memcpy(y, lows + (size_t)(b1 - t0) * NW, NW * 8); int U = Us[b1 - t0];
    addw(y, P3 + (size_t)U * NW);
    int L1 = walk(y, b1, U, 64 * NW, FL, snap1, snapU1, b1, &st);
    if (L1 < 0) { sk++; goto done; }
    { int lo2 = L1 - w; if (lo2 < b1 + 1) lo2 = b1 + 1;
      for (int b2 = lo2; b2 <= L1; b2++){
        int k = b2 - b1; uint64_t z[NW]; memcpy(z, snap1 + (size_t)k * NW, NW * 8); int U2 = snapU1[k];
        addw(z, P3 + (size_t)U2 * NW);
        int L2 = walk(z, b2, U2, 64 * NW - k, FL, snap2, snapU2, b2, &st);
        if (L2 < 0) { sk++; continue; }
        int lo3 = L2 - w; if (lo3 < b2 + 1) lo3 = b2 + 1; int best = -1, bb = -1;
        for (int b3 = lo3; b3 <= L2; b3++){
          int k3 = b3 - b2; uint64_t q[NW]; memcpy(q, snap2 + (size_t)k3 * NW, NW * 8); int U3 = snapU2[k3];
          addw(q, P3 + (size_t)U3 * NW);
          int L3 = walk(q, b3, U3, 64 * NW - k - k3, FL, 0, 0, 0, &st);
          if (L3 < 0) { sk++; continue; }
          if (L3 > best) { best = L3; bb = b3; } }
        if (bb >= 0 && nm < per) { mine[nm].L3 = best; mine[nm].b1 = b1; mine[nm].b2 = b2; mine[nm].b3 = bb; nm++; } } }
    done:
    cnt[i] = nm; free(snap1); free(snapU1); free(snap2); free(snapU2); tot += st; }
  long n = 0; for (int i = 0; i < nb; i++) n += cnt[i];
  bres *flat = malloc((n + 1) * sizeof(bres)); long j = 0;
  for (int i = 0; i < nb; i++) for (int k = 0; k < cnt[i]; k++) flat[j++] = all[(size_t)i * per + k];
  qsort(flat, n, sizeof(bres), cmpb);
  for (int k = 0; k < M; k++){ if (k < n) { out[4*k] = flat[k].L3; out[4*k+1] = flat[k].b1; out[4*k+2] = flat[k].b2; out[4*k+3] = flat[k].b3; } else out[4*k] = -1; }
  free(flat); free(all); free(cnt); *skipped += sk; return tot; }
