/* BUILD 550 COPY of sieve528.c (528 untouched). Changes: (1) prime 241 welded in as stage 6 right after 23041, no lift needed
   (2-clock 24 divides 480, 3-clock 120 divides 135*2^(T-2)); STATE lines print only for states that also pass 241.
   (2) STEP:OFFSET stripes, outer index mod STEP == OFFSET.  (3) new arg E241 = E mod 241, placed before STEP.  (4) env SIEVE_BONLY=v: W = 2 only runs the cell b = v.
   usage: sieve550 W NF T MASK CP ET EM E41 E193 E97 E414721 E23041 E241 STEP[:OFF] [plant e1 .. e_{W-1}]
   batch jobs read: TAG MASK ET EM E41 E193 E97 E414721 E23041 E241 */
/* Build 528: sieve486.c (Build 486; copied here, the original is untouched) widened from NF <= 5 to NF <= 6 free powers
   (seven-bit weight 3 has six free bits): tuples hold 6 exponents, the joint MITM uses 3 + 3 multisets (5,984 sorted triples
   mod 32 on each side), the stage-1 DP tables are 7 x 7.  Nothing else changed.
   Original header:  Build 486: ghost-cell sieve for  E + (NF powers of 2, all exponents >= T) = 3^e1 + ... + 3^eW  (W = 2 or 3 trits).
   Cells: W = 3 -> unordered pairs {a <= b} mod 2^(T-2) of parity CP (CP = -1: any); W = 2 -> single b mod 2^(T-2).
   The last trit exponent c is forced mod 2^(T-2) by the 2-adic log: 3^c == E - (other trits) (mod 2^T).
   MASK: bit n set <=> exactly n odd exponents among the NF free ones is allowed.
   Stage 1 : each lock prime alone (65537, 257, 5, 17, 41, 193): v = sum 3^e - E must be an NF-term sum of powers of 2.
   Stage 2 : joint lock M = 5*17*257*65537 (2^32 == 1 mod M), meet in the middle on MULTISETS
             (left: multisets of size NF/2, right: hashed multisets of size NF - NF/2).  Every 5-multiset mod 32 splits
             into a left and a right multiset, so the search is complete.  Collects every free multiset mod 32.
   Stage 3 : lift free tuples to clock 160 (prime 41) and 480 (prime 193).
   Stage 4 : cell lift 27^W (exponents mod 27 * 2^(T-2)), test at 97 (2-clock 48, 3-clock 48) and 414721 (2-clock 160,
             3-clock 13824 = 2^9 * 27).  Tuples mod 480 need no lift.
   Stage 5 : cell lift 5^W more (mod 135 * 2^(T-2)), test at 23041 (2-clock 480, 3-clock 11520 = 2^8 * 45).
   Survivors print 'STATE e=... modA=... x=... modX=480' lines for the greedy refiner.
   usage: sieve486 W NF T MASK CP ET EM E41 E193 E97 E414721 E23041 STEP [plant e1 .. e_{W-1}]
     ET = E mod 2^T, EM = E mod M, the rest E mod that prime.  STEP samples the outer exponent (1 = all).
          sieve486 W NF T 0 CP batch          reads jobs 'TAG MASK ET EM E41 E193 E97 E414721 E23041' from stdin
     (W = 2 runs every b; batch mode prints one summary line per job, STATE lines carry the TAG).                  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define NP 10
static const uint32_t PR[NP] = {65537, 257, 5, 17, 41, 193, 97, 414721, 23041, 241};
static uint32_t O2[NP], O3[NP], EP[NP]; static uint32_t *P2[NP], *P3[NP]; static uint8_t *OK[6];
static int W, NF, T, MASK, CP, STEP, OFF, PLANT, BONLY = -1; static uint32_t TC, MT; static uint64_t ET, EMM; static uint32_t PE[3];
static const uint64_t MM = 1431655765ULL;
static uint64_t *P3M, P2M[32]; static uint32_t *P3T; static int32_t *LOG;
static uint64_t pw(uint64_t b, uint64_t e, uint64_t m){ uint64_t r = 1 % m; b %= m; while (e){ if (e & 1) r = (unsigned __int128)r * b % m; b = (unsigned __int128)b * b % m; e >>= 1; } return r; }
static uint32_t ordr(uint32_t g, uint32_t p){ uint32_t o = 1; uint64_t x = g % p; while (x != 1){ x = x * g % p; o++; } return o; }
typedef struct { int16_t x[6]; } Tup;
static int cmpt(const void *a, const void *b){ return memcmp(a, b, sizeof(Tup)); }
static int cmpi16(const void *a, const void *b){ return *(const int16_t *)a - *(const int16_t *)b; }
static int okmask(const Tup *t){ int n = 0; for (int i = 0; i < NF; i++) n += t->x[i] & 1; return (MASK >> n) & 1; }
static uint32_t val2(const Tup *t, int ip){ uint64_t s = 0; for (int i = 0; i < NF; i++) s += P2[ip][t->x[i] % O2[ip]]; return (uint32_t)(s % PR[ip]); }
/* multiset tables */
static int NL, NR, nl, nr; static int16_t (*LT)[6], (*RT)[6]; static uint64_t *LV; static int HS; static uint64_t *HV; static int *HK;
static int gen(int k, int16_t (*buf)[6]){ int n = 0; int16_t y[6] = {0, 0, 0, 0, 0, 0};
  if (k == 0){ if (buf) memset(buf[0], 0, 12); return 1; }
  for (;;){ if (buf) memcpy(buf[n], y, 12); n++; int i = k - 1; while (i >= 0 && y[i] == 31) i--; if (i < 0) break; y[i]++; for (int j = i + 1; j < k; j++) y[j] = y[i]; }
  return n; }
