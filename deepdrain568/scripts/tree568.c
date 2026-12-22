/* Build 568: the pre-seam digit tree of drainbridge553/scripts/tree553.c pushed to depth 38, split into 64 independent depth-6 prefix chunks.
   Tree and machines exactly as tree553.c: node image z (root 0), coin c = (3 - z) mod 4, children t = c and c + 4, child image step(z + t 9^d),
   weight x^popcount(t), a node is PAID when its last digit t != 0; free run r(z) = consecutive steps with z = 3 mod 4, capped at RC = 64.
   Machines: B32 (+5, +9) and B32P (+5, -7), P = 9.  Changes from tree553.c:
   (1) DMAX 38, SM 120 (popcount sums reach 3 * 38 = 114 > 112);
   (2) images reach 9^38 < 2^121, so the free run is computed on wrapped u128 (exact for the first 40 steps: each step loses 3 top bits,
       and 128 - 3*40 = 8 >= 2 bits are still exact for the z mod 4 test), and any node whose free run reaches 40 is recomputed with an
       exact 192-bit (3-limb) routine (counter "slow" reports how many);
   (3) a mod-32 histogram HIST[d][z mod 32][S] (the octalwedge554 / injectionbound514 profile input);
   (4) chunking: the 64 depth-6 prefixes are independent subtrees. Mode "run" walks every chunk that has no finished binary in CHUNKDIR
       (OpenMP dynamic over chunks, one thread per chunk), writes CHUNKDIR/c<i>.bin when a chunk finishes, and stops starting new chunks after
       DEADLINE seconds. Mode "merge" adds the depth-0..5 nodes and every finished chunk and writes the sparse exact tables.
   usage: tree568 run  MACHINE MAXD CHUNKDIR DEADLINE
          tree568 merge MACHINE MAXD CHUNKDIR OUT.txt          (OUT.txt: CNT/INJ/HIST lines "d r S count", MINZ, MAXZ, chunk count)   */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define DMAX 38
#define RC 64
#define SM 120
#define FR 6
static int mach, MAXD;
static inline u128 stepz(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3; }
typedef struct { u64 cnt[DMAX+1][RC+1][SM]; u64 inj[DMAX+1][RC+1][SM]; u64 hist[DMAX+1][32][SM]; u128 minz[DMAX+1][RC+1]; u128 maxz[DMAX+1]; u64 slow; } Acc;
static u128 PW[64];
/* exact 192-bit free run */
static int fr_slow(u128 z0){
  u64 a[3] = {(u64)z0, (u64)(z0 >> 64), 0}; int k = 0;
  while (k < RC && (a[0] & 3) == 3){
    long long e = ((a[0] & 7) == 3) ? 5 : (mach == 0 ? 9 : -7);
    u128 c = 0; u64 r[3];
    for (int i = 0; i < 3; i++){ c += (u128)a[i] * 9; r[i] = (u64)c; c >>= 64; }
    /* add e (signed) */
    if (e >= 0){ u128 t = (u128)r[0] + (u64)e; r[0] = (u64)t; t >>= 64; for (int i = 1; i < 3 && t; i++){ t += r[i]; r[i] = (u64)t; t >>= 64; } }
    else { u64 m = (u64)(-e); u64 b = r[0] < m; r[0] -= m; for (int i = 1; i < 3 && b; i++){ b = r[i] == 0; r[i] -= 1; } }
    a[0] = (r[0] >> 3) | (r[1] << 61); a[1] = (r[1] >> 3) | (r[2] << 61); a[2] = r[2] >> 3;
    if (a[2] >> 60){ fprintf(stderr, "192-bit overflow\n"); exit(2); }
    k++; }
  return k; }
static inline int fr128(Acc *T, u128 z){ u128 y = z; int k = 0; while (k < 40 && (y & 3) == 3){ y = stepz(y); k++; }
  if (k < 40) return k; T->slow++; return fr_slow(z); }
static inline void rec(Acc *T, int d, int S, u128 z, int paid){
  int r = fr128(T, z); T->cnt[d][r][S]++; if (paid) T->inj[d][r][S]++; T->hist[d][(int)(z & 31)][S]++;
  if (z < T->minz[d][r]) T->minz[d][r] = z; if (z > T->maxz[d]) T->maxz[d] = z; }
static void dfs(Acc *T, int d, int S, u128 z, int paid){
  rec(T, d, S, z, paid); if (d == MAXD) return;
  int c = (int)((3 - (int)(z & 3)) & 3);
  dfs(T, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]), c != 0);
  dfs(T, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d]), 1); }
