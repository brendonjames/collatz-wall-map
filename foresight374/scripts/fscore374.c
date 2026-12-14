/* Build 374: candidate scorer for the far-bit foresight beam (called from foresight374.py through ctypes).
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
long long score(int n, int t0, const uint64_t *lows, const int *Us, const uint64_t *P3, const int *FL, int b1lo, int b1hi, int w2,
                int *outL1, int *outL2, int *outB2, int *outV1){
  long long tot = 0;
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:tot)
  for (int b1 = b1lo; b1 <= b1hi; b1++){
    long long st = 0; int i = b1 - b1lo;
    uint64_t *snap = malloc((size_t)MAXS * NW * 8); int *snapU = malloc(MAXS * sizeof(int));
    uint64_t y[NW]; memcpy(y, lows + (size_t)(b1 - t0) * NW, NW * 8); int U = Us[b1 - t0];
    addw(y, P3 + (size_t)U * NW);
    int L1 = walk(y, b1, U, 64 * NW, FL, snap, snapU, b1, &st);
    outL1[i] = L1; outL2[i] = -2; outB2[i] = -1; outV1[i] = 0;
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