static void build_tables(void){ nl = NF / 2; nr = NF - nl; NL = gen(nl, NULL); NR = gen(nr, NULL);
  LT = malloc(12 * NL); RT = malloc(12 * NR); gen(nl, LT); gen(nr, RT); LV = malloc(8 * NL);
  for (int q = 0; q < NL; q++){ uint64_t s = 0; for (int t = 0; t < nl; t++) s += P2M[LT[q][t]]; LV[q] = s % MM; }
  HS = 1; while (HS < 3 * NR) HS <<= 1; HV = malloc(8 * HS); HK = malloc(4 * HS); for (int t = 0; t < HS; t++) HK[t] = -1;
  for (int q = 0; q < NR; q++){ uint64_t s = 0; for (int t = 0; t < nr; t++) s += P2M[RT[q][t]]; s %= MM;
    uint32_t h = (uint32_t)((s * 0x9E3779B97F4A7C15ULL) >> 40) & (HS - 1); while (HK[h] >= 0) h = (h + 1) & (HS - 1); HK[h] = q; HV[h] = s; } }
typedef struct { Tup *v; long n, cap; } Vec;
static void push(Vec *V, const Tup *t){ if (V->n == V->cap){ V->cap = V->cap ? 2 * V->cap : 64; V->v = realloc(V->v, V->cap * sizeof(Tup)); } V->v[V->n++] = *t; }
static void dedupe(Vec *V){ if (V->n < 2) return; qsort(V->v, V->n, sizeof(Tup), cmpt); long m = 1; for (long q = 1; q < V->n; q++) if (memcmp(&V->v[q], &V->v[m - 1], sizeof(Tup))) V->v[m++] = V->v[q]; V->n = m; }
static void lift(Vec *C, int L, int f, int ip, uint32_t target){ Vec D = {0}; int lim = 1; for (int t = 0; t < NF; t++) lim *= f;
  for (long q = 0; q < C->n; q++) for (int u = 0; u < lim; u++){ int uu = u; Tup y = {{0}}; for (int t = 0; t < NF; t++){ y.x[t] = C->v[q].x[t] + L * (uu % f); uu /= f; }
      if (val2(&y, ip) != target) continue; qsort(y.x, NF, 2, cmpi16); push(&D, &y); }
  free(C->v); *C = D; dedupe(C); }
