/* Build 589: copied verbatim from stripswap535/scripts/mitm535.c (read-only).
   Build 535 E2 engine: segmented meet-in-the-middle for the cycle words of slice (m, L, U).
   Same identity as 495: D = 2^L - m^U, a word with ones at k_1 < ... < k_U (j = 1 the lowest) is a cycle pattern iff
   |D| divides N(w) = sum_j m^(U-j) 2^(k_j).  Split the positions at H = L/2; with u1 ones low and u2 = U - u1 ones high,
     N = sum_{low i} m^(U-i) 2^(k_i) + sum_{high t} m^(u2-t) 2^(k_t),
   and every term is a table entry T[j][p] = m^(U-j) 2^p mod |D|, so building a half only ADDS residues (no multiplies).
   Segmenting: a pass s in 0..S-1 keeps only low residues r whose multiplicative hash (top bits of r * golden constant) is s, and
   high keys (-r_high mod |D|) with the same hash (equal keys share a hash, and residues are not uniform, hence the hash); both lists are radix-sorted and merged.  Every matching pair appears in exactly one pass.
   Memory per pass: (C(H,u1) + C(L-H,u2)) / S * 16 bytes;  S is chosen so that this stays under MAXMB.
   usage: mitm535 m L U [MAXMB]   ->  "HIT <mask>" lines, then "DONE hits passes peakMB" */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
typedef struct { u64 r; u64 mask; } item;
static u64 MOD; static u64 T[64][64];
static item *BUF, *TMP; static long nb, capb;
static int seg_s, SEG; static int mode; /* 0 = low, 1 = high */
static int SEGBITS;
static inline int segof(u64 key){ return SEGBITS ? (int)((key * 0x9E3779B97F4A7C15ULL) >> (64 - SEGBITS)) : 0; }
static void gen(int npos, int base, int p, int left, int jnext, u64 S, u64 mask){
  if (left == 0){
    u64 key = mode == 0 ? S : (S ? MOD - S : 0);
    if (segof(key) == seg_s){ if (nb >= capb){ fprintf(stderr, "segment overflow\n"); exit(3); } BUF[nb].r = key; BUF[nb].mask = mask; nb++; }
    return;
  }
  if (npos - p < left) return;
  u64 S2 = S + T[jnext][base + p]; if (S2 >= MOD) S2 -= MOD;
  gen(npos, base, p + 1, left - 1, jnext + 1, S2, mask | (1ULL << (base + p)));
  gen(npos, base, p + 1, left, jnext, S, mask);
}
static void rsort(item *a, item *t, long n){
  long cnt[1 << 16];
  for (int sh = 0; sh < 64; sh += 16){
    memset(cnt, 0, sizeof cnt);
    for (long i = 0; i < n; i++) cnt[(a[i].r >> sh) & 0xffff]++;
    long s = 0; for (int d = 0; d < (1 << 16); d++){ long c = cnt[d]; cnt[d] = s; s += c; }
    for (long i = 0; i < n; i++) t[cnt[(a[i].r >> sh) & 0xffff]++] = a[i];
    memcpy(a, t, n * sizeof(item));
  }
}
static double binom(int n, int k){ if (k < 0 || k > n) return 0; double r = 1; for (int i = 1; i <= k; i++) r = r * (n - k + i) / i; return r; }
int main(int argc, char **argv){
  int m = atoi(argv[1]), L = atoi(argv[2]), U = atoi(argv[3]); double MAXMB = argc > 4 ? atof(argv[4]) : 1200;
  u128 two = (u128)1 << L, mU = 1; for (int i = 0; i < U; i++) mU *= (u128)m;
  u128 D = two > mU ? two - mU : mU - two; if (D >> 63){ fprintf(stderr, "|D| too big\n"); return 2; }
  MOD = (u64)D;
  /* T[j][p] = m^(U-j) 2^p mod MOD for j = 1..U (j counted from the bottom), p = 0..L-1 */
  for (int j = 1; j <= U; j++){
    u128 c = 1 % MOD; for (int i = 0; i < U - j; i++) c = c * (u128)m % MOD;
    for (int p = 0; p < L; p++){ T[j][p] = (u64)c; c = (c << 1) % MOD; }
  }
  int H = L / 2; long hits = 0, passes = 0; double peak = 0;
  for (int u1 = 0; u1 <= U; u1++){
    int u2 = U - u1; if (u1 > H || u2 > L - H) continue;
    double nl = binom(H, u1), nh = binom(L - H, u2);
    double mb = (nl + nh) * 2 * sizeof(item) / 1048576.0; /* list + radix scratch */
    SEG = 1; SEGBITS = 0; while (mb / SEG * 1.3 + 1 > MAXMB){ SEG *= 2; SEGBITS++; }
    long capl = (long)(nl / SEG * 1.3 + 65536), caph = (long)(nh / SEG * 1.3 + 65536);
    if (mb / SEG * 1.3 > peak) peak = mb / SEG * 1.3;
    item *LOW = malloc(capl * sizeof(item)), *HIGH = malloc(caph * sizeof(item));
    long capt = capl > caph ? capl : caph; TMP = malloc(capt * sizeof(item));
    for (seg_s = 0; seg_s < SEG; seg_s++){
      passes++;
      mode = 0; BUF = LOW; nb = 0; capb = capl; gen(H, 0, 0, u1, 1, 0, 0); long nlow = nb;
      if (nlow > capl){ fprintf(stderr, "overflow\n"); return 3; }
      mode = 1; BUF = HIGH; nb = 0; capb = caph; gen(L - H, H, 0, u2, u1 + 1, 0, 0); long nhigh = nb;
      if (nhigh > caph){ fprintf(stderr, "overflow\n"); return 3; }
      rsort(LOW, TMP, nlow); rsort(HIGH, TMP, nhigh);
      long i = 0, j = 0;
      while (i < nlow && j < nhigh){
        if (LOW[i].r < HIGH[j].r) i++; else if (LOW[i].r > HIGH[j].r) j++;
        else {
          u64 k = LOW[i].r; long i2 = i, j2 = j;
          while (i2 < nlow && LOW[i2].r == k) i2++;
          while (j2 < nhigh && HIGH[j2].r == k) j2++;
          for (long a = i; a < i2; a++) for (long b = j; b < j2; b++){ printf("HIT %llu\n", (unsigned long long)(LOW[a].mask | HIGH[b].mask)); hits++; }
          i = i2; j = j2;
        }
      }
    }
    free(LOW); free(HIGH); free(TMP);
  }
  printf("DONE %ld %ld %.0f\n", hits, passes, peak);
  return 0;
}
