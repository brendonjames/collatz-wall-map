/* Build 589: copied verbatim from nextladders533/scripts/ladder533.c (read-only).
   Build 533 E1: walk the orbit of 3^b to 1 for every b in [B0, B1], in exact multi-limb integers, and print (b, n, K):
   n = odd steps, K = halvings, using the halving-counted map T(x) = (3x+1)/2 (x odd) or x/2 (x even); each T step is one halving.
   Block trick: for x = q 2^32 + L, the next 32 T-steps have the same parities as for L, so T^32(x) = 3^m q + T^32(L) with m = the odd count.
   q is x with its lowest 32-bit limb dropped; the update is one limb-shift, one multiply by 3^m (split as 3^20 pieces), one small add.
   When x drops below 2^40 the rest is stepped one at a time in 128-bit integers.  Exact throughout.
   usage: ladder533 B0 B1   (OpenMP over b; output order is not sorted) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef uint32_t u32; typedef uint64_t u64; typedef unsigned __int128 u128;
static void mulsmall(u32 *x, int *len, u64 f){   /* f < 2^32 */
  u64 c = 0; for (int i = 0; i < *len; i++){ u64 t = (u64)x[i] * f + c; x[i] = (u32)t; c = t >> 32; }
  while (c){ x[(*len)++] = (u32)c; c >>= 32; } }
static void addsmall(u32 *x, int *len, u64 a){
  u64 c = a; for (int i = 0; c && i < *len; i++){ u64 t = (u64)x[i] + (c & 0xffffffffULL); x[i] = (u32)t; c = (c >> 32) + (t >> 32); }
  while (c){ x[(*len)++] = (u32)c; c >>= 32; } }
int main(int argc, char **argv){
  int B0 = atoi(argv[1]), B1 = atoi(argv[2]);
  u64 P3[21]; P3[0] = 1; for (int i = 1; i <= 20; i++) P3[i] = P3[i - 1] * 3;
  #pragma omp parallel for schedule(dynamic, 1)
  for (int b = B1; b >= B0; b--){
    int cap = (int)(b * 1.585 / 32) + 8; u32 *x = calloc(cap + 4, 4); int len = 1; x[0] = 1;
    for (int i = 0; i < b; i += 20){ int e = b - i < 20 ? b - i : 20; mulsmall(x, &len, P3[e]); }
    u64 n = 0, K = 0;
    while (len > 2 || (len == 2 && x[1] >= 256)){            /* x >= 2^40: blocks of 32 */
      u64 L = x[0]; int m = 0;
      for (int s = 0; s < 32; s++){ if (L & 1){ L = (3 * L + 1) >> 1; m++; } else L >>= 1; }
      memmove(x, x + 1, (len - 1) * 4); len--; if (len == 0){ len = 1; x[0] = 0; }
      int mm = m; while (mm > 0){ int e = mm < 20 ? mm : 20; mulsmall(x, &len, P3[e]); mm -= e; }
      addsmall(x, &len, L); n += m; K += 32;
      while (len > 1 && x[len - 1] == 0) len--;
    }
    u128 y = x[0] | ((len > 1) ? ((u128)x[1] << 32) : 0);
    while (y != 1){ if (y & 1){ y = (3 * y + 1) >> 1; n++; } else y >>= 1; K++; }
    free(x);
    #pragma omp critical
    printf("%d %llu %llu\n", b, (unsigned long long)n, (unsigned long long)K);
  }
  return 0; }
