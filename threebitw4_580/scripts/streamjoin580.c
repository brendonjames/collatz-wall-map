/* Build 580: 548's engine, copied, with ONE marked change: the 2-adic target ET can be set from the environment (ET580 = an integer;
   it is reduced mod 2^T).  548 only set ET in plant mode (ET = 0 otherwise).  Stage B of the same shape needs ET = the "small part"
   2^i (one small exponent) or 2^i + 2^j (two small exponents), with the matching J3 set of 2^i + 2^j + 2^k mod N3 given in JSETFILE.
   Nothing else is touched: every count is produced by the same code path.
   --- 548's header follows --- */
/* Build 548: 527's segmented join (copied read-only), made faster without touching what is counted:
   (a) both pair walks of a chunk run on all threads (atomic bucket counters / slot claims; the order inside a bucket changes, the
       counting sort by residue mod 65537 makes every count order-independent);
   (b) the 641 lens without touching x: inside a probe the residue x mod 65537 is already known (it is the S1 offset sv[s]), so by
       the remainder theorem for coprime moduli  x mod 65537*641 in J2  <=>  x mod 641 in A_s = { y mod 641 : y in J3, y = sv[s] mod 65537 }.
       x mod 641 = (N_right mod 641) - (base mod 641) (N3 is a multiple of 641), with N_right mod 641 stored in the pair's spare field.
       A_s is a 641-bit mask (81 bytes), so the test is one subtraction and one bit test, with no 64-bit division and no random read
       of the 5 MB J2 table; the counts are identical by construction;
   (c) the J3 membership test by an open-addressing hash instead of a binary search;
   (d) a single run can take a chunk list (chunk_lo..chunk_hi) and prints a CHUNK line per finished chunk, as before.
   Profiling note: at K = 16 a chunk spends ~2.95e10 probes and ~1.48e10 candidate checks in the join, against 2 x 2^30 cheap adds
   in the two pair walks, so the walks are not the bottleneck; a disk partition of the pair space would not change the run time much.
   --- 527's header follows ---
   Build 527: 487's three-lens inside join for three-bit weight 4 (o = 2, stage A), segmented so the peak memory stays small.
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
   usage: streamjoin548 K JSETFILE NCH chunk_lo chunk_hi SURVFILE [a c b d i j k]                                              */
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
static uint64_t *JH; static uint64_t JHM;
static inline uint64_t jh(uint64_t x){ x ^= x >> 31; x *= 0x9E3779B97F4A7C15ull; x ^= x >> 29; return x; }
static void jput(uint64_t v){ uint64_t h = jh(v) & JHM; while (JH[h] != ~0ull && JH[h] != v) h = (h + 1) & JHM; JH[h] = v; }
static inline int jget(uint64_t v){ uint64_t h = jh(v) & JHM; while (JH[h] != ~0ull){ if (JH[h] == v) return 1; h = (h + 1) & JHM; } return 0; }
static double INVM2;
typedef struct { uint64_t base; uint32_t bf, b641, id, pad; } lp;
static int cmplp(const void *a, const void *b){ uint32_t x = ((const lp *)a)->bf, y = ((const lp *)b)->bf; return x < y ? -1 : x > y; }
static inline uint64_t modM2(uint64_t x){ uint64_t q = (uint64_t)((double)x * INVM2); int64_t r = (int64_t)(x - q * M2); while (r < 0) r += (int64_t)M2; while (r >= (int64_t)M2) r -= (int64_t)M2; return (uint64_t)r; }
int main(int argc, char **argv){
  int K = atoi(argv[1]), T = K + 2; uint64_t W = 1ull << K, mask = (1ull << T) - 1; int NCH = atoi(argv[3]); int c_lo = atoi(argv[4]), c_hi = atoi(argv[5]);
  FILE *fs = fopen(argv[6], "a");
  FILE *fj = fopen(argv[2], "r"); uint64_t *J3 = malloc(8 * 20000); int nj = 0; while (fscanf(fj, "%lu", &J3[nj]) == 1) nj++; fclose(fj);
  qsort(J3, nj, 8, cmpu);
  JHM = 1; while (JHM < 4ull * nj) JHM <<= 1; JH = malloc(8 * JHM); memset(JH, 0xff, 8 * JHM); JHM--; for (int t = 0; t < nj; t++) jput(J3[t]);
  INVM2 = 1.0 / (double)M2;
  uint64_t (*A641)[11] = NULL;   /* filled once S1/sv are known */
  uint8_t *S1 = calloc(F, 1); uint8_t *J2 = calloc(M2 / 8 + 1, 1); uint32_t sv[4096]; int ns = 0;
  for (int t = 0; t < nj; t++){ uint32_t r = J3[t] % F; if (!S1[r]){ S1[r] = 1; sv[ns++] = r; } uint64_t r2 = J3[t] % M2; J2[r2 >> 3] |= 1 << (r2 & 7); }
  A641 = calloc(ns, sizeof *A641);
  { int *sidx = malloc(sizeof(int) * F); for (int t = 0; t < ns; t++) sidx[sv[t]] = t;
    for (int t = 0; t < nj; t++){ int si = sidx[J3[t] % F]; uint32_t m = J3[t] % 641; A641[si][m >> 6] |= 1ull << (m & 63); } free(sidx); }
  int plant = argc > 7; uint64_t EN = 0, ET = 0, pa = 0, pc = 0, pb = 0, pd = 0;
  if (plant){ pa = atoll(argv[7]); pc = atoll(argv[8]); pb = atoll(argv[9]); pd = atoll(argv[10]); uint64_t i = atoll(argv[11]), j = atoll(argv[12]), k = atoll(argv[13]);
    EN = (pwm(3, pa, N3) + pwm(3, pb, N3) + pwm(3, pc, N3) + pwm(3, pd, N3) + 3 * N3 - pwm(2, i, N3) - pwm(2, j, N3) - pwm(2, k, N3)) % N3;
    uint64_t two = 0; if (i < 64) two += 1ull << i; if (j < 64) two += 1ull << j; if (k < 64) two += 1ull << k;
    ET = (pwm(3, pa, 1ull << 63) + pwm(3, pb, 1ull << 63) + pwm(3, pc, 1ull << 63) + pwm(3, pd, 1ull << 63) - two) & mask; }
  { const char *ev = getenv("ET580"); if (ev && !plant) ET = strtoull(ev, NULL, 10) & mask; }   /* Build 580 change */
  uint64_t *n3 = malloc(W * 8), *t3 = malloc(W * 8);
  for (uint64_t e = 0; e < W; e++){ n3[e] = pwm(3, e, N3); t3[e] = pwm(3, e, 1ull << 63) & mask; }
  uint32_t NB = 1u << (T - 3); uint32_t CW = NB / NCH; uint64_t H = W / 2;
  uint64_t tot1 = 0, tot2 = 0, tot3 = 0, totp = 0; double T0 = omp_get_wtime(); size_t peak = 0;
  for (int ch = c_lo; ch < c_hi; ch++){
    uint32_t b0 = ch * CW, b1 = (ch + 1) * CW; double tc = omp_get_wtime();
    /* pass 1: counts per bucket in the chunk (right side by own bucket, left side by needed bucket) */
    uint64_t *rs = calloc(CW + 1, 8), *ls = calloc(CW + 1, 8);
    #pragma omp parallel for schedule(dynamic, 64)
    for (uint64_t a = 1; a < W; a += 2) for (uint64_t c = 0; c < W; c += 2){ uint64_t t = (t3[a] + t3[c]) & mask; uint32_t b = (uint32_t)(t >> 3);
        if (b >= b0 && b < b1) __atomic_fetch_add(&rs[b - b0 + 1], 1, __ATOMIC_RELAXED);
        uint64_t need = (ET - t) & mask; if ((need & 7) == 4){ uint32_t bn = (uint32_t)(need >> 3); if (bn >= b0 && bn < b1) __atomic_fetch_add(&ls[bn - b0 + 1], 1, __ATOMIC_RELAXED); } }
    for (uint32_t b = 0; b < CW; b++){ rs[b + 1] += rs[b]; ls[b + 1] += ls[b]; }
    pr *R = malloc(sizeof(pr) * (rs[CW] + 1)), *Lf = malloc(sizeof(pr) * (ls[CW] + 1));
    size_t mem = sizeof(pr) * (rs[CW] + ls[CW]); if (mem > peak) peak = mem;
    uint64_t *rf = malloc(8 * CW), *lf = malloc(8 * CW); memcpy(rf, rs, 8 * CW); memcpy(lf, ls, 8 * CW);
    #pragma omp parallel for schedule(dynamic, 64)
    for (uint64_t a = 1; a < W; a += 2) for (uint64_t c = 0; c < W; c += 2){ uint64_t t = (t3[a] + t3[c]) & mask; uint32_t b = (uint32_t)(t >> 3);
        uint32_t id = (uint32_t)((a >> 1) * H + (c >> 1)); uint64_t N = n3[a] + n3[c]; if (N >= N3) N -= N3;
        if (b >= b0 && b < b1){ pr *q = &R[__atomic_fetch_add(&rf[b - b0], 1, __ATOMIC_RELAXED)]; q->N = N; q->id = id; q->pad = (uint32_t)(N % 641); }
        uint64_t need = (ET - t) & mask; if ((need & 7) == 4){ uint32_t bn = (uint32_t)(need >> 3); if (bn >= b0 && bn < b1){ pr *q = &Lf[__atomic_fetch_add(&lf[bn - b0], 1, __ATOMIC_RELAXED)]; q->N = N; q->id = id; } } }
    uint64_t c1 = 0, c2 = 0, c3 = 0, probes = 0;
    #pragma omp parallel reduction(+:c1, c2, c3, probes)
    { uint64_t lcap = 65536; lp *lv = malloc(sizeof(lp) * lcap); uint64_t pcap = 65536 * 4; uint16_t *p6 = malloc(2 * pcap); uint32_t *head = malloc((F + 1) * 4); uint32_t *hf = malloc(F * 4); pr *srt = malloc(sizeof(pr) * 65536 * 4); uint64_t cap = 65536 * 4;
      #pragma omp for schedule(dynamic, 4)
      for (uint32_t bb = 0; bb < CW; bb++){
        uint64_t nb = rs[bb + 1] - rs[bb]; if (!nb) continue;
        if (nb > cap){ cap = nb; srt = realloc(srt, sizeof(pr) * cap); }
        memset(head, 0, (F + 1) * 4);
        for (uint64_t u = rs[bb]; u < rs[bb + 1]; u++) head[R[u].N % F + 1]++;
        for (uint32_t r = 0; r < F; r++) head[r + 1] += head[r];
        memcpy(hf, head, F * 4); for (uint64_t u = rs[bb]; u < rs[bb + 1]; u++) srt[hf[R[u].N % F]++] = R[u];
        if (nb > pcap){ pcap = nb; p6 = realloc(p6, 2 * pcap); } for (uint64_t u = 0; u < nb; u++) p6[u] = (uint16_t)srt[u].pad;   /* compact copy of N mod 641 */
        /* (e) loop order: left pairs of the bucket sorted by base mod 65537, offsets outer.  For a fixed offset the probed residues
           sv[s] + bf then climb monotonically (one wrap), so head[] is read as a stream instead of at random.  Same set of
           (left pair, offset) probes, so the same counts. */
        uint64_t nl = ls[bb + 1] - ls[bb]; if (!nl) continue;
        if (nl > lcap){ lcap = nl; lv = realloc(lv, sizeof(lp) * lcap); }
        for (uint64_t v = 0; v < nl; v++){ uint64_t P = Lf[ls[bb] + v].N; uint64_t base = (EN + N3 - P) % N3;
          lv[v].base = base; lv[v].bf = (uint32_t)(base % F); lv[v].b641 = (uint32_t)(base % 641); lv[v].id = Lf[ls[bb] + v].id; }
        qsort(lv, nl, sizeof(lp), cmplp);
        for (int s = 0; s < ns; s++){ const uint64_t *As = A641[s]; uint32_t sv_ = sv[s];
          for (uint64_t v = 0; v < nl; v++){ probes++; uint32_t r = sv_ + lv[v].bf; if (r >= F) r -= F;
            uint32_t z1 = head[r + 1], z0 = head[r]; if (z0 == z1) continue; c1 += z1 - z0; uint32_t b641 = lv[v].b641; uint64_t base = lv[v].base;
            for (uint32_t z = z0; z < z1; z++){
              uint32_t m = p6[z] + 641 - b641; if (m >= 641) m -= 641;
              if (!((As[m >> 6] >> (m & 63)) & 1)) continue; c2++;
              uint64_t x = srt[z].N + N3 - base; if (x >= N3) x -= N3;
              if (jget(x)){ c3++;
                uint32_t il = lv[v].id, ir = srt[z].id;
                #pragma omp critical
                fprintf(fs, "SURV %llu %llu %llu %llu x %llu\n", (unsigned long long)(2 * (il / H) + 1), (unsigned long long)(2 * (il % H)), (unsigned long long)(2 * (ir / H) + 1), (unsigned long long)(2 * (ir % H)), (unsigned long long)x); } } } } }
      free(head); free(hf); free(srt); free(lv); free(p6); }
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
