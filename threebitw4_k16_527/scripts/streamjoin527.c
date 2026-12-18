/* Build 527: 487's three-lens inside join for three-bit weight 4 (o = 2, stage A), segmented so the peak memory stays small.
     2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d),  a, b odd, c, d even, exactly one of i, j, k odd.
   Same lenses as join487.c: the 2-adic bucket (value mod 2^T, T = K + 2), then (P + Q - E) mod 65537 in S1 (1761 residues),
   mod 65537*641 in J2, mod N3 = 65537*641*6700417 in J3.  Same probe order inside a bucket (counting sort of the right pairs
   by residue mod 65537, every S1 offset probed), so the candidate counts are identical to 487's.
   What changed: 487 materialised all (W/2)^2 pairs of both sides (24 bytes each: 24 GB at K = 16).  Here the 2^(T-3) buckets are
   cut into NCH chunks.  For each chunk the pair space is re-enumerated twice (a cheap add per pair) and only the right pairs whose
   bucket is in the chunk, and the left pairs whose needed bucket is in the chunk, are kept: 16 bytes per kept pair.
   Every pair is (a, c) with a odd, c even; it is stored with its 32-bit index so survivors can be printed as (a, c, b, d).
   Chunks are processed in order; each finished chunk prints a CHUNK line, so a capped run is an exact partial certificate
   (every bucket in a printed chunk is completely joined).
   usage: streamjoin527 K JSETFILE NCH chunk_lo chunk_hi SURVFILE [a c b d i j k]                                              */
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
typedef struct { uint64_t N; uint32_t id; uint32_t pad; } pr;
int main(int argc, char **argv){
  int K = atoi(argv[1]), T = K + 2; uint64_t W = 1ull << K, mask = (1ull << T) - 1; int NCH = atoi(argv[3]); int c_lo = atoi(argv[4]), c_hi = atoi(argv[5]);
  FILE *fs = fopen(argv[6], "a");
  FILE *fj = fopen(argv[2], "r"); uint64_t *J3 = malloc(8 * 20000); int nj = 0; while (fscanf(fj, "%lu", &J3[nj]) == 1) nj++; fclose(fj);
  qsort(J3, nj, 8, cmpu);
  uint8_t *S1 = calloc(F, 1); uint8_t *J2 = calloc(M2 / 8 + 1, 1); uint32_t sv[4096]; int ns = 0;
  for (int t = 0; t < nj; t++){ uint32_t r = J3[t] % F; if (!S1[r]){ S1[r] = 1; sv[ns++] = r; } uint64_t r2 = J3[t] % M2; J2[r2 >> 3] |= 1 << (r2 & 7); }
  int plant = argc > 7; uint64_t EN = 0, ET = 0, pa = 0, pc = 0, pb = 0, pd = 0;
  if (plant){ pa = atoll(argv[7]); pc = atoll(argv[8]); pb = atoll(argv[9]); pd = atoll(argv[10]); uint64_t i = atoll(argv[11]), j = atoll(argv[12]), k = atoll(argv[13]);
    EN = (pwm(3, pa, N3) + pwm(3, pb, N3) + pwm(3, pc, N3) + pwm(3, pd, N3) + 3 * N3 - pwm(2, i, N3) - pwm(2, j, N3) - pwm(2, k, N3)) % N3;
    uint64_t two = 0; if (i < 64) two += 1ull << i; if (j < 64) two += 1ull << j; if (k < 64) two += 1ull << k;
    ET = (pwm(3, pa, 1ull << 63) + pwm(3, pb, 1ull << 63) + pwm(3, pc, 1ull << 63) + pwm(3, pd, 1ull << 63) - two) & mask; }
  uint64_t *n3 = malloc(W * 8), *t3 = malloc(W * 8);
  for (uint64_t e = 0; e < W; e++){ n3[e] = pwm(3, e, N3); t3[e] = pwm(3, e, 1ull << 63) & mask; }
  uint32_t NB = 1u << (T - 3); uint32_t CW = NB / NCH; uint64_t H = W / 2;
  uint64_t tot1 = 0, tot2 = 0, tot3 = 0, totp = 0; double T0 = omp_get_wtime(); size_t peak = 0;
  for (int ch = c_lo; ch < c_hi; ch++){
    uint32_t b0 = ch * CW, b1 = (ch + 1) * CW; double tc = omp_get_wtime();
    /* pass 1: counts per bucket in the chunk (right side by own bucket, left side by needed bucket) */
    uint64_t *rs = calloc(CW + 1, 8), *ls = calloc(CW + 1, 8);
    for (uint64_t a = 1; a < W; a += 2) for (uint64_t c = 0; c < W; c += 2){ uint64_t t = (t3[a] + t3[c]) & mask; uint32_t b = (uint32_t)(t >> 3);
        if (b >= b0 && b < b1) rs[b - b0 + 1]++;
        uint64_t need = (ET - t) & mask; if ((need & 7) == 4){ uint32_t bn = (uint32_t)(need >> 3); if (bn >= b0 && bn < b1) ls[bn - b0 + 1]++; } }
    for (uint32_t b = 0; b < CW; b++){ rs[b + 1] += rs[b]; ls[b + 1] += ls[b]; }
    pr *R = malloc(sizeof(pr) * (rs[CW] + 1)), *Lf = malloc(sizeof(pr) * (ls[CW] + 1));
    size_t mem = sizeof(pr) * (rs[CW] + ls[CW]); if (mem > peak) peak = mem;
    uint64_t *rf = malloc(8 * CW), *lf = malloc(8 * CW); memcpy(rf, rs, 8 * CW); memcpy(lf, ls, 8 * CW);
    for (uint64_t a = 1; a < W; a += 2) for (uint64_t c = 0; c < W; c += 2){ uint64_t t = (t3[a] + t3[c]) & mask; uint32_t b = (uint32_t)(t >> 3);
        uint32_t id = (uint32_t)((a >> 1) * H + (c >> 1)); uint64_t N = n3[a] + n3[c]; if (N >= N3) N -= N3;
        if (b >= b0 && b < b1){ pr *q = &R[rf[b - b0]++]; q->N = N; q->id = id; }
        uint64_t need = (ET - t) & mask; if ((need & 7) == 4){ uint32_t bn = (uint32_t)(need >> 3); if (bn >= b0 && bn < b1){ pr *q = &Lf[lf[bn - b0]++]; q->N = N; q->id = id; } } }
    uint64_t c1 = 0, c2 = 0, c3 = 0, probes = 0;
    #pragma omp parallel reduction(+:c1, c2, c3, probes)
    { uint32_t *head = malloc((F + 1) * 4); uint32_t *hf = malloc(F * 4); pr *srt = malloc(sizeof(pr) * 65536 * 4); uint64_t cap = 65536 * 4;
      #pragma omp for schedule(dynamic, 4)
      for (uint32_t bb = 0; bb < CW; bb++){
        uint64_t nb = rs[bb + 1] - rs[bb]; if (!nb) continue;
        if (nb > cap){ cap = nb; srt = realloc(srt, sizeof(pr) * cap); }
        memset(head, 0, (F + 1) * 4);
        for (uint64_t u = rs[bb]; u < rs[bb + 1]; u++) head[R[u].N % F + 1]++;
        for (uint32_t r = 0; r < F; r++) head[r + 1] += head[r];
        memcpy(hf, head, F * 4); for (uint64_t u = rs[bb]; u < rs[bb + 1]; u++) srt[hf[R[u].N % F]++] = R[u];
        for (uint64_t v = ls[bb]; v < ls[bb + 1]; v++){
          uint64_t P = Lf[v].N; uint64_t base = (EN + N3 - P) % N3; uint32_t bf = base % F;
          for (int s = 0; s < ns; s++){ probes++; uint32_t r = sv[s] + bf; if (r >= F) r -= F;
            for (uint32_t z = head[r]; z < head[r + 1]; z++){ c1++;
              uint64_t x = srt[z].N + N3 - base; if (x >= N3) x -= N3;
              uint64_t x2 = x % M2; if (!((J2[x2 >> 3] >> (x2 & 7)) & 1)) continue; c2++;
              if (bsearch(&x, J3, nj, 8, cmpu)){ c3++;
                uint32_t il = Lf[v].id, ir = srt[z].id;
                #pragma omp critical
                fprintf(fs, "SURV %llu %llu %llu %llu x %llu\n", (unsigned long long)(2 * (il / H) + 1), (unsigned long long)(2 * (il % H)), (unsigned long long)(2 * (ir / H) + 1), (unsigned long long)(2 * (ir % H)), (unsigned long long)x); } } } } }
      free(head); free(hf); free(srt); }
    tot1 += c1; tot2 += c2; tot3 += c3; totp += probes;
    printf("CHUNK %d/%d buckets %u..%u right %llu left %llu probes %llu after65537 %llu after641 %llu after6700417 %llu  %.1fs (total %.1fs)\n", ch, NCH, b0, b1 - 1,
      (unsigned long long)rs[CW], (unsigned long long)ls[CW], (unsigned long long)probes, (unsigned long long)c1, (unsigned long long)c2, (unsigned long long)c3, omp_get_wtime() - tc, omp_get_wtime() - T0);
    fflush(stdout); fflush(fs);
    free(R); free(Lf); free(rs); free(ls); free(rf); free(lf);
  }
  printf("K %d T %d pairs/side %llu buckets %u chunks %d..%d of %d | probes %llu; candidates after 65537: %llu; after 65537*641: %llu; after 65537*641*6700417: %llu; peak pair memory %.2f GB; %.2f s\n",
    K, T, (unsigned long long)(H * H), NB, c_lo, c_hi - 1, NCH, (unsigned long long)totp, (unsigned long long)tot1, (unsigned long long)tot2, (unsigned long long)tot3, peak / 1e9, omp_get_wtime() - T0);
  if (plant){ uint64_t P = (n3[pa] + n3[pc]) % N3, Q = (n3[pb] + n3[pd]) % N3; uint64_t x = (P + Q + N3 - EN) % N3;
    int ok = (((t3[pa] + t3[pc] + t3[pb] + t3[pd] - ET) & mask) == 0) && S1[x % F] && ((J2[(x % M2) >> 3] >> ((x % M2) & 7)) & 1) && bsearch(&x, J3, nj, 8, cmpu) != NULL;
    printf("planted pair passes all three lenses: %s\n", ok ? "yes" : "NO"); }
  fclose(fs); return 0; }
