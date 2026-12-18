// Build 462 E2: the tie tube split at the seam m* = ceil(log_8 z0) (smallest m with 8^m >= z0).
// Twin map f(z) = (9z + d)/8, d = -z mod 8 centred in {-3..4}; gap e_t = f^t(z0+1) - f^t(z0); escape = first t with e_t >= 8.
// Step law (441, PROVED): at level e <= 7 the gap steps up iff d(a_t) <= e - 4, a_t the lower member.
// We record, separately before the seam (t < m*) and after it (t >= m*):
//   letter histogram of d(a_t) per level e, and step-up counts per level.
// Also T_pre = min(escape, m*), T_post = escape - T_pre, the level at the seam, and escape tails.
// usage: tie462 Z0 Z1 [RANDOM_BITS SEED]  (if RANDOM_BITS > 0: Z1 - Z0 + 1 random z0 of that many bits instead)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef __int128 i128;
static inline int dlet(i128 z){ long long r = (long long)(((-z) % 8 + 8) % 8); return (int)(r > 4 ? r - 8 : r); }
static inline i128 f(i128 z){ return (9 * z + dlet(z)) / 8; }
static uint64_t rs = 88172645463325252ULL;
static inline uint64_t xr(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
#define TM 400
int main(int argc, char **argv){
  long long Z0 = atoll(argv[1]), Z1 = atoll(argv[2]); int RB = argc > 3 ? atoi(argv[3]) : 0;
  if (argc > 4) rs = strtoull(argv[4], 0, 10);
  static uint64_t let[2][9][8], up[2][9], vis[2][9], hist[TM + 2], seamlev[10], postlev_hist[10][TM + 2];
  static uint64_t mstar_hist[64]; static uint64_t bvis[8][32], bup[8][32], bm3[8][32];
  long double sumpre = 0, sumpost = 0; uint64_t npost = 0, tot = 0; int best = -1;
  for (long long s = Z0; s <= Z1; s++){
    i128 z0;
    if (RB > 0){ i128 r = ((i128)xr() << 64) | xr(); r &= (((i128)1) << RB) - 1; r |= ((i128)1) << (RB - 1); z0 = r; }
    else z0 = s;
    int ms = 0; { i128 p = 1, az = z0 < 0 ? -z0 : z0; while (p < az){ p *= 8; ms++; } }
    if (ms < 64) mstar_hist[ms]++;
    i128 a = z0, b = z0 + 1; int t = 0; int lev_at_seam = -1;
    while (t < TM){
      int e = (int)(b - a); if (e >= 8) break;
      if (t == ms) lev_at_seam = e;
      int side = t >= ms; int d = dlet(a);
      vis[side][e]++; let[side][e][d + 3]++;
      i128 na = f(a), nb = f(b);
      if (nb - na > e) up[side][e]++;
      if (side){ int bn = (t - ms) / 8; if (bn > 31) bn = 31; bvis[e][bn]++; if (nb - na > e) bup[e][bn]++; if (d == -3) bm3[e][bn]++; }
      a = na; b = nb; t++;
    }
    if (lev_at_seam < 0) lev_at_seam = 8; // escaped before (or exactly at) the seam
    seamlev[lev_at_seam]++;
    hist[t]++; tot++;
    int pre = t < ms ? t : ms; int post = t - pre; sumpre += pre; sumpost += post;
    if (lev_at_seam <= 7){ npost++; postlev_hist[lev_at_seam][post]++; }
    if (t > best) best = t;
  }
  printf("seeds %llu max_escape %d mean_pre %.6Lf mean_post %.6Lf\n", (unsigned long long)tot, best, sumpre / tot, sumpost / tot);
  printf("mstar_hist"); for (int m = 0; m < 64; m++) if (mstar_hist[m]) printf(" %d:%llu", m, (unsigned long long)mstar_hist[m]); printf("\n");
  printf("level_at_seam (8 = escaped before seam)"); for (int e = 0; e <= 8; e++) printf(" %d:%llu", e, (unsigned long long)seamlev[e]); printf("\n");
  for (int side = 0; side < 2; side++) for (int e = 1; e <= 7; e++){
    printf("%s level %d visits %llu stepup %llu rate %.6f law %.6f letters", side ? "post" : "pre", e,
      (unsigned long long)vis[side][e], (unsigned long long)up[side][e], vis[side][e] ? (double)up[side][e] / vis[side][e] : 0.0, e / 8.0);
    for (int d = 0; d < 8; d++) printf(" %llu", (unsigned long long)let[side][e][d]);
    printf("\n");
  }
  printf("escape_hist"); for (int t = 0; t <= TM; t++) if (hist[t]) printf(" %d:%llu", t, (unsigned long long)hist[t]); printf("\n");
  for (int e = 1; e <= 3; e++){ printf("post_hazard_by_age level %d (bin = 8 steps past seam: visits/stepups/letter-3)", e);
    for (int bn = 0; bn < 32; bn++) if (bvis[e][bn]) printf(" %d:%llu/%llu/%llu", bn, (unsigned long long)bvis[e][bn], (unsigned long long)bup[e][bn], (unsigned long long)bm3[e][bn]);
    printf("\n"); }
  for (int e = 1; e <= 7; e++){
    uint64_t c = 0; for (int t = 0; t <= TM; t++) c += postlev_hist[e][t];
    if (!c) continue;
    printf("post_from_level %d count %llu hist", e, (unsigned long long)c);
    for (int t = 0; t <= TM; t++) if (postlev_hist[e][t]) printf(" %d:%llu", t, (unsigned long long)postlev_hist[e][t]);
    printf("\n");
  }
  return 0;
}
