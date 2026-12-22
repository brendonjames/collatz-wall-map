/* Build 556 control: Build 554 tree554.c with an optional root-digit filter (argv[4] = 3 keeps only the subtree of root digit 3,
   i.e. drops every start T = 7 mod 8: the B32P ghost T = 7 and its whole 7-prefix octal halo). Otherwise identical.
   Original header follows.
   Build 554 Part B: the depth-36 residue histogram of the pre-seam digit tree (B32 and B32P).
   Tree and machines exactly as drainbridge553/scripts/tree553.c (and occupancylock512/scripts/tree512.c):
   node image z (root z = 0), coin c = (3 - z) mod 4, children t = c and c + 4, child image step(z + t * P^d), weight x^popcount(t).
   No free-run test here (it is not needed: Z_d counts every depth-d node), so the walk is the bare tree.
   Exact integer counts:
     HIST[d][u][S]  depth-d nodes with z = u mod 2^14 and popcount sum S   (14 = 3k - 1 for k = 5; every k <= 5 reads it mod 2^(3k-1))
   Summing HIST over u gives CNT[d][S] = the coefficients of Z_d(x); the analysis checks these against Build 553's counts.
   Images: z < 9^36 + 8 (9/8)^36 < 2^115, so u128 is exact.   usage: tree554 MACHINE MAXD out.bin   (out: HIST as u64, d-major) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define DMAX 36
#define UB 14
#define SM 112
static int mach, MAXD; static u64 PP;
static inline u128 stepz(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3; }
static u128 PW[64];
#define HSZ ((size_t)(DMAX+1) * (1u << UB) * SM)
static inline void rec(u64 *H, int d, int S, u128 z){ H[((size_t)d << UB | ((u64)z & ((1u << UB) - 1))) * SM + S]++; }
static void dfs(u64 *H, int d, int S, u128 z){
  rec(H, d, S, z); if (d == MAXD) return;
  int c = (int)((3 - (int)(z & 3)) & 3);
  dfs(H, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]));
  dfs(H, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d])); }
#define FR 10
static int fS[1<<FR]; static u128 fz[1<<FR]; static int nf; static int ROOT = -1;
static void gen(u64 *H, int d, int S, u128 z){
  if (d == FR){ fS[nf] = S; fz[nf] = z; nf++; return; }
  rec(H, d, S, z);
  int c = (int)((3 - (int)(z & 3)) & 3);
  if (d == 0 && ROOT >= 0){ gen(H, 1, S + __builtin_popcount(ROOT), stepz(z + (u128)ROOT*PW[0])); return; }
  gen(H, d+1, S + __builtin_popcount(c), stepz(z + (u128)c*PW[d]));
  gen(H, d+1, S + __builtin_popcount(c+4), stepz(z + (u128)(c+4)*PW[d])); }
int main(int argc, char **argv){
  if (argc < 4) return 1;
  const char *m = argv[1]; MAXD = atoi(argv[2]); if (argc > 4) ROOT = atoi(argv[4]);
  if (!strcmp(m, "B32")) mach = 0; else if (!strcmp(m, "B32P")) mach = 1; else { fprintf(stderr, "B32 or B32P\n"); return 1; }
  PP = 9; if (MAXD > DMAX || MAXD < FR) { fprintf(stderr, "bad depth\n"); return 1; }
  PW[0] = 1; for (int i = 1; i < 40; i++) PW[i] = PW[i-1]*PP;
  double t0 = omp_get_wtime(); int nt = omp_get_max_threads();
  u64 **acc = calloc(nt, sizeof(u64*));
  for (int i = 0; i < nt; i++){ acc[i] = calloc(HSZ, sizeof(u64)); if (!acc[i]) { fprintf(stderr, "oom\n"); return 1; } }
  nf = 0; gen(acc[0], 0, 0, 0);
  #pragma omp parallel for schedule(dynamic,1)
  for (int i = 0; i < nf; i++) dfs(acc[omp_get_thread_num()], FR, fS[i], fz[i]);
  for (int t = 1; t < nt; t++){ u64 *a = acc[0], *b = acc[t]; for (size_t i = 0; i < HSZ; i++) a[i] += b[i]; free(b); }
  FILE *f = fopen(argv[3], "wb"); fwrite(acc[0], sizeof(u64), ((size_t)(MAXD+1) << UB) * SM, f); fclose(f);
  printf("%s depth %d threads %d done %.1f s\n", m, MAXD, nt, omp_get_wtime() - t0); return 0; }
