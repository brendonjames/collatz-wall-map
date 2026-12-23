/* Build 602: frontier dumper = freecap602.c + one mode "dump USE6 m K OUT" that writes the depth-18 frontier (index, S, digits) and exits.
   Used only to translate cone indices between the USE6 = 0 frontier (599's checkpoint) and the USE6 = 1 frontier.
   Original header follows.
   Build 591: copied verbatim from tau92push565/scripts/freecap565.c (read-only).
   Build 565 certifier: 516's freecap516.c branch-and-bound on the B32 relay tree (same tree, same 5-limb exact arithmetic, same k <= 5
   exact lookahead tables), with three additions, all admissible (they only ever prune a node whose true remaining cost exceeds the budget):
   (1) an EXACT k = 6 lookahead table LB6(z mod 2^17, d mod 2^14) (2^31 bytes). 6 levels read z mod 2^(3*6-1) = 2^17 and the phase
       9^d mod 2^17, whose period is 2^14, so the table is the exact 6-level minimum, not the coarse min-over-phases of 478;
   (2) a chained tail bound: from depth d with j = M - d > 6 levels left, remaining cost >= LB6(z, d) + G(j - 6), where G(j) is the
       best split of j into blocks of <= 6 levels each priced by g(k) = min over every (z, d) of LBk (the unconditional k-level minimum);
   (3) a depth-F frontier (F = 18) processed with dynamic work-stealing, a per-cone checkpoint file (a cone is written only once its DFS
       finished without interruption), resume from that file, and a wall-clock deadline after which unfinished cones stay OPEN.
   Tree: depth-d node image z (root 0), phase 9^d, coin c = (3 - z) mod 4, children t = c, c+4 (octal digit), cost popcount(t),
   next image step(z + t 9^d), step(y) = (9y+5)/8 if y = 3 mod 8 else (9y+9)/8. Exact while m <= 106 (5 x 64-bit limbs).
   usage: cert6 USE6(0|1) DEADLINE_SEC CKPT m K       -> prints a result line; CKPT may be "-" (no checkpoint)
          sample6 N SEED                               -> prints N random (z17, d14, LB6) triples for independent checking
          gstats                                       -> prints g(1..6)                                                          */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
#define NL 5
typedef struct { u64 w[NL]; } U;
static inline U addmul(U a, U h, int t){ U r; u128 c = 0;
  for (int i = 0; i < NL; i++){ c += (u128)a.w[i] + (u128)h.w[i] * (u64)t; r.w[i] = (u64)c; c >>= 64; } return r; }
static inline U stepU(U y){ u64 e = ((y.w[0] & 7) == 3) ? 5 : 9; U r; u128 c = e;
  for (int i = 0; i < NL; i++){ c += (u128)y.w[i] * 9; r.w[i] = (u64)c; c >>= 64; }
  U s; for (int i = 0; i < NL - 1; i++) s.w[i] = (r.w[i] >> 3) | (r.w[i+1] << 61); s.w[NL-1] = r.w[NL-1] >> 3; return s; }
static U H[128];
#define KL 5
static unsigned char *LB[KL + 2]; static int LBz[KL + 2], LBd[KL + 2]; static int g[KL + 2];
static void build_lb(void){
  for (int k = 1; k <= KL; k++){
    int zb = 3*k - 1, db = 3*k - 4 > 0 ? 3*k - 4 : 0; LBz[k] = zb; LBd[k] = db;
    size_t n = ((size_t)1 << zb) << db; LB[k] = malloc(n); u64 zm = ((u64)1 << zb) - 1;
    for (u64 d = 0; d < ((u64)1 << db); d++){
      u64 h = 1; for (u64 i = 0; i < d; i++) h = (h * 9) & zm;
      for (u64 z = 0; z <= zm; z++){
        int c = (int)((3 - (z & 3)) & 3); int best = 99;
        for (int q = 0; q < 2; q++){ int t = c + 4*q; int cost = __builtin_popcount(t);
          if (k > 1){ u64 y = (z + (u64)t*h) & zm; u64 z2 = (((y & 7) == 3) ? (9*y + 5) : (9*y + 9)) >> 3;
            int zb2 = LBz[k-1]; u64 d2 = (d + 1) & (((u64)1 << LBd[k-1]) - 1);
            cost += LB[k-1][(d2 << zb2) | (z2 & (((u64)1 << zb2) - 1))]; }
          if (cost < best) best = cost; }
        LB[k][(d << zb) | z] = (unsigned char)best; } } } }
