/* Build 475: cofactor refund ledger on the relay y = 3 mod 8 -> (9y+E3)/8 (letter L), y = 7 mod 8 -> (9y+E7)/8 (letter L').
   A step is free iff y = 3 mod 4.  F_K = classes mod 2^(3K-1) with K consecutive free steps (2^(K-1) of them).
   Every class r at level k (mod 2^(3k-1)) has exactly two children r + a*2^(3k-1), a in 0..7 (one per letter of step k-1... checked).
   mode tree E3 E7 KMAX : enumerate the whole F_k tree to KMAX, per level print
       min r, digit histogram of children, P(zero digit child exists), P(zero child | parent digit zero), max terminal zero streak,
       and the refund ledger: refund(w) = 3k-1 - log2 r_w, split by whether the child step is a letter switch.
   mode ladder E3 E7 KMIN KMAX DEADLINE : exact m_K by branch and bound (freecarry447 engine, offsets as parameters).        */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static long E3, E7;
static inline u128 step(u128 y){ return ((y & 7) == 3) ? (9*y + (u128)E3) >> 3 : (9*y + (u128)E7) >> 3; }
static inline int freelen(u128 y, int cap){ int k = 0; while (k < cap && (y & 3) == 3){ y = step(y); k++; } return k; }
static void pr(FILE *f, u128 x){ char b[50]; int i = 49; b[i] = 0; if (!x) b[--i] = '0'; while (x){ b[--i] = '0' + (int)(x % 10); x /= 10; } fprintf(f, "%s", b + i); }
/* ---------- tree mode ---------- */
#define KM 26
static int KMAX;
static u64 nodes[KM+2], dig[KM+2][8], haszero[KM+2], zpar[KM+2], zparz[KM+2], swz[KM+2], sw[KM+2], nswz[KM+2], nsw[KM+2];
static u64 pairh[KM+2][8][8]; static u128 minr[KM+2]; static int maxstreak[KM+2];
static double refsum[KM+2], refmax[KM+2];
static u64 streakhist[KM+2][KM+2];
/* letter of step t for y: (y_t & 7)==7 ? 1 : 0 */
static void tdfs(int k, u128 r, int pdig, int streak, int lastletter){
  /* r: class mod 2^(3k-1) with k free steps; pdig = digit used to reach r from its parent (-1 at root) */
  nodes[k]++; if (r < minr[k]) minr[k] = r;
  if (r > 0){ double R = (3*k - 1) - log2((double)r); refsum[k] += R; if (R > refmax[k]) refmax[k] = R; }
  if (streak > maxstreak[k]) maxstreak[k] = streak;
  streakhist[k][streak]++;
  if (k == KMAX) return;
  u128 mod = (u128)1 << (3*k - 1); int z = 0, nch = 0, ch[2];
  for (int a = 0; a < 8; a++){
    u128 y = r + (u128)a*mod;
    if (freelen(y, k + 1) == k + 1){
      ch[nch < 2 ? nch : 1] = a; nch++; dig[k][a]++; if (a == 0) z = 1;
      /* letter of step k-1 (the step that the new constraint pins): y_(k-1) mod 8 */
      u128 t = y; for (int i = 0; i < k - 1; i++) t = step(t); int let = ((t & 7) == 7);
      int isw = (k >= 2 && let != lastletter);
      if (isw){ sw[k]++; if (a == 0) swz[k]++; } else { nsw[k]++; if (a == 0) nswz[k]++; }
      tdfs(k + 1, y, a, a == 0 ? streak + 1 : 0, let); } }
  if (nch != 2){ fprintf(stderr, "child count %d at k %d\n", nch, k); exit(1); }
  pairh[k][ch[0]][ch[1]]++;
  if (z) haszero[k]++;
  if (pdig == 0){ zpar[k]++; if (z) zparz[k]++; } }
