/* Build 487 E2: Build 456's inside join for three-bit weight 4, o = 2, stage A, with the clock-64 primes welded in.
     2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d),  a, b odd, c, d even, exactly one of i, j, k odd (mod 3 pin).
   Window a, b, c, d in [0, 2^K), 2-adic precision T = K + 2, pairs bucketed by value mod 2^T (all pairs are 4 mod 8).
   Lens 1 (inside the join, as 456 route B): (P + Q - E) mod 65537 in S1 (|S1| = 1761).  Implemented with a per-bucket
     counting sort of the right pairs by residue mod 65537, so each candidate pair is visited, not just counted.
   Lens 2: (P + Q - E) mod 65537*641 in J2 = joint reach (three powers 2^x, x mod 64, one odd).
   Lens 3: (P + Q - E) mod N3 = 65537*641*6700417 = (2^16+1)(2^32+1) in J3 (same tuples; 2^64 = 1 mod N3).
   usage: join487 K JSETFILE [a c b d i j k]  (JSETFILE: sorted J3 residues, one per line; plant as in 456)        */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define F 65537u
static const uint64_t M2 = 65537ull * 641ull, N3 = 65537ull * 641ull * 6700417ull;
static uint64_t mulm(uint64_t a, uint64_t b, uint64_t m){ return (unsigned __int128)a * b % m; }
static uint64_t pwm(uint64_t b, uint64_t e, uint64_t m){ uint64_t r = 1 % m; b %= m; while (e){ if (e & 1) r = mulm(r, b, m); b = mulm(b, b, m); e >>= 1; } return r; }
static int cmpu(const void *a, const void *b){ uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return x < y ? -1 : x > y; }
int main(int argc, char **argv){
  int K = atoi(argv[1]), T = K + 2; uint64_t W = 1ull << K, mask = (1ull << T) - 1;
  /* J3 from file; S1 and J2 derived */
  FILE *fj = fopen(argv[2], "r"); uint64_t *J3 = malloc(8 * 20000); int nj = 0; while (fscanf(fj, "%lu", &J3[nj]) == 1) nj++; fclose(fj);
  qsort(J3, nj, 8, cmpu);
  uint8_t *S1 = calloc(F, 1); uint8_t *J2 = calloc(M2 / 8 + 1, 1); uint32_t sv[4096]; int ns = 0;
  for (int t = 0; t < nj; t++){ uint32_t r = J3[t] % F; if (!S1[r]){ S1[r] = 1; sv[ns++] = r; } uint64_t r2 = J3[t] % M2; J2[r2 >> 3] |= 1 << (r2 & 7); }
  long n2 = 0; for (uint64_t x = 0; x < M2; x++) n2 += (J2[x >> 3] >> (x & 7)) & 1;
  int plant = argc > 3; uint64_t EF = 0, ET = 0, EN = 0, pa = 0, pc = 0, pb = 0, pd = 0;
  if (plant){ pa = atoll(argv[3]); pc = atoll(argv[4]); pb = atoll(argv[5]); pd = atoll(argv[6]); uint64_t i = atoll(argv[7]), j = atoll(argv[8]), k = atoll(argv[9]);
    EN = (pwm(3, pa, N3) + pwm(3, pb, N3) + pwm(3, pc, N3) + pwm(3, pd, N3) + 3 * N3 - pwm(2, i, N3) - pwm(2, j, N3) - pwm(2, k, N3)) % N3; EF = EN % F;
    uint64_t two = 0; if (i < 64) two += 1ull << i; if (j < 64) two += 1ull << j; if (k < 64) two += 1ull << k;
    ET = (pwm(3, pa, 1ull << 63) + pwm(3, pb, 1ull << 63) + pwm(3, pc, 1ull << 63) + pwm(3, pd, 1ull << 63) - two) & mask; }
  uint64_t NP = (W / 2) * (W / 2);
  uint64_t *pN = malloc(NP * 8); uint32_t *pt = malloc(NP * 4);
  uint64_t *n3 = malloc(W * 8), *t3 = malloc(W * 8);
  for (uint64_t e = 0; e < W; e++){ n3[e] = pwm(3, e, N3); t3[e] = pwm(3, e, 1ull << 63) & mask; }
  uint64_t idx = 0;
  for (uint64_t a = 1; a < W; a += 2) for (uint64_t c = 0; c < W; c += 2){ pN[idx] = (n3[a] + n3[c]) % N3; pt[idx] = (uint32_t)((t3[a] + t3[c]) & mask); idx++; }
  uint32_t NB = 1u << (T - 3);
  uint64_t *start = calloc(NB + 1, 8);
  for (uint64_t q = 0; q < NP; q++){ if ((pt[q] & 7) != 4){ fprintf(stderr, "pair not 4 mod 8\n"); return 1; } start[(pt[q] >> 3) + 1]++; }
  for (uint32_t b = 0; b < NB; b++) start[b + 1] += start[b];
  uint64_t *fill = malloc(NB * 8); memcpy(fill, start, NB * 8); uint64_t *bq = malloc(NP * 8);
  for (uint64_t q = 0; q < NP; q++) bq[fill[pt[q] >> 3]++] = pN[q];
  uint64_t *pstart = calloc(NB + 1, 8);
  for (uint64_t p = 0; p < NP; p++){ uint32_t need = (uint32_t)((ET - pt[p]) & mask); if ((need & 7) == 4) pstart[(need >> 3) + 1]++; }
  for (uint32_t b = 0; b < NB; b++) pstart[b + 1] += pstart[b];
  uint64_t *pfill = malloc(NB * 8); memcpy(pfill, pstart, NB * 8); uint32_t *pl = malloc(NP * 4);
  for (uint64_t p = 0; p < NP; p++){ uint32_t need = (uint32_t)((ET - pt[p]) & mask); if ((need & 7) == 4) pl[pfill[need >> 3]++] = (uint32_t)p; }
  double t0 = omp_get_wtime();
  uint64_t c1 = 0, c2 = 0, c3 = 0, probes = 0;
  #pragma omp parallel reduction(+:c1, c2, c3, probes)
  { uint32_t *head = malloc((F + 1) * 4); uint64_t *srt = malloc(8 * 65536 * 4);
    #pragma omp for schedule(dynamic, 4)
    for (uint32_t b = 0; b < NB; b++){
      uint64_t nb = start[b + 1] - start[b]; if (!nb) continue;
      if (nb > 65536 * 4){ srt = realloc(srt, 8 * nb); }
      memset(head, 0, (F + 1) * 4);
      for (uint64_t u = start[b]; u < start[b + 1]; u++) head[bq[u] % F + 1]++;
      for (uint32_t r = 0; r < F; r++) head[r + 1] += head[r];
      { uint32_t *hf = malloc(F * 4); memcpy(hf, head, F * 4); for (uint64_t u = start[b]; u < start[b + 1]; u++) srt[hf[bq[u] % F]++] = bq[u]; free(hf); }
      for (uint64_t v = pstart[b]; v < pstart[b + 1]; v++){
        uint64_t P = pN[pl[v]]; uint64_t base = (EN + N3 - P) % N3; uint32_t bf = base % F;
        for (int s = 0; s < ns; s++){ probes++; uint32_t r = sv[s] + bf; if (r >= F) r -= F;
          for (uint32_t z = head[r]; z < head[r + 1]; z++){ c1++;
            uint64_t x = srt[z] + N3 - base; if (x >= N3) x -= N3;      /* = P + Q - E mod N3 */
            uint64_t x2 = x % M2; if (!((J2[x2 >> 3] >> (x2 & 7)) & 1)) continue; c2++;
            if (bsearch(&x, J3, nj, 8, cmpu)) c3++; } } } }
    free(head); free(srt); }
  double tB = omp_get_wtime() - t0;
  printf("K %d T %d pairs/side %llu buckets %u E %s | |S1| %d of 65537, |J2| %ld of %llu, |J3| %d of %llu\n", K, T, (unsigned long long)NP, NB, plant ? "planted" : "0 (real)", ns, n2, (unsigned long long)M2, nj, (unsigned long long)N3);
  printf("probes %llu; candidates after 65537: %llu; after 65537*641: %llu; after 65537*641*6700417: %llu; %.2f s\n", (unsigned long long)probes, (unsigned long long)c1, (unsigned long long)c2, (unsigned long long)c3, tB);
  if (plant){ uint64_t P = (n3[pa] + n3[pc]) % N3, Q = (n3[pb] + n3[pd]) % N3; uint64_t x = (P + Q + N3 - EN) % N3;
    int ok = (((t3[pa] + t3[pc] + t3[pb] + t3[pd] - ET) & mask) == 0) && S1[x % F] && ((J2[(x % M2) >> 3] >> ((x % M2) & 7)) & 1) && bsearch(&x, J3, nj, 8, cmpu) != NULL;
    printf("planted pair passes all three lenses: %s\n", ok ? "yes" : "NO"); }
  return 0; }
