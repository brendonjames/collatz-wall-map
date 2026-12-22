/* Build 573: exact minimum circular gap of the projected W-chart cube C_n = { sum_(j<n) eps_j g_j mod 8^n }, g_j = -8^j 9^-(j+1) mod 8^n,
   i.e. the 2^n residues of starts that pass n W-tests (free run >= n + 1). Corners are generated in Gray order (one add or subtract per corner),
   sorted (u128, radix by OpenMP-parallel chunk sort + merge via qsort on the whole array), and the minimum circular gap is reported with
   both endpoints. Exact for n <= 40 (8^n < 2^120).  usage: mingap573 n  -> "n N gmin a b gap2nd count_at_min" */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int cmp(const void *x, const void *y){ u128 a = *(const u128*)x, b = *(const u128*)y; return a < b ? -1 : a > b; }
static void pr(u128 v){ char s[64]; int i = 63; s[i] = 0; if (!v) s[--i] = '0'; while (v){ s[--i] = '0' + (int)(v % 10); v /= 10; } printf("%s", s + i); }
int main(int argc, char **argv){
  int n = atoi(argv[1]); u128 q = (u128)1 << (3*n), msk = q - 1;
  /* g_j = -8^j * inv9^(j+1) mod q */
  u128 inv9 = 1; for (int i = 0; i < 130; i++) inv9 = inv9 * (2 - 9*inv9);   /* Newton: 9 inv9 = 1 mod 2^128 */
  u128 g[64]; u128 p8 = 1, pi = inv9;
  for (int j = 0; j < n; j++){ g[j] = (q - ((p8 * pi) & msk)) & msk; p8 *= 8; pi *= inv9; }
  size_t N = (size_t)1 << n; u128 *A = malloc(N * sizeof(u128)); u128 x = 0; A[0] = 0;
  for (size_t k = 1; k < N; k++){ size_t gray = k ^ (k >> 1), prev = (k-1) ^ ((k-1) >> 1); int j = __builtin_ctzll(gray ^ prev);
    x = (gray >> j & 1) ? ((x + g[j]) & msk) : ((x - g[j]) & msk); A[k] = x; }
  qsort(A, N, sizeof(u128), cmp);
  u128 best = (u128)-1, second = (u128)-1, ba = 0, bb = 0; u64 cnt = 0; int dup = 0;
  for (size_t k = 0; k < N; k++){ u128 a = A[k], b = (k + 1 < N) ? A[k+1] : A[0] + q; u128 gp = b - a; if (gp == 0) dup = 1;
    if (gp < best){ second = best; best = gp; ba = a; bb = b & msk; cnt = 1; } else if (gp == best) cnt++; else if (gp < second) second = gp; }
  printf("n %d N %zu dup %d gmin ", n, N, dup); pr(best); printf(" a "); pr(ba); printf(" b "); pr(bb); printf(" second "); pr(second); printf(" count %llu\n", cnt);
  return 0; }
