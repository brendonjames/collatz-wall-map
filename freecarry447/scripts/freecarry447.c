/* Build 447: the switched free-run ladder on the B32 relay, pushed past K = 34.
   Relay (as digitsupply417/free417.c): y = 3 mod 8 -> (9y+5)/8 (letter L), y = 7 mod 8 -> (9y+9)/8 (letter L'); a step is free iff y = 3 mod 4.
   F_k = classes mod 2^(3k-1) of y with k consecutive free steps; m_K = least positive element of F_K.
   Upgrades over free417:  (1) every candidate is a true integer y < incumbent < 2^127, so its K free steps are run in exact u128
   (values grow by 9/8 per step: < 2^127 * (9/8)^K is never needed because we only run steps on y < 2^100 here; checked by guard);
   the modulus 2^(3k-1) may exceed 2^128 and is then never materialised (only the a = 0 lift can be below the incumbent);
   (2) leaf shortcut: once 2^(3k-1) >= incumbent - r, the only descendant of class r that can beat the incumbent is r itself,
   so we test freelen(r) >= K directly;  (3) OpenMP over the 2^(k0-1) level-k0 classes, thread-local incumbents synced often.
   mode ladder: KMIN KMAX DEADLINE_SEC -> lines "K m_K nodes seconds"
   mode switch: KMAX -> exact min y over words with exactly s letter switches, every K <= KMAX, s = 0..K-1 (word DFS, u128)  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static inline u128 step(u128 y){ return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3; }
static inline int freelen(u128 y, int cap){ int k = 0; while (k < cap && (y & 3) == 3){ y = step(y); k++; } return k; }
static void pr(FILE *f, u128 x){ char b[50]; int i = 49; b[i] = 0; if (!x) b[--i] = '0'; while (x){ b[--i] = '0' + (int)(x % 10); x /= 10; } fprintf(f, "%s", b + i); }
static int K; static u128 gbest; static u64 gnodes;
typedef struct { u128 best; u64 nodes; } Loc;
static void dfs(Loc *L, int k, u128 r){
  L->nodes++;
  if ((L->nodes & 0xFFFFF) == 0){
    #pragma omp critical
    { if (L->best < gbest) gbest = L->best; else L->best = gbest; } }
  if (r >= L->best) return;
  if (k == K){ if (r > 0) L->best = r; return; }
  int e = 3*k - 1;
  if (e >= 127 || ((u128)1 << e) >= L->best - r){   /* leaf shortcut: only r itself can still win */
    if (r > 0 && freelen(r, K) >= K) L->best = r; return; }
  u128 mod = (u128)1 << e;
  for (int a = 0; a < 8; a++){
    u128 y = r + (u128)a*mod; if (y >= L->best) break;
    if (freelen(y, k + 1) == k + 1) dfs(L, k + 1, y); } }
static int ncls; static u128 cls[1 << 16];
static void gen(int k, int k0, u128 r){
  if (k == k0){ cls[ncls++] = r; return; }
  u128 mod = (u128)1 << (3*k - 1);
  for (int a = 0; a < 8; a++){ u128 y = r + (u128)a*mod; if (freelen(y, k + 1) == k + 1) gen(k + 1, k0, y); } }
/* switch mode: words w of letters; the set of y following w for n steps is one class mod 2^(3n); build it letter by letter */
static u128 SW[40][40]; static int KM;
static void wdfs(int n, u128 r, int last, int s){
  /* r: class mod 2^(3n) of y whose first n steps follow the word (letters fixed for steps 0..n-1).  a free run of length n needs
     steps 0..n-1 free: the letters of steps 0..n-2 are pinned and step n-1 needs y_(n-1) = 3 mod 4 (either letter).
     Here we pin all n letters; the free-run minimum over (K, s) is min over words of length K (last letter counted). */
  if (n >= 1){ if (r < SW[n][s]) SW[n][s] = r; }
  if (n == KM) return;
  u128 mod = (u128)1 << (3*n);
  for (int a = 0; a < 8; a++){
    u128 y = r + (u128)a*mod; u128 z = y; int ok = 1; int lt = -1;
    for (int i = 0; i <= n; i++){ int q = (int)(z & 7); if (q != 3 && q != 7){ ok = 0; break; } lt = (q == 7); z = step(z); }
    if (!ok) continue;
    /* recompute letter of step n and switch count */
    int ns = s + ((n >= 1 && lt != last) ? 1 : 0);
    wdfs(n + 1, y, lt, ns); } }
int main(int argc, char **argv){
  if (!strcmp(argv[1], "switch")){
    KM = atoi(argv[2]); for (int i = 0; i < 40; i++) for (int j = 0; j < 40; j++) SW[i][j] = ~(u128)0;
    /* words start: n = 0, r = 0 mod 1 */
    wdfs(0, 0, -1, 0);
    for (int n = 1; n <= KM; n++){ printf("S %d", n); for (int s = 0; s < n; s++){ printf(" "); if (SW[n][s] == ~(u128)0) printf("-"); else pr(stdout, SW[n][s]); } printf("\n"); }
    return 0; }
  int KMIN = atoi(argv[2]), KMAX = atoi(argv[3]); double DL = atof(argv[4]); double t0 = omp_get_wtime();
  int k0 = 12; ncls = 0; gen(1, k0, 3);
  for (K = KMIN; K <= KMAX; K++){
    double ts = omp_get_wtime(); if (ts - t0 > DL){ printf("DEADLINE before K %d\n", K); break; }
    gbest = ((u128)1) << 127; gnodes = 0;
    if (K <= k0){ /* small K: plain */ Loc L = {gbest, 0}; dfs(&L, 1, 3); gbest = L.best; gnodes = L.nodes; }
    else {
      #pragma omp parallel
      { Loc L = {gbest, 0};
        #pragma omp for schedule(dynamic, 1)
        for (int i = 0; i < ncls; i++) dfs(&L, k0, cls[i]);
        #pragma omp critical
        { if (L.best < gbest) gbest = L.best; gnodes += L.nodes; } } }
    printf("K %d m_K ", K); pr(stdout, gbest); printf(" nodes %llu sec %.1f check %d\n", (unsigned long long)gnodes, omp_get_wtime() - ts, freelen(gbest, K + 5)); fflush(stdout); }
  return 0; }
