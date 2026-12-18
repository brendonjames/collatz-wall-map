/* Build 449: independent monotone branch-and-bound certifier for tau_m* = s_min(m) on the B32 relay tree.
   Tree exactly as key3golden415 / key2audit400: depth-d node image z (root 0), phase h = 9^d, coin c = (3 - z) mod 4,
   children t = c, c + 4 (the octal input digit t_d), cost popcount(t), next image step(z + t h),
   step(y) = (9y + 5)/8 if y = 3 mod 8 else (9y + 9)/8.  tau_m(branch) = S_2(r_m) = sum of digit popcounts: non-decreasing
   down every branch (PROVED: appending a digit adds a popcount >= 0), so any prefix with S >= K can be pruned rigorously.
   Lookahead (built here from scratch): LB_k(z mod 2^(3k-1), d mod 2^(3k-4)) = exact min cost of the next k levels,
   k <= 5, by backward dynamic programming over residues; admissible because the next k digit choices only read those bits.
   Arithmetic: z kept exactly mod 2^256 (4 limbs) -- every step needs 3 more low bits, so m <= 84 is exact (the first run used 3 limbs, exact to m = 63).
   usage: bbtax449 MFROM MTO DEADLINE_SEC < incumbents (lines "m s")   -> for each m: UNSAT check at K = s-1, SAT at K = s. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
typedef struct { u64 w[4]; } U;
static inline U addmul(U a, U h, int t){ U r; u128 c = 0;
  for (int i = 0; i < 4; i++){ c += (u128)a.w[i] + (u128)h.w[i] * (u64)t; r.w[i] = (u64)c; c >>= 64; } return r; }
static inline U stepU(U y){ u64 e = ((y.w[0] & 7) == 3) ? 5 : 9; U r; u128 c = e;
  for (int i = 0; i < 4; i++){ c += (u128)y.w[i] * 9; r.w[i] = (u64)c; c >>= 64; }
  /* >> 3 */ U s; s.w[0] = (r.w[0] >> 3) | (r.w[1] << 61); s.w[1] = (r.w[1] >> 3) | (r.w[2] << 61); s.w[2] = (r.w[2] >> 3) | (r.w[3] << 61); s.w[3] = r.w[3] >> 3; return s; }