static void build_lb6(void){                      /* exact: z mod 2^17, d mod 2^14 */
  int k = 6, zb = 17, db = 14; LBz[k] = zb; LBd[k] = db; size_t n = ((size_t)1 << zb) << db; LB[k] = malloc(n); u64 zm = ((u64)1 << zb) - 1;
  int zb5 = LBz[5]; u64 dm5 = ((u64)1 << LBd[5]) - 1, zm5 = ((u64)1 << zb5) - 1;
  #pragma omp parallel for schedule(dynamic, 8)
  for (u64 d = 0; d < ((u64)1 << db); d++){
    u64 h = 1, b = 9, e = d; while (e){ if (e & 1) h = (h * b) & zm; b = (b * b) & zm; e >>= 1; }
    for (u64 z = 0; z <= zm; z++){
      int c = (int)((3 - (z & 3)) & 3); int best = 99;
      for (int q = 0; q < 2; q++){ int t = c + 4*q; int cost = __builtin_popcount(t);
        u64 y = (z + (u64)t*h) & zm; u64 z2 = (((y & 7) == 3) ? (9*y + 5) : (9*y + 9)) >> 3;
        cost += LB[5][(((d + 1) & dm5) << zb5) | (z2 & zm5)]; if (cost < best) best = cost; }
      LB[k][(d << zb) | z] = (unsigned char)best; } } }
static int USE6 = 1, KMAX = 5;
static inline int lbk(int k, int d, U z){ return LB[k][(((u64)d & (((u64)1 << LBd[k]) - 1)) << LBz[k]) | (z.w[0] & (((u64)1 << LBz[k]) - 1))]; }
static int G[160];
static inline int lbx(int j, int d, U z){ if (j <= 0) return 0; int k = j < KMAX ? j : KMAX; return lbk(k, d, z) + G[j - k]; }
static int M, KB; static volatile int found, stop; static int wit[128]; static double DEADLINE, T0;
static u64 dfs(int d, int S, U z, int *dig, u64 *tick){
  if (found || stop) return 0;
  if (((++*tick) & 0xFFFFFF) == 0 && omp_get_wtime() - T0 > DEADLINE) { stop = 1; return 0; }
  if (S + lbx(M - d, d, z) > KB) return 1;
  if (d == M){
    #pragma omp critical
    { if (!found){ found = 1; memcpy(wit, dig, sizeof(int) * M); } }
    return 1; }
  int c = (int)((3 - (z.w[0] & 3)) & 3); u64 n = 1;
  int ts[2] = {c, c + 4}; if (__builtin_popcount(c + 4) < __builtin_popcount(c)){ ts[0] = c + 4; ts[1] = c; }
  for (int q = 0; q < 2; q++){ int t = ts[q]; dig[d] = t; n += dfs(d + 1, S + __builtin_popcount(t), stepU(addmul(z, H[d], t)), dig, tick); }
  return n; }
#define FD 18
typedef struct { int S; U z; int dig[FD]; } Fr; static Fr *FR; static int nf;
static void gen(int d, int S, U z, int *dig, int F){
  if (S + lbx(M - d, d, z) > KB) return;
  if (d == F){ FR[nf].S = S; FR[nf].z = z; memcpy(FR[nf].dig, dig, sizeof(int) * F); nf++; return; }
  int c = (int)((3 - (z.w[0] & 3)) & 3);
  for (int q = 0; q < 2; q++){ int t = c + 4*q; dig[d] = t; gen(d + 1, S + __builtin_popcount(t), stepU(addmul(z, H[d], t)), dig, F); } }
