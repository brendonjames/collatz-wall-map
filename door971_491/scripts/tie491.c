// Build 491 E2: the tie tube driven by a "pure real" (every digit fresh) versus by integers with a tail of zeros.
// Twin map f(z) = (9z + d)/8, d = -z mod 8 centred in {-3..4}; gap e_t = f^t(z0+1) - f^t(z0); escape = first t with e_t >= 8.
// Step law: at level e <= 7 the gap steps up iff d(a_t) <= e - 4.
// The orbit is carried as a 384-bit number (6 limbs, arithmetic mod 2^384).  f(z) mod 8^k depends only on z mod 8^(k+1),
// so after t steps the low 384 - 3t bits are exact: letters are exact for t <= 127.
// mode 0 ("real"): z0 = uniform random 384-bit residue  = a uniformly random 8-adic number (all digits fresh); ages = t.
// mode 1 ("integer"): z0 uniform in [4, ZMAX]; exact integers (no overflow below 2^384); ages counted from the seam
//          m* = smallest m with 8^m >= z0, exactly as in 462.
// Output: level-1/2/3 visits, step-ups and letter -3 counts by 8-step age bins, plus the escape histogram.
// usage: tie491 MODE SAMPLES ZMAX SEED
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define NL 6
#define TM 120
static inline void fstep(uint64_t *z){ // z <- (9z + d)/8 mod 2^384, d = centred(-z mod 8)
  int r = (int)((-(int64_t)(z[0] & 7)) & 7); int d = r > 4 ? r - 8 : r;
  u128 c = (u128)(int64_t)d; // signed carry trick: add d (may be negative) via two's complement
  uint64_t out[NL]; u128 carry = 0;
  for (int i = 0; i < NL; i++){ u128 v = (u128)z[i] * 9 + carry; out[i] = (uint64_t)v; carry = v >> 64; }
  // add d
  if (d >= 0){ u128 s = (u128)out[0] + (uint64_t)d; out[0] = (uint64_t)s; uint64_t cc = (uint64_t)(s >> 64); for (int i = 1; i < NL && cc; i++){ out[i] += 1; cc = out[i] == 0; } }
  else { uint64_t m = (uint64_t)(-d); uint64_t old = out[0]; out[0] -= m; if (old < m){ for (int i = 1; i < NL; i++){ uint64_t o = out[i]; out[i] -= 1; if (o) break; } } }
  for (int i = 0; i < NL; i++) z[i] = (out[i] >> 3) | (i + 1 < NL ? out[i + 1] << 61 : 0);
  (void)c;
}
static inline int dlet(const uint64_t *z){ int r = (int)((-(int64_t)(z[0] & 7)) & 7); return r > 4 ? r - 8 : r; }
static inline uint64_t xr(uint64_t *s){ uint64_t x = *s; x ^= x << 13; x ^= x >> 7; x ^= x << 17; return *s = x; }
int main(int argc, char **argv){
  int mode = atoi(argv[1]); long long S = atoll(argv[2]); unsigned long long ZMAX = strtoull(argv[3], 0, 10); unsigned long long seed = strtoull(argv[4], 0, 10);
  static uint64_t vis[4][16], up[4][16], m3[4][16], hist[TM + 2];
  #pragma omp parallel
  {
    uint64_t lv[4][16] = {{0}}, lu[4][16] = {{0}}, lm[4][16] = {{0}}, lh[TM + 2]; memset(lh, 0, sizeof(lh));
    uint64_t rs = seed * 0x9E3779B97F4A7C15ULL + 7919 * (omp_get_thread_num() + 1); for (int i = 0; i < 20; i++) xr(&rs);
    #pragma omp for schedule(static)
    for (long long s = 0; s < S; s++){
      uint64_t a[NL], b[NL]; int ms = 0;
      if (mode == 0){ for (int i = 0; i < NL; i++) a[i] = xr(&rs); }
      else { memset(a, 0, sizeof(a)); a[0] = 4 + xr(&rs) % (ZMAX - 3); u128 p = 1; while (p < a[0]){ p *= 8; ms++; } }
      int e = 1, t = 0;
      while (t < TM && e < 8){
        int age = t - ms;
        int d = dlet(a);
        // b = a + e: its letter
        int rb = (int)((-(int64_t)((a[0] + e) & 7)) & 7); int db = rb > 4 ? rb - 8 : rb;
        int ne = (9 * e + db - d) / 8;
        if (age >= 0 && e <= 3){ int bn = age / 8; if (bn > 15) bn = 15; lv[e][bn]++; if (ne > e) lu[e][bn]++; if (d == -3) lm[e][bn]++; }
        fstep(a); e = ne; t++;
      }
      lh[t]++;
      (void)b;
    }
    #pragma omp critical
    { for (int e = 0; e < 4; e++) for (int k = 0; k < 16; k++){ vis[e][k] += lv[e][k]; up[e][k] += lu[e][k]; m3[e][k] += lm[e][k]; }
      for (int t = 0; t <= TM; t++) hist[t] += lh[t]; }
  }
  printf("mode %d (%s) samples %lld ZMAX %llu seed %llu\n", mode, mode ? "integer, ages from the seam" : "8-adic real, ages = t", S, ZMAX, seed);
  long double mean = 0; for (int t = 0; t <= TM; t++) mean += (long double)t * hist[t]; printf("mean_escape %.6Lf (censored at %d: %llu)\n", mean / S, TM, (unsigned long long)hist[TM]);
  for (int e = 1; e <= 3; e++){ printf("level %d hazard by age bin (8 steps): visits/stepups/rate/z", e);
    for (int k = 0; k < 16; k++) if (vis[e][k]){ double p = e / 8.0, r = (double)up[e][k] / vis[e][k]; double z = (r - p) / __builtin_sqrt(p * (1 - p) / vis[e][k]);
      printf(" %d:%llu/%llu/%.5f/%+.1f", k, (unsigned long long)vis[e][k], (unsigned long long)up[e][k], r, z); }
    printf("\n"); }
  printf("escape_hist"); for (int t = 0; t <= TM; t++) if (hist[t]) printf(" %d:%llu", t, (unsigned long long)hist[t]); printf("\n");
  return 0;
}