static int cmpu64(const void *a, const void *b){ uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b; return x < y ? -1 : x > y; }
static char TAG[64] = ""; static int VERB = 1; static int LASTMASK = -1;
static void setup(void){
  MT = 1u << T; TC = 1u << (T - 2);
  for (int i = 0; i < NP; i++){ uint32_t p = PR[i]; O2[i] = ordr(2, p); O3[i] = ordr(3, p);
    P2[i] = malloc(4 * O2[i]); P3[i] = malloc(4 * O3[i]); uint64_t x = 1; for (uint32_t t = 0; t < O2[i]; t++){ P2[i][t] = x; x = x * 2 % p; }
    x = 1; for (uint32_t t = 0; t < O3[i]; t++){ P3[i][t] = x; x = x * 3 % p; } }
  for (int t = 0; t < 32; t++) P2M[t] = pw(2, t, MM);
  P3M = malloc(8 * 65536); { uint64_t x = 1; for (int t = 0; t < 65536; t++){ P3M[t] = x; x = x * 3 % MM; } }
  P3T = malloc(4 * TC); LOG = malloc(4 * MT); for (uint32_t r = 0; r < MT; r++) LOG[r] = -1;
  { uint64_t x = 1; for (uint32_t t = 0; t < TC; t++){ P3T[t] = x; LOG[x] = t; x = x * 3 % MT; } }
  build_tables();
  printf("joint MITM: %d left multisets x hash of %d right multisets (table %d)\n", NL, NR, HS); }
static void reach(void){
  if (MASK == LASTMASK) return; LASTMASK = MASK;
  /* stage-1 reach sets: DP over (terms, odd count) */
  for (int i = 0; i < 6; i++){ uint32_t p = PR[i]; uint8_t *cur[7][7]; if (OK[i]) free(OK[i]); for (int t = 0; t <= NF; t++) for (int o = 0; o <= NF; o++) cur[t][o] = calloc(p, 1);
    cur[0][0][0] = 1;
    for (int t = 1; t <= NF; t++) for (int o = 0; o <= t; o++) for (uint32_t x = 0; x < O2[i]; x++){ int od = x & 1; if (o - od < 0 || o - od > t - 1) continue;
        uint8_t *src = cur[t - 1][o - od], *dst = cur[t][o]; uint32_t s = P2[i][x]; for (uint32_t r = 0; r < p; r++) if (src[r]){ uint32_t rr = r + s; if (rr >= p) rr -= p; dst[rr] = 1; } }
    OK[i] = calloc(p, 1); long c = 0; for (uint32_t r = 0; r < p; r++){ for (int o = 0; o <= NF; o++) if ((MASK >> o) & 1) OK[i][r] |= cur[NF][o][r]; c += OK[i][r]; }
    for (int t = 0; t <= NF; t++) for (int o = 0; o <= NF; o++) free(cur[t][o]);
    if (VERB) printf("prime %u: 2-clock %u, 3-clock %u, %d-term reach (mask %d) %ld / %u\n", p, O2[i], O3[i], NF, MASK, c, p); } }
