/* Build 523: key-lock meet-in-the-middle cone with an a + b split (a up to 6), for s = a + b up to 11.
   Same job and same input format as ray16_483/scripts/cone483.c:
   find every (e, X), e < 2L, X a multiset of s exponents in [0, L), with  sum_{x in X} 3^x = Q_e (mod K).
   Changes: the STORED side is the a-multisets, kept as a 32-bit fingerprint of the sum + a 32-bit RANK (combinatorial number system
   on c_i = x_i + i), 8 bytes per slot and no explicit multiset table, so a = 5 fits at L = 144 (5.8e8 entries, 2^30 slots = 8 GiB);
   the streamed side is the b-multisets, each looked up for every e.  A fingerprint match is unranked and re-checked exactly mod K and
   on the in-engine filters, so the search stays complete and exact.
   usage: cone523 infile a > hits          (hits: "e x_1 .. x_s", one line per (split-)hit; the driver deduplicates) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <sys/mman.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef uint64_t u64; typedef uint32_t u32;
static int L, S, AS, BS; static u64 K, pw[400], Q[800];
static int NF; static u64 FP[32]; static long FH[32]; static u64 *FHv[32]; static u64 Fpw[32][400], Fbase[32][800];
static u64 BIN[420][8];
static inline u64 addm(u64 a, u64 b){ u64 c = a + b; return c >= K ? c - K : c; }
static inline u64 mix(u64 x){ x ^= x >> 31; x *= 0x9E3779B97F4A7C15ULL; x ^= x >> 29; x *= 0xBF58476D1CE4E5B9ULL; x ^= x >> 32; return x; }
static inline u32 fpr(u64 s){ u32 f = (u32)(mix(s ^ 0x5bd1e995ULL) >> 17); return f | 1; }
static int passes(int e, const int *X, int n){ for (int f = 0; f < NF; f++){ u64 p = FP[f]; u128 t = Fbase[f][e] + 16 * (u128)p; for (int i = 0; i < n; i++) t -= Fpw[f][X[i]]; u64 v = (u64)(t % p);
    long lo = 0, hi = FH[f]; while (lo < hi){ long md = (lo + hi) / 2; if (FHv[f][md] < v) lo = md + 1; else hi = md; } if (lo == FH[f] || FHv[f][lo] != v) return 0; } return 1; }
static void unrank(u64 r, int a, int *x){ /* colex unrank of a combination c_0 < .. < c_{a-1} of {0..L+a-2}; x_i = c_i - i */
  for (int i = a - 1; i >= 0; i--){ int c = i; while (BIN[c + 1][i + 1] <= r) c++; r -= BIN[c][i + 1]; x[i] = c - i; } }
static u32 *HF, *HR; static u64 HM;
int main(int argc, char **argv){
  FILE *f = fopen(argv[1], "r"); AS = atoi(argv[2]);
  if (fscanf(f, "%d %d %lu", &L, &S, &K) != 3) return 1; BS = S - AS;
  for (int i = 0; i < L; i++) if (fscanf(f, "%lu", &pw[i]) != 1) return 1;
  for (int i = 0; i < 2 * L; i++) if (fscanf(f, "%lu", &Q[i]) != 1) return 1;
  if (fscanf(f, "%d", &NF) != 1) NF = 0;
  for (int k = 0; k < NF; k++){ if (fscanf(f, "%lu %ld", &FP[k], &FH[k]) != 2) return 1; FHv[k] = malloc(8 * FH[k]);
    for (long i = 0; i < FH[k]; i++) if (fscanf(f, "%lu", &FHv[k][i]) != 1) return 1;
    for (int i = 0; i < L; i++) if (fscanf(f, "%lu", &Fpw[k][i]) != 1) return 1;
    for (int i = 0; i < 2 * L; i++) if (fscanf(f, "%lu", &Fbase[k][i]) != 1) return 1; }
  fclose(f);
  for (int n = 0; n < 420; n++){ BIN[n][0] = 1; for (int k = 1; k < 8; k++) BIN[n][k] = n ? BIN[n-1][k-1] + BIN[n-1][k] : 0; }
  u64 nA = BIN[L + AS - 1][AS], nB = BIN[L + BS - 1][BS];
  HM = 1; while (HM < nA + nA / 2) HM <<= 1;
  HF = mmap(NULL, HM * 4, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0); HR = mmap(NULL, HM * 4, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
  double t0 = omp_get_wtime();
  /* build: every a-multiset by rank, in parallel chunks (unrank the chunk start, then step the multiset) */
  long nch = 4096;
  #pragma omp parallel for schedule(dynamic, 1)
  for (long ch = 0; ch < nch; ch++){
    u64 r0 = nA * ch / nch, r1 = nA * (ch + 1) / nch; if (r0 >= r1) continue;
    int x[8]; unrank(r0, AS, x);
    for (u64 r = r0; r < r1; r++){
      u64 s = 0; for (int i = 0; i < AS; i++) s = addm(s, pw[x[i]]);
      u64 h = mix(s) & (HM - 1); u32 fp = fpr(s);
      while (1){ u32 cur = HF[h]; if (cur == 0 && __sync_bool_compare_and_swap(&HF[h], 0, fp)){ HR[h] = (u32)r; break; } h = (h + 1) & (HM - 1); }
      /* next multiset in colex order of c: increase the lowest position that can grow */
      int i = 0; while (i < AS - 1 && x[i] + 1 > x[i + 1]) i++;
      if (i < AS - 1 || x[AS - 1] + 1 < L){ x[i]++; for (int j = 0; j < i; j++) x[j] = 0; } } }
  double t1 = omp_get_wtime();
  /* stream: every b-multiset, every e */
  long hits = 0, fpm = 0;
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:hits, fpm)
  for (long ch = 0; ch < nch; ch++){
    u64 r0 = nB * ch / nch, r1 = nB * (ch + 1) / nch; if (r0 >= r1) continue;
    int y[8]; if (BS) unrank(r0, BS, y);
    for (u64 r = r0; r < r1; r++){
      u64 sb = 0; for (int i = 0; i < BS; i++) sb = addm(sb, pw[y[i]]);
      for (int e = 0; e < 2 * L; e++){
        u64 t = Q[e] >= sb ? Q[e] - sb : Q[e] + K - sb; u64 h = mix(t) & (HM - 1); u32 fp = fpr(t);
        while (HF[h]){
          if (HF[h] == fp){ fpm++; int X[16]; unrank(HR[h], AS, X); u64 s = 0; for (int i = 0; i < AS; i++) s = addm(s, pw[X[i]]);
            if (s == t){ for (int i = 0; i < BS; i++) X[AS + i] = y[i];
              if (passes(e, X, S)){
                #pragma omp critical
                { printf("%d", e); for (int i = 0; i < S; i++) printf(" %d", X[i]); printf("\n"); }
                hits++; } } }
          h = (h + 1) & (HM - 1); } }
      if (BS){ int i = 0; while (i < BS - 1 && y[i] + 1 > y[i + 1]) i++; if (i < BS - 1 || y[BS - 1] + 1 < L){ y[i]++; for (int j = 0; j < i; j++) y[j] = 0; } } } }
  double t2 = omp_get_wtime();
  fprintf(stderr, "L %d s %d split %d+%d: A %lu (slots %lu) B %lu lookups %lu fp-matches %ld hits %ld build %.1fs join %.1fs\n",
          L, S, AS, BS, (unsigned long)nA, (unsigned long)HM, (unsigned long)nB, (unsigned long)(nB * 2 * L), fpm, hits, t1 - t0, t2 - t1);
  return 0; }