int main(int argc, char **argv){
  H[0].w[0] = 1; for (int i = 1; i < NL; i++) H[0].w[i] = 0; for (int i = 1; i < 128; i++){ U z; memset(&z, 0, sizeof z); H[i] = addmul(z, H[i-1], 9); }
  T0 = omp_get_wtime(); build_lb();
  if (!strcmp(argv[1], "cert6") || !strcmp(argv[1], "dump")) USE6 = atoi(argv[2]); else USE6 = 1;
  if (USE6){ build_lb6(); KMAX = 6; } else KMAX = 5;
  for (int k = 1; k <= KMAX; k++){ size_t n = ((size_t)1 << LBz[k]) << LBd[k]; int mn = 99; for (size_t i = 0; i < n; i++) if (LB[k][i] < mn) mn = LB[k][i]; g[k] = mn; }
  g[0] = 0; for (int j = 0; j < 160; j++){ int b = 0; for (int k = 1; k <= KMAX && k <= j; k++){ int v = g[k] + G[j - k]; if (v > b) b = v; } G[j] = j ? b : 0; }
  if (!strcmp(argv[1], "gstats")){ printf("g"); for (int k = 1; k <= KMAX; k++) printf(" %d", g[k]); printf(" G(6..60 step 6)"); for (int j = 6; j <= 60; j += 6) printf(" %d", G[j]); printf("\n"); return 0; }
  if (!strcmp(argv[1], "sample6")){ int N = atoi(argv[2]); srand(atoi(argv[3]));
    for (int i = 0; i < N; i++){ u64 z = (((u64)rand() << 31) ^ rand()) & ((1u << 17) - 1), d = (u64)rand() & ((1u << 14) - 1);
      printf("%llu %llu %d\n", z, d, LB[6][(d << 17) | z]); } return 0; }
  if (!strcmp(argv[1], "dump")){ M = atoi(argv[3]); KB = atoi(argv[4]); int F = M < FD ? M : FD; nf = 0; int dg[128]; U z0; memset(&z0, 0, sizeof z0);
    FR = malloc(sizeof(Fr) << FD); gen(0, 0, z0, dg, F); FILE *o = fopen(argv[5], "w");
    for (int i = 0; i < nf; i++){ fprintf(o, "%d %d", i, FR[i].S); for (int j = 0; j < F; j++) fprintf(o, " %d", FR[i].dig[j]); fprintf(o, "\n"); }
    fclose(o); printf("dump nf %d\n", nf); return 0; }
  DEADLINE = atof(argv[3]); const char *ck = argv[4]; int m = atoi(argv[5]), K = atoi(argv[6]);
  printf("LB tables built %.1f s (exact k6: %d) g:", omp_get_wtime() - T0, USE6); for (int k = 1; k <= KMAX; k++) printf(" %d", g[k]); printf("\n"); fflush(stdout);
  M = m; KB = K; found = 0; stop = 0; int F = m < FD ? m : FD; nf = 0; int dig[128]; U z0; memset(&z0, 0, sizeof z0);
  FR = malloc(sizeof(Fr) << FD); gen(0, 0, z0, dig, F);
  char *done = calloc(nf, 1); u64 prev = 0; int ndone0 = 0;
  FILE *cf = NULL;
  if (strcmp(ck, "-")){ FILE *r = fopen(ck, "r"); char line[256];
    if (r){ while (fgets(line, sizeof line, r)){ int mm, KK, i, nff; unsigned long long nn;
        if (sscanf(line, "cone %d %d %d/%d nodes %llu", &mm, &KK, &i, &nff, &nn) == 5 && mm == m && KK == K && nff == nf && i < nf && !done[i]){ done[i] = 1; prev += nn; ndone0++; } }
      fclose(r); }
    cf = fopen(ck, "a"); }
  double ts = omp_get_wtime(); u64 tot = 0; int ndone = ndone0;
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:tot)
  for (int i = 0; i < nf; i++){ if (found || stop || done[i]) continue; int dg[128]; u64 tick = 0; memcpy(dg, FR[i].dig, sizeof(int) * F);
    u64 n = dfs(F, FR[i].S, FR[i].z, dg, &tick); tot += n;
    if (!stop && !found){
      #pragma omp critical
      { ndone++; if (cf){ fprintf(cf, "cone %d %d %d/%d nodes %llu\n", m, K, i, nf, (unsigned long long)n); fflush(cf); } } } }
  double te = omp_get_wtime();
  if (cf) fclose(cf);
  int ws = 0; for (int i = 0; i < m; i++) ws += __builtin_popcount(wit[i]);
  const char *res = found ? "yes" : (stop ? "open" : "no");
  printf("m %d K %d want SAT found %s cones %d/%d (resumed %d) nodes %llu (+%llu before resume) %.1fs", m, K, res, ndone, nf, ndone0,
         (unsigned long long)(tot + nf), (unsigned long long)prev, te - ts);
  if (found){ printf(" weight %d digits", ws); for (int i = 0; i < m; i++) printf(" %d", wit[i]); }
  printf("\n"); fflush(stdout); return 0; }