static int fS[1<<FR], fP[1<<FR]; static u128 fz[1<<FR]; static int nf;
static void gen(Acc *T, int d, int S, u128 z, int paid){
  if (d == FR){ fS[nf] = S; fz[nf] = z; fP[nf] = paid; nf++; return; }
  if (T) rec(T, d, S, z, paid);
  int c = (int)((3 - (int)(z & 3)) & 3);
  gen(T, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]), c != 0);
  gen(T, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d]), 1); }
static void init(Acc *A){ memset(A, 0, sizeof *A); memset(A->minz, 0xff, sizeof A->minz); }
int main(int argc, char **argv){
  const char *mode = argv[1], *m = argv[2]; MAXD = atoi(argv[3]); const char *dir = argv[4];
  mach = !strcmp(m, "B32") ? 0 : 1; if (MAXD > DMAX || MAXD < FR){ fprintf(stderr, "bad depth\n"); return 1; }
  PW[0] = 1; for (int i = 1; i < 45; i++) PW[i] = PW[i-1]*9;
  char path[512];
  if (!strcmp(mode, "run")){
    double DL = atof(argv[5]), t0 = omp_get_wtime(); nf = 0; gen(NULL, 0, 0, 0, 0);
    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < nf; i++){
      char p[512]; snprintf(p, sizeof p, "%s/%s_D%d_c%02d.bin", dir, m, MAXD, i);
      FILE *ex = fopen(p, "rb"); if (ex){ fclose(ex); continue; }
      if (omp_get_wtime() - t0 > DL) continue;
      Acc *A = malloc(sizeof(Acc)); init(A); double ts = omp_get_wtime();
      dfs(A, FR, fS[i], fz[i], fP[i]);
      char q[520]; snprintf(q, sizeof q, "%s.part", p); FILE *f = fopen(q, "wb"); fwrite(A, 1, sizeof(Acc), f); fclose(f); rename(q, p);
      u64 nodes = 0; for (int d = 0; d <= MAXD; d++) for (int r = 0; r <= RC; r++) for (int s = 0; s < SM; s++) nodes += A->cnt[d][r][s];
      #pragma omp critical
      { printf("chunk %02d done nodes %llu slow %llu sec %.1f\n", i, nodes, A->slow, omp_get_wtime() - ts); fflush(stdout); }
      free(A); }
    return 0; }
  /* merge */
  Acc *T = malloc(sizeof(Acc)), *A = malloc(sizeof(Acc)); init(T); nf = 0; gen(T, 0, 0, 0, 0); int got = 0;
  for (int i = 0; i < nf; i++){
    snprintf(path, sizeof path, "%s/%s_D%d_c%02d.bin", dir, m, MAXD, i); FILE *f = fopen(path, "rb"); if (!f) continue;
    if (fread(A, 1, sizeof(Acc), f) != sizeof(Acc)){ fprintf(stderr, "short chunk %d\n", i); return 1; } fclose(f); got++;
    u64 *a = &T->cnt[0][0][0], *b = &A->cnt[0][0][0]; size_t n = (sizeof T->cnt + sizeof T->inj + sizeof T->hist) / 8; for (size_t k = 0; k < n; k++) a[k] += b[k];
    T->slow += A->slow;
    for (int d = 0; d <= MAXD; d++){ for (int r = 0; r <= RC; r++) if (A->minz[d][r] < T->minz[d][r]) T->minz[d][r] = A->minz[d][r]; if (A->maxz[d] > T->maxz[d]) T->maxz[d] = A->maxz[d]; } }
  FILE *g = fopen(argv[5], "w");
  fprintf(g, "MACHINE %s MAXD %d DMAX %d RC %d SM %d chunks %d/%d slow %llu\n", m, MAXD, DMAX, RC, SM, got, nf, T->slow);
  for (int d = 0; d <= MAXD; d++) for (int r = 0; r <= RC; r++) for (int s = 0; s < SM; s++){
    if (T->cnt[d][r][s]) fprintf(g, "C %d %d %d %llu\n", d, r, s, T->cnt[d][r][s]);
    if (T->inj[d][r][s]) fprintf(g, "I %d %d %d %llu\n", d, r, s, T->inj[d][r][s]); }
  for (int d = 0; d <= MAXD; d++) for (int u = 0; u < 32; u++) for (int s = 0; s < SM; s++) if (T->hist[d][u][s]) fprintf(g, "H %d %d %d %llu\n", d, u, s, T->hist[d][u][s]);
  for (int d = 0; d <= MAXD; d++){ fprintf(g, "MAXZ %d %llx %llx\n", d, (u64)(T->maxz[d] >> 64), (u64)T->maxz[d]);
    for (int r = 0; r <= RC; r++) if (T->minz[d][r] != ~(u128)0) fprintf(g, "MINZ %d %d %llx %llx\n", d, r, (u64)(T->minz[d][r] >> 64), (u64)T->minz[d][r]); }
  fclose(g); printf("merged %d/%d chunks\n", got, nf); return 0; }
