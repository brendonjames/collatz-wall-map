/* Build 456 E1/E2: inside-join 65537 bucketing for three-bit weight 4, o = 2, stage A (all free 2-exponents >= T):
     2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d),  a, b odd, c, d even, exactly one of i, j, k odd (mod 3 pin).
   Exponent window: a, b, c, d in [0, 2^K) as exact integers.  2-adic precision T = K + 2.  P = 3^a + 3^c, Q = 3^b + 3^d.
   Conditions on a pair (P, Q):  P + Q == E (mod 2^T)  and  (P + Q - E) mod 65537 in S, S = reach set of three signed powers
   +-2^e (e < 16) with exactly one odd e (|S| = 1761).  E = 0 is the real problem; E = planted offset for controls.
   Route A (filter after the join): for each P scan its 2-adic bucket of Q and test S membership.
   Route B (filter inside the join): per 2-adic bucket a count table over 65537 residues; each P probes only the |S| offsets.
   env NOA=1 skips route A (for large K).
   usage: join456 K [a c b d i j k]   (plant: exponents of a quadruple and free tuple; E = 3^a+3^b+3^c+3^d - 2^i-2^j-2^k)  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#define F 65537u
static uint32_t pw3F(uint64_t e){ uint64_t r = 1, b = 3; while (e){ if (e & 1) r = r * b % F; b = b * b % F; e >>= 1; } return r; }
static uint64_t pw3T(uint64_t e, uint64_t mask){ uint64_t r = 1, b = 3; while (e){ if (e & 1) r = r * b & mask; b = b * b & mask; e >>= 1; } return r; }
static uint32_t pw2F(uint64_t e){ uint64_t r = 1, b = 2; while (e){ if (e & 1) r = r * b % F; b = b * b % F; e >>= 1; } return r; }
static double now(){ struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
int main(int argc, char **argv){
  int K = atoi(argv[1]), T = K + 2; uint64_t W = 1ull << K, mask = (1ull << T) - 1;
  /* reach set S: three signed powers, exactly one odd exponent */
  static uint8_t inS[F]; memset(inS, 0, F); uint32_t sv[2048]; int ns = 0;
  for (int e1 = 0; e1 < 16; e1++) for (int s1 = 0; s1 < 2; s1++) for (int e2 = 0; e2 < 16; e2++) for (int s2 = 0; s2 < 2; s2++) for (int e3 = 0; e3 < 16; e3++) for (int s3 = 0; s3 < 2; s3++){
    if (((e1 & 1) + (e2 & 1) + (e3 & 1)) != 1) continue;
    int64_t v = (s1 ? -1 : 1) * (int64_t)(1 << e1) + (s2 ? -1 : 1) * (int64_t)(1 << e2) + (s3 ? -1 : 1) * (int64_t)(1 << e3);
    uint32_t r = (uint32_t)(((v % (int64_t)F) + F) % F); if (!inS[r]){ inS[r] = 1; sv[ns++] = r; } }
  /* plant */
  int plant = argc > 2; uint64_t EF = 0, ET = 0; uint64_t pa = 0, pc = 0, pb = 0, pd = 0;
  if (plant){
    pa = atoll(argv[2]); pc = atoll(argv[3]); pb = atoll(argv[4]); pd = atoll(argv[5]); uint64_t i = atoll(argv[6]), j = atoll(argv[7]), k = atoll(argv[8]);
    EF = ((uint64_t)pw3F(pa) + pw3F(pb) + pw3F(pc) + pw3F(pd) + 3ull * F - pw2F(i) - pw2F(j) - pw2F(k)) % F;
    uint64_t two = 0; if (i < 64) two += 1ull << i; if (j < 64) two += 1ull << j; if (k < 64) two += 1ull << k;   /* i, j, k >= T so these vanish mod 2^T when >= T */
    ET = (pw3T(pa, mask) + pw3T(pb, mask) + pw3T(pc, mask) + pw3T(pd, mask) - two) & mask; }
  /* pair table: a odd, c even, a, c < W */
  uint64_t NP = (W / 2) * (W / 2); uint32_t *pf = malloc(NP * 4); uint32_t *pt = malloc(NP * 4);
  uint32_t *f3 = malloc(W * 4); uint64_t *t3 = malloc(W * 8);
  for (uint64_t e = 0; e < W; e++){ f3[e] = pw3F(e); t3[e] = pw3T(e, mask); }
  uint64_t idx = 0;
  for (uint64_t a = 1; a < W; a += 2) for (uint64_t c = 0; c < W; c += 2){ pf[idx] = (f3[a] + f3[c]) % F; pt[idx] = (uint32_t)((t3[a] + t3[c]) & mask); idx++; }
  /* every pair is 4 mod 8; bucket by (value >> 3) & (2^(T-3) - 1) after checking 4 mod 8 */
  uint32_t NB = 1u << (T - 3);
  uint64_t *start = calloc(NB + 1, 8);
  for (uint64_t q = 0; q < NP; q++){ if ((pt[q] & 7) != 4){ fprintf(stderr, "pair not 4 mod 8\n"); return 1; } start[(pt[q] >> 3) + 1]++; }
  for (uint32_t b = 0; b < NB; b++) start[b + 1] += start[b];
  uint64_t *fill = malloc(NB * 8); memcpy(fill, start, NB * 8); uint32_t *bq = malloc(NP * 4);
  for (uint64_t q = 0; q < NP; q++) bq[fill[pt[q] >> 3]++] = pf[q];
  double t0 = now();
  /* route A */
  uint64_t candA = 0, probesA = 0; int noA = getenv("NOA") != NULL;
  for (uint64_t p = 0; p < (noA ? 0 : NP); p++){
    uint32_t need = (uint32_t)((ET - pt[p]) & mask); if ((need & 7) != 4) continue;
    uint32_t b = need >> 3; uint32_t base = (uint32_t)((EF + 2 * F - pf[p]) % F);    /* want (P + Q - E) mod F in S  <=>  Q - (E - P) in S */
    for (uint64_t u = start[b]; u < start[b + 1]; u++){ probesA++; uint32_t r = bq[u] + F - base; if (r >= F) r -= F; candA += inS[r]; } }
  double tA = now() - t0;
  /* route B: per bucket a 65537-count table, built bucket by bucket on the fly (P grouped by needed bucket) */
  t0 = now();
  uint64_t *pstart = calloc(NB + 1, 8); for (uint64_t p = 0; p < NP; p++){ uint32_t need = (uint32_t)((ET - pt[p]) & mask); if ((need & 7) == 4) pstart[(need >> 3) + 1]++; }
  for (uint32_t b = 0; b < NB; b++) pstart[b + 1] += pstart[b];
  uint64_t *pfill = malloc(NB * 8); memcpy(pfill, pstart, NB * 8); uint32_t *pl = malloc(NP * 4);
  for (uint64_t p = 0; p < NP; p++){ uint32_t need = (uint32_t)((ET - pt[p]) & mask); if ((need & 7) == 4) pl[pfill[need >> 3]++] = (uint32_t)p; }
  uint16_t *cnt = calloc(F, 2); uint64_t candB = 0, probesB = 0; int plantB = 0;
  for (uint32_t b = 0; b < NB; b++){
    for (uint64_t u = start[b]; u < start[b + 1]; u++) cnt[bq[u]]++;
    for (uint64_t v = pstart[b]; v < pstart[b + 1]; v++){
      uint32_t p = pl[v]; uint32_t base = (uint32_t)((EF + 2 * F - pf[p]) % F);
      for (int s = 0; s < ns; s++){ probesB++; uint32_t r = sv[s] + base; if (r >= F) r -= F; candB += cnt[r]; } }
    for (uint64_t u = start[b]; u < start[b + 1]; u++) cnt[bq[u]] = 0; }
  double tB = now() - t0;
  if (plant){   /* does the planted pair pass both conditions? */
    uint32_t P_f = (f3[pa] + f3[pc]) % F, Q_f = (f3[pb] + f3[pd]) % F; uint64_t P_t = (t3[pa] + t3[pc]) & mask, Q_t = (t3[pb] + t3[pd]) & mask;
    plantB = (((P_t + Q_t - ET) & mask) == 0) && inS[(P_f + Q_f + 2 * F - EF) % F]; }
  printf("K %d T %d |S| %d pairs/side %llu buckets %u (avg %.0f Q per bucket) E %s\n", K, T, ns, (unsigned long long)NP, NB, (double)NP / NB, plant ? "planted" : "0 (real)");
  printf("route A (filter after join): probes %llu candidates %llu  %.2f s\n", (unsigned long long)probesA, (unsigned long long)candA, tA);
  printf("route B (filter inside join): probes %llu candidates %llu  %.2f s  (work ratio A/B %.2f)\n", (unsigned long long)probesB, (unsigned long long)candB, tB, (double)probesA / probesB);
  if (!noA) printf("same candidate count: %s\n", candA == candB ? "yes" : "NO"); else printf("route A skipped (NOA)\n");
  if (plant) printf("planted pair passes: %s\n", plantB ? "yes" : "NO");
  return 0; }