static U H[100];
#define KL 5
static unsigned char *LB[KL + 1]; static int LBz[KL + 1], LBd[KL + 1];
static u64 step64(u64 y, u64 mask){ return (((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3) & mask; }
static void build_lb(void){
  for (int k = 1; k <= KL; k++){
    int zb = 3*k - 1, db = 3*k - 4 > 0 ? 3*k - 4 : 0; LBz[k] = zb; LBd[k] = db;
    size_t n = ((size_t)1 << zb) << db; LB[k] = malloc(n);
    u64 zm = ((u64)1 << zb) - 1;
    for (u64 d = 0; d < ((u64)1 << db); d++){
      u64 h = 1; for (u64 i = 0; i < d; i++) h = (h * 9) & zm;   /* phase 9^d mod 2^zb (period 2^(zb-3) divides 2^db) */
      for (u64 z = 0; z <= zm; z++){
        int c = (int)((3 - (z & 3)) & 3); int best = 99;
        for (int q = 0; q < 2; q++){ int t = c + 4*q; int cost = __builtin_popcount(t);
          if (k > 1){ u64 y = (z + (u64)t*h) & zm; u64 z2 = (((y & 7) == 3) ? (9*y + 5) : (9*y + 9)) >> 3; /* exact mod 2^(zb-3) */
            int zb2 = LBz[k-1]; u64 d2 = (d + 1) & (((u64)1 << LBd[k-1]) - 1);
            cost += LB[k-1][(d2 << zb2) | (z2 & (((u64)1 << zb2) - 1))]; }
          if (cost < best) best = cost; }
        LB[k][(d << zb) | z] = (unsigned char)best; } } } }
static inline int lb(int k, int d, U z){ if (k <= 0) return 0; if (k > KL) k = KL;
  return LB[k][(((u64)d & (((u64)1 << LBd[k]) - 1)) << LBz[k]) | (z.w[0] & (((u64)1 << LBz[k]) - 1))]; }
static int M, KB; static volatile int found; static int wit[100], W[100];
static u64 dfs(int d, int S, U z, int *dig){
  if (found) return 0;
  if (S + lb(M - d, d, z) > KB) return 1;
  if (d == M){
    #pragma omp critical
    { if (!found){ found = 1; memcpy(wit, dig, sizeof(int) * M); } }
    return 1; }
  int c = (int)((3 - (z.w[0] & 3)) & 3); u64 n = 1;
  int ts[2] = {c, c + 4}; if (__builtin_popcount(c + 4) < __builtin_popcount(c)){ ts[0] = c + 4; ts[1] = c; }
  for (int q = 0; q < 2; q++){ int t = ts[q]; dig[d] = t; n += dfs(d + 1, S + __builtin_popcount(t), stepU(addmul(z, H[d], t)), dig); }
  return n; }
typedef struct { int S; U z; int dig[16]; } Fr; static Fr *FR; static int nf;
static void gen(int d, int S, U z, int *dig, int F){
  if (S + lb(M - d, d, z) > KB) return;
  if (d == F){ FR[nf].S = S; FR[nf].z = z; memcpy(FR[nf].dig, dig, sizeof(int) * F); nf++; return; }
  int c = (int)((3 - (z.w[0] & 3)) & 3);
  for (int q = 0; q < 2; q++){ int t = c + 4*q; dig[d] = t; gen(d + 1, S + __builtin_popcount(t), stepU(addmul(z, H[d], t)), dig, F); } }
static int run(int m, int K, u64 *nodes){
  M = m; KB = K; found = 0; int F = m < 14 ? m : 14; nf = 0; int dig[100]; U z0 = {{0, 0, 0, 0}};
  gen(0, 0, z0, dig, F); u64 tot = 0;
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:tot)
  for (int i = 0; i < nf; i++){ if (found) continue; int dg[100]; memcpy(dg, FR[i].dig, sizeof(int) * F); tot += dfs(F, FR[i].S, FR[i].z, dg); }
  *nodes = tot + nf; return found; }
int main(int argc, char **argv){
  int MF = atoi(argv[1]), MT = atoi(argv[2]); if (MT > 84) MT = 84; double DL = atof(argv[3]);
  H[0].w[0] = 1; H[0].w[1] = H[0].w[2] = H[0].w[3] = 0; for (int i = 1; i < 100; i++){ U z = {{0,0,0,0}}; H[i] = addmul(z, H[i-1], 9); }
  double t0 = omp_get_wtime(); build_lb(); printf("LB tables built %.1f s\n", omp_get_wtime() - t0);
  FR = malloc(sizeof(Fr) << 14);
  int inc[100] = {0}; int a, b; while (scanf("%d %d", &a, &b) == 2) if (a < 100) inc[a] = b;
  for (int m = MF; m <= MT; m++){
    if (omp_get_wtime() - t0 > DL){ printf("DEADLINE before m %d\n", m); break; }
    int s = inc[m]; u64 n1, n2; double ts = omp_get_wtime();
    int unsat = !run(m, s - 1, &n1); double t1 = omp_get_wtime();
    int sat = run(m, s, &n2); double t2 = omp_get_wtime();
    int ws = 0; for (int i = 0; i < m; i++) ws += __builtin_popcount(wit[i]);
    printf("m %d s %d UNSAT(K=%d) %s nodes %llu %.1fs | SAT(K=%d) %s nodes %llu %.1fs | witness weight %d digits", m, s, s - 1, unsat ? "yes" : "NO", n1, t1 - ts, s, sat ? "yes" : "NO", n2, t2 - t1, ws);
    for (int i = 0; i < m; i++) printf(" %d", wit[i]); printf("\n"); fflush(stdout); }
  return 0; }
