/* Build 457 E1: stage A scout for six-bit weight 3 with FIVE free powers of 2 (all >= 18):
     1 + 2^x1 + ... + 2^x5 = 3^a + 3^b + 3^c,  a, b, c odd (mod 8 pin), odd count among x in {0, 3} (mod 3 pin).
   Cells: unordered odd pairs {a <= b} mod 2^16; c = gamma (mod 2^16) from 3^gamma == 1 - 3^a - 3^b (mod 2^18).
   Stage 1: each prime alone, v = 3^a + 3^b + 3^c - 1 (mod p) must lie in the 5-term reach set of p under the mask
            (p = 65537, 257, 5, 17, 41, 193: 3-clock | 2^16 [for 41: 8; 193: 16], 2-clock | 480).
   Stage 2 (joint, clock 32, M = 5*17*257*65537): meet in the middle, ordered 3-tuples (32768) on the left, 2-tuples hashed
            (1024) on the right; a cell survives if some 5-tuple mod 32 with the parity mask hits v mod M.
   Sampling: only a = 1 + 2*STEP*t (all b >= a).  Prints per-stage counts for the sampled cells.
   usage: stageA457 STEP                                                                                    */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define T16 65536u
static uint64_t pw(uint64_t b, uint64_t e, uint64_t m){ uint64_t r = 1 % m; b %= m; while (e){ if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
static uint32_t ordr(uint32_t g, uint32_t p){ uint32_t o = 1; uint64_t x = g % p; while (x != 1){ x = x * g % p; o++; } return o; }
#define NPR 6
static const uint32_t PR[NPR] = {65537, 257, 5, 17, 41, 193};
static uint8_t *REACH[NPR];
static const uint64_t MM = 1431655765ULL;
int main(int argc, char **argv){
  int STEP = atoi(argv[1]);
  /* reach sets per prime: 5 terms 2^x, x mod o2, odd count in {0, 3} (x parity = x mod 2 since o2 even) */
  for (int ip = 0; ip < NPR; ip++){
    uint32_t p = PR[ip], o2 = ordr(2, p); REACH[ip] = calloc(p, 1);
    /* DP over (count, odd count) */
    uint8_t *cur[6][6]; for (int t = 0; t < 6; t++) for (int o = 0; o < 6; o++) cur[t][o] = calloc(p, 1);
    cur[0][0][0] = 1;
    for (int t = 1; t <= 5; t++) for (int o = 0; o <= t; o++){
      for (uint32_t x = 0; x < o2; x++){ int od = x & 1; if (od && o == 0) continue; if (!od && o == t) continue;
        uint8_t *src = cur[t - 1][o - od]; uint32_t s = (uint32_t)pw(2, x, p);
        for (uint32_t r = 0; r < p; r++) if (src[r]) cur[t][o][(r + s) % p] = 1; } }
    uint32_t n = 0; for (uint32_t r = 0; r < p; r++){ REACH[ip][r] = cur[5][0][r] | cur[5][3][r]; n += REACH[ip][r]; }
    printf("prime %u: 2-clock %u, 3-clock %u, 5-term reach (o in {0,3}) %u / %u\n", p, o2, ordr(3, p), n, p);
  }
  /* 2-adic log table mod 2^18 for 3^gamma, gamma mod 2^16 */
  uint32_t M18 = 1u << 18; int32_t *LOG = malloc(sizeof(int32_t) * M18); for (uint32_t r = 0; r < M18; r++) LOG[r] = -1;
  { uint64_t x = 1; for (uint32_t g = 0; g < T16; g++){ LOG[x] = g; x = x * 3 % M18; } }
  uint32_t *P3[NPR]; for (int ip = 0; ip < NPR; ip++){ uint32_t o3 = ordr(3, PR[ip]); P3[ip] = malloc(4 * T16); for (uint32_t e = 0; e < T16; e++) P3[ip][e] = (uint32_t)pw(3, e % o3, PR[ip]); }
  uint32_t *P318 = malloc(4 * T16); { uint64_t x = 1; for (uint32_t e = 0; e < T16; e++){ P318[e] = (uint32_t)x; x = x * 3 % M18; } }
  uint64_t *P3M = malloc(8 * T16); { uint64_t x = 1; for (uint32_t e = 0; e < T16; e++){ P3M[e] = x; x = x * 3 % MM; } }
  /* joint tables: left ordered 3-tuples, right 2-tuples, odd counts tracked */
  uint64_t P2M[32]; for (int t = 0; t < 32; t++) P2M[t] = pw(2, t, MM);
  static uint64_t LV[32768]; static uint8_t LO[32768];
  for (int q = 0; q < 32768; q++){ int x0 = q & 31, x1 = (q >> 5) & 31, x2 = q >> 10; LV[q] = (P2M[x0] + P2M[x1] + P2M[x2]) % MM; LO[q] = (x0 & 1) + (x1 & 1) + (x2 & 1); }
  int HS = 4096; uint64_t *HV = malloc(8 * HS); int *HO = malloc(4 * HS); int *HK = malloc(4 * HS); for (int t = 0; t < HS; t++) HK[t] = -1;
  for (int q = 0; q < 1024; q++){ int y0 = q & 31, y1 = q >> 5; uint64_t s = (P2M[y0] + P2M[y1]) % MM; uint32_t h = (uint32_t)(s * 2654435761u) & (HS - 1);
    while (HK[h] >= 0) h = (h + 1) & (HS - 1); HK[h] = q; HV[h] = s; HO[h] = (y0 & 1) + (y1 & 1); }
  long long cells = 0, s1 = 0, joint = 0, kill[NPR] = {0}, njt = 0;
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:cells, s1, joint, njt)
  for (uint32_t a = 1; a < T16; a += 2 * STEP){
    long long lk[NPR] = {0};
    for (uint32_t b = a; b < T16; b += 2){
      cells++;
      uint32_t R = (uint32_t)((1 + 2ull * M18 - P318[a] - P318[b]) % M18); int32_t g = LOG[R]; if (g < 0){ continue; }
      uint32_t c = (uint32_t)g; int dead = 0;
      for (int ip = 0; ip < NPR && !dead; ip++){ uint32_t p = PR[ip]; uint32_t v = (uint32_t)(((uint64_t)P3[ip][a] + P3[ip][b] + P3[ip][c] + p - 1) % p); if (!REACH[ip][v]){ dead = 1; lk[ip]++; } }
      if (dead) continue; s1++;
      uint64_t v = (P3M[a] + P3M[b] + P3M[c] + MM - 1) % MM; int alive = 0; long long nt = 0;
      for (int q = 0; q < 32768 && !alive; q++){ uint64_t need = (v + MM - LV[q]) % MM; uint32_t h = (uint32_t)(need * 2654435761u) & (HS - 1);
        while (HK[h] >= 0){ if (HV[h] == need){ int o = LO[q] + HO[h]; if (o == 0 || o == 3){ alive = 1; nt++; break; } } h = (h + 1) & (HS - 1); } }
      if (alive){ joint++; njt += nt; } }
    #pragma omp critical
    for (int ip = 0; ip < NPR; ip++) kill[ip] += lk[ip];
  }
  printf("STEP %d: sampled cells %lld; killed alone by", STEP, cells); for (int ip = 0; ip < NPR; ip++) printf(" %u:%lld", PR[ip], kill[ip]);
  printf("; stage-1 survivors %lld (%.4f); joint clock-32 survivors %lld (%.3e of cells)\n", s1, (double)s1 / cells, joint, (double)joint / cells);
  return 0; }