static void job(void){
  EP[0] = EMM % 65537; EP[1] = EMM % 257; EP[2] = EMM % 5; EP[3] = EMM % 17; reach();
  long long cells = 0, nolog = 0, kill[6] = {0}, s1 = 0, sj = 0, s160 = 0, s480 = 0, sref = 0, s23 = 0, tj = 0, t160 = 0, t480 = 0, pref = 0, p23 = 0, s241 = 0, p241 = 0;
  double t0 = omp_get_wtime();
  uint32_t outerN = (W == 3) ? TC : (TC >> 10);  /* W = 3: outer a; W = 2: outer = blocks of 1024 b */
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:cells, nolog, s1, sj, s160, s480, sref, s23, tj, t160, t480, pref, p23, s241, p241)
  for (uint32_t A = 0; A < outerN; A++){
    long long lk[6] = {0};
    if (W == 3){ if (CP >= 0 && (int)(A & 1) != CP) continue; if (((CP >= 0 ? A >> 1 : A)) % STEP != (uint32_t)OFF) continue; }
    uint32_t bst = (W == 3) ? A : (A << 10), bend = (W == 3) ? TC : ((A + 1) << 10), bstep = (W == 3 && CP >= 0) ? 2 : 1;
    for (uint32_t B = bst; B < bend; B += bstep){
      if (W == 2 && B % STEP != (uint32_t)OFF) continue;
      if (W == 2 && BONLY >= 0 && B != (uint32_t)BONLY) continue;   /* build 550: env SIEVE_BONLY pins the cell b (used for b = 0) */
      uint32_t e[3]; int ne = 0; if (W == 3) e[ne++] = A; e[ne++] = B;
      if (PLANT){ int hit = 1; for (int t = 0; t < W - 1; t++) if (e[t] != PE[t]) hit = 0; if (!hit) continue; }
      cells++;
      uint64_t s = ET + (uint64_t)W * MT; for (int t = 0; t < W - 1; t++) s -= P3T[e[t]]; uint32_t R = (uint32_t)(s % MT);
      int32_t g = LOG[R]; if (g < 0){ nolog++; if (PLANT) printf("PLANT no 2-adic log\n"); continue; } e[ne++] = (uint32_t)g;
      uint32_t rho[NP]; int dead = 0;
      for (int i = 0; i < NP; i++){ uint64_t v = 0; for (int t = 0; t < W; t++) v += P3[i][e[t] % O3[i]]; rho[i] = (uint32_t)((v + PR[i] - EP[i] % PR[i]) % PR[i]); }
      for (int i = 0; i < 6 && !dead; i++) if (!OK[i][rho[i]]){ dead = 1; lk[i]++; if (PLANT) printf("PLANT killed at stage 1 by %u\n", PR[i]); }
      if (dead) continue; s1++;
      uint64_t rM = 0; for (int t = 0; t < W; t++) rM += P3M[e[t] & 65535]; rM = (rM + 3 * MM - EMM) % MM;
      Vec C = {0};
      for (int q = 0; q < NL; q++){ uint64_t need = (rM + MM - LV[q]) % MM; uint32_t h = (uint32_t)((need * 0x9E3779B97F4A7C15ULL) >> 40) & (HS - 1);
        while (HK[h] >= 0){ if (HV[h] == need){ Tup y = {{0}}; for (int t = 0; t < nl; t++) y.x[t] = LT[q][t]; for (int t = 0; t < nr; t++) y.x[nl + t] = RT[HK[h]][t];
            if (okmask(&y)){ qsort(y.x, NF, 2, cmpi16); push(&C, &y); } } h = (h + 1) & (HS - 1); } }
      dedupe(&C); if (PLANT) printf("PLANT joint multisets mod 32: %ld\n", C.n);
      if (!C.n){ free(C.v); continue; } sj++; tj += C.n;
      lift(&C, 32, 5, 4, rho[4]); if (PLANT) printf("PLANT tuples mod 160: %ld\n", C.n); if (!C.n){ free(C.v); continue; } s160++; t160 += C.n;
      lift(&C, 160, 3, 5, rho[5]); if (PLANT) printf("PLANT tuples mod 480: %ld\n", C.n); if (!C.n){ free(C.v); continue; } s480++; t480 += C.n;
      /* stage 4: 97 + 414721 */
      uint64_t *K = malloc(8 * C.n); uint64_t m97[2] = {0, 0};
      for (long q = 0; q < C.n; q++){ uint32_t a = val2(&C.v[q], 6), b = val2(&C.v[q], 7); K[q] = (uint64_t)b * 97 + a; m97[a >> 6] |= 1ULL << (a & 63); }
      qsort(K, C.n, 8, cmpu64);
      long np4 = 0, np5 = 0, np6 = 0; int nlift = 1; for (int t = 0; t < W; t++) nlift *= 27;
      for (int u = 0; u < nlift; u++){ int uu = u; uint64_t X[3]; for (int t = 0; t < W; t++){ X[t] = e[t] + (uint64_t)TC * (uu % 27); uu /= 27; }
        uint64_t v = 0; for (int t = 0; t < W; t++) v += P3[6][X[t] % 48]; uint32_t r97 = (uint32_t)((v + 97 - EP[6]) % 97);
        if (!((m97[r97 >> 6] >> (r97 & 63)) & 1)) continue;
        v = 0; for (int t = 0; t < W; t++) v += P3[7][X[t] % 13824]; uint32_t r4 = (uint32_t)((v + 414721 - EP[7]) % 414721);
        uint64_t key = (uint64_t)r4 * 97 + r97; if (!bsearch(&key, K, C.n, 8, cmpu64)) continue;
        for (long q = 0; q < C.n; q++){ if (val2(&C.v[q], 6) != r97 || val2(&C.v[q], 7) != r4) continue; np4++;
          uint32_t x23 = val2(&C.v[q], 8); int nl5 = 1; for (int t = 0; t < W; t++) nl5 *= 5;
          for (int w = 0; w < nl5; w++){ int ww = w; uint64_t Y[3]; for (int t = 0; t < W; t++){ Y[t] = X[t] + (uint64_t)27 * TC * (ww % 5); ww /= 5; }
            uint64_t z = 0; for (int t = 0; t < W; t++) z += P3[8][Y[t] % 11520]; if ((uint32_t)((z + 23041 - EP[8]) % 23041) != x23) continue; np5++;
            /* stage 6 (build 550): prime 241, 2-clock 24 | 480 and 3-clock 120 | 135 * 2^(T-2), so no lift: one lookup */
            uint64_t z6 = 0; for (int t = 0; t < W; t++) z6 += P3[9][Y[t] % 120]; if ((uint32_t)((z6 + 241 - EP[9]) % 241) != val2(&C.v[q], 9)) continue; np6++;
            #pragma omp critical
            { printf("%sSTATE e=", TAG); for (int t = 0; t < W; t++) printf("%s%llu", t ? "," : "", (unsigned long long)Y[t]);
              printf(" modA=%llu x=", (unsigned long long)135 * TC); for (int t = 0; t < NF; t++) printf("%s%d", t ? "," : "", C.v[q].x[t]); printf(" modX=480\n"); } } } }
      free(K);
      if (PLANT) printf("PLANT (lift, tuple) pairs after 97 + 414721: %ld; after 23041: %ld; after 241: %ld\n", np4, np5, np6);
      if (np4){ sref++; pref += np4; } if (np5){ s23++; p23 += np5; } if (np6){ s241++; p241 += np6; }
      if (!PLANT && np4){
        #pragma omp critical
        if (VERB) printf("CELL e=%u,%u,%u tuples480 %ld pairs97x414721 %ld pairs23041 %ld states241 %ld\n", e[0], e[1], W == 3 ? e[2] : 0, C.n, np4, np5, np6); }
      free(C.v); }
    #pragma omp critical
    for (int i = 0; i < 6; i++) kill[i] += lk[i]; }
  if (VERB){
  printf("W %d NF %d T %d MASK %d CP %d STEP %d OFFSET %d: cells %lld, no 2-adic log %lld, %.1f s\n", W, NF, T, MASK, CP, STEP, OFF, cells, nolog, omp_get_wtime() - t0);
  printf("  killed alone by"); for (int i = 0; i < 6; i++) printf(" %u:%lld", PR[i], kill[i]); printf("\n");
  printf("  stage-1 survivors %lld; joint clock-32 cells %lld (%lld multisets); clock-160 cells %lld (%lld tuples); clock-480 cells %lld (%lld tuples)\n", s1, sj, tj, s160, t160, s480, t480);
  printf("  after 97 + 414721: %lld cells (%lld lift-tuple pairs); after 23041: %lld cells (%lld states); after 241: %lld cells (%lld states)\n", sref, pref, s23, p23, s241, p241); }
  else printf("JOB %s mask %d: cells %lld nolog %lld s1 %lld j32 %lld c160 %lld c480 %lld ref %lld c23041 %lld states %lld c241 %lld states241 %lld\n", TAG, MASK, cells, nolog, s1, sj, s160, s480, sref, s23, p23, s241, p241);
  fflush(stdout); }
