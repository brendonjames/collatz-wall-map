/* Build 553: the exact paid-injection matrix of the pre-seam digit tree, four machines.
   Tree and machines exactly as occupancylock512/scripts/tree512.c (shared code multistepneff509/scripts/common509.h, mirrored here):
   node image z (root z = 0), coin c = (3 - z) mod 4, children t = c and c + 4, child image step(z + t * P^d), weight x^popcount(t),
   a node is PAID when its last digit t != 0. Free run r(z) = number of consecutive steps from z with z = 3 mod 4 (capped at RC).
   Machines: B32 (+5,+9) P = 9; B32P (+5,-7) P = 9; B52 (25y+5, 25y+1) P = 25; TWIN98 (C2 control) z -> (9z + d)/8, d = -9z mod 8 in [-3,4],
   every step legal, so its free run is RC (unbounded) at every node.
   Exact integer counts, per machine:
     CNT[d][r][S]  depth-d nodes with free run r (r = RC means >= RC) and popcount sum S
     INJ[d][r][S]  the same, PAID nodes only           (I_d(x; F_R) = sum_{r >= R} sum_S INJ[d][r][S] x^S)
     MINZ[d][r]    least image at depth d with free run exactly r;  MAXZ[d]  largest image at depth d
   Images: z < 9^MAXD + 8 (9/8)^MAXD < 2^115 for MAXD = 36 on the P = 9 machines; B52 is run to depth 21 (25^21 < 2^98, and its free runs
   stay far below the 26 steps of x 25/8 that would reach 2^128; the engine checks this).  usage: tree553 MACHINE MAXD out.bin out.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define DMAX 36
#define RC 64
#define SM 112
static int mach, MAXD; static u64 PP;
static inline u128 stepz(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  if (mach == 2) return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3;
  { int d = (int)((8 - (int)((9*y) & 7)) & 7); if (d > 4) d -= 8; return (9*y + (u128)(long long)d) >> 3; } }
typedef struct { u64 cnt[DMAX+1][RC+1][SM]; u64 inj[DMAX+1][RC+1][SM]; u128 minz[DMAX+1][RC+1]; u128 maxz[DMAX+1]; } Acc;
static u128 PW[64];
static volatile int overflow = 0;
static inline int fr128(u128 z){ if (mach == 3) return RC; int k = 0; while (k < RC && (z & 3) == 3){ if (z >> 122) overflow = 1; z = stepz(z); k++; } return k; }
static inline void rec(Acc *T, int d, int S, u128 z, int paid){
  int r = fr128(z); T->cnt[d][r][S]++; if (paid) T->inj[d][r][S]++;
  if (z < T->minz[d][r]) T->minz[d][r] = z; if (z > T->maxz[d]) T->maxz[d] = z; }
static void dfs(Acc *T, int d, int S, u128 z, int paid){
  rec(T, d, S, z, paid); if (d == MAXD) return;
  int c = (int)((3 - (int)(z & 3)) & 3);
  dfs(T, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]), c != 0);
  dfs(T, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d]), 1); }
#define FR 10
static int fS[1<<FR], fP[1<<FR]; static u128 fz[1<<FR]; static int nf;
static void gen(Acc *T, int d, int S, u128 z, int paid){
  if (d == FR){ fS[nf] = S; fz[nf] = z; fP[nf] = paid; nf++; return; }
  rec(T, d, S, z, paid);
  int c = (int)((3 - (int)(z & 3)) & 3);
  gen(T, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]), c != 0);
  gen(T, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d]), 1); }
int main(int argc, char **argv){
  const char *m = argv[1]; MAXD = atoi(argv[2]);
  if (!strcmp(m, "B32")){ mach = 0; PP = 9; } else if (!strcmp(m, "B32P")){ mach = 1; PP = 9; } else if (!strcmp(m, "B52")){ mach = 2; PP = 25; } else { mach = 3; PP = 9; }
  if (MAXD > DMAX || MAXD < FR || (mach == 2 && MAXD > 21)) { fprintf(stderr, "bad depth\n"); return 1; }
  PW[0] = 1; for (int i = 1; i < 40; i++) PW[i] = PW[i-1]*PP;
  double t0 = omp_get_wtime(); int nt = omp_get_max_threads();
  Acc **acc = calloc(nt, sizeof(Acc*));
  for (int i = 0; i < nt; i++){ acc[i] = calloc(1, sizeof(Acc)); memset(acc[i]->minz, 0xff, sizeof acc[i]->minz); }
  nf = 0; gen(acc[0], 0, 0, 0, 0);
  #pragma omp parallel for schedule(dynamic,1)
  for (int i = 0; i < nf; i++) dfs(acc[omp_get_thread_num()], FR, fS[i], fz[i], fP[i]);
  Acc *T = acc[0];
  for (int t = 1; t < nt; t++){ Acc *B = acc[t];
    u64 *a = &T->cnt[0][0][0], *b = &B->cnt[0][0][0]; size_t n = (sizeof T->cnt + sizeof T->inj) / 8;
    for (size_t i = 0; i < n; i++) a[i] += b[i];
    for (int d = 0; d <= MAXD; d++){ for (int r = 0; r <= RC; r++) if (B->minz[d][r] < T->minz[d][r]) T->minz[d][r] = B->minz[d][r]; if (B->maxz[d] > T->maxz[d]) T->maxz[d] = B->maxz[d]; } }
  FILE *f = fopen(argv[3], "wb"); fwrite(T->cnt, 1, sizeof T->cnt, f); fwrite(T->inj, 1, sizeof T->inj, f); fclose(f);
  FILE *g = fopen(argv[4], "w"); fprintf(g, "MACHINE %s MAXD %d DMAX %d RC %d SM %d sec %.1f\n", m, MAXD, DMAX, RC, SM, omp_get_wtime() - t0);
  for (int d = 0; d <= MAXD; d++){ fprintf(g, "MAXZ %d %llx %llx\n", d, (u64)(T->maxz[d] >> 64), (u64)T->maxz[d]);
    for (int r = 0; r <= RC; r++) if (T->minz[d][r] != ~(u128)0) fprintf(g, "MINZ %d %d %llx %llx\n", d, r, (u64)(T->minz[d][r] >> 64), (u64)T->minz[d][r]); }
  fprintf(g, "OVERFLOW %d\n", overflow); fclose(g); printf("%s depth %d done %.1f s overflow %d\n", m, MAXD, omp_get_wtime() - t0, overflow); return overflow; }