/* ---------- ladder mode (447 engine) ---------- */
static int K; static u128 gbest;
typedef struct { u128 best; u64 nodes; } Loc;
static void dfs(Loc *L, int k, u128 r){
  L->nodes++;
  if ((L->nodes & 0xFFFFF) == 0){
    #pragma omp critical
    { if (L->best < gbest) gbest = L->best; else L->best = gbest; } }
  if (r >= L->best) return;
  if (k == K){ if (r > 0) L->best = r; return; }
  int e = 3*k - 1;
  if (e >= 127 || ((u128)1 << e) >= L->best - r){ if (r > 0 && freelen(r, K) >= K) L->best = r; return; }
  u128 mod = (u128)1 << e;
  for (int a = 0; a < 8; a++){ u128 y = r + (u128)a*mod; if (y >= L->best) break; if (freelen(y, k + 1) == k + 1) dfs(L, k + 1, y); } }
static int ncls; static u128 cls[1 << 16];
static void gen(int k, int k0, u128 r){
  if (k == k0){ cls[ncls++] = r; return; }
  u128 mod = (u128)1 << (3*k - 1);
  for (int a = 0; a < 8; a++){ u128 y = r + (u128)a*mod; if (freelen(y, k + 1) == k + 1) gen(k + 1, k0, y); } }
int main(int argc, char **argv){
  E3 = atol(argv[2]); E7 = atol(argv[3]);
  if (!strcmp(argv[1], "tree")){
    KMAX = atoi(argv[4]); for (int k = 0; k <= KM; k++) minr[k] = ~(u128)0;
    /* root: class 3 mod 4 at k = 1 (2 bits) */
    tdfs(1, 3, -1, 0, -1);
    for (int k = 1; k <= KMAX; k++){
      printf("k %d nodes %llu min ", k, (unsigned long long)nodes[k]); pr(stdout, minr[k]);
      printf(" refmax %.4f refmean %.4f maxstreak %d", refmax[k], refsum[k]/nodes[k], maxstreak[k]);
      if (k < KMAX){
        printf(" digits"); for (int a = 0; a < 8; a++) printf(" %llu", (unsigned long long)dig[k][a]);
        printf(" Pzero %.5f Pzero|zero %.5f (%llu/%llu) Pzero|switch %.5f Pzero|stay %.5f",
          (double)haszero[k]/nodes[k], zpar[k] ? (double)zparz[k]/zpar[k] : -1.0, (unsigned long long)zparz[k], (unsigned long long)zpar[k],
          sw[k] ? (double)swz[k]/sw[k] : -1.0, nsw[k] ? (double)nswz[k]/nsw[k] : -1.0); }
      if (k < KMAX){ printf(" pairs"); for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++) if (pairh[k][a][b]) printf(" %d%d:%llu", a, b, (unsigned long long)pairh[k][a][b]); }
      printf(" streakhist"); for (int s = 0; s <= maxstreak[k]; s++) printf(" %llu", (unsigned long long)streakhist[k][s]);
      printf("\n"); }
    return 0; }
  int KMIN = atoi(argv[4]), KMX = atoi(argv[5]); double DL = atof(argv[6]); double t0 = omp_get_wtime();
  int k0 = 12; ncls = 0; gen(1, k0, 3);
  for (K = KMIN; K <= KMX; K++){
    double ts = omp_get_wtime(); if (ts - t0 > DL){ printf("DEADLINE before K %d\n", K); break; }
    gbest = ((u128)1) << 127; u64 gn = 0;
    if (K <= k0){ Loc L = {gbest, 0}; dfs(&L, 1, 3); gbest = L.best; gn = L.nodes; }
    else {
      #pragma omp parallel
      { Loc L = {gbest, 0};
        #pragma omp for schedule(dynamic, 1)
        for (int i = 0; i < ncls; i++) dfs(&L, k0, cls[i]);
        #pragma omp critical
        { if (L.best < gbest) gbest = L.best; gn += L.nodes; } } }
    printf("K %d m_K ", K); pr(stdout, gbest); printf(" log2/K %.4f nodes %llu sec %.1f check %d\n", log2((double)gbest)/K, (unsigned long long)gn, omp_get_wtime() - ts, freelen(gbest, K + 5)); fflush(stdout); }
  return 0; }