int main(int argc, char **argv){
  if (getenv("SIEVE_BONLY")) BONLY = atoi(getenv("SIEVE_BONLY"));
  W = atoi(argv[1]); NF = atoi(argv[2]); T = atoi(argv[3]); MASK = atoi(argv[4]); CP = atoi(argv[5]);
  if (!strcmp(argv[6], "batch")){ VERB = 0; STEP = 1; OFF = 0; setup(); char tag[64];
    while (scanf("%63s %d %llu %llu %u %u %u %u %u %u", tag, &MASK, (unsigned long long *)&ET, (unsigned long long *)&EMM, &EP[4], &EP[5], &EP[6], &EP[7], &EP[8], &EP[9]) == 10){
      snprintf(TAG, sizeof TAG, "%s ", tag); job(); } return 0; }
  ET = strtoull(argv[6], 0, 10); EMM = strtoull(argv[7], 0, 10);
  EP[4] = strtoul(argv[8], 0, 10); EP[5] = strtoul(argv[9], 0, 10); EP[6] = strtoul(argv[10], 0, 10); EP[7] = strtoul(argv[11], 0, 10); EP[8] = strtoul(argv[12], 0, 10);
  EP[9] = strtoul(argv[13], 0, 10); OFF = 0; if (sscanf(argv[14], "%d:%d", &STEP, &OFF) < 1) return 2; if (OFF < 0 || OFF >= STEP) return 2;
  PLANT = argc > 15 && !strcmp(argv[15], "plant"); for (int t = 0; PLANT && t < W - 1; t++) PE[t] = strtoul(argv[16 + t], 0, 10);
  setup(); job(); return 0; }
