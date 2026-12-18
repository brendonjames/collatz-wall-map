/* Build 516 (transposition-table variant, measurement only): Build 478's certifier plus a transposition table on (depth d, image z mod 2^(3k-1)), k = m - d remaining steps.
   The least remaining cost to reach depth m depends only on d and z mod 2^(3k-1) (each step eats 3 low bits; the last step needs 2),
   so a node whose key was already reached with cost S' <= S is dominated and is cut. Sound for UNSAT and SAT alike.
   Original header follows.
   Build 478: (a) exhaustive zero-run caps on the B32 relay tree, (b) the 449 certifier upgraded with a coarse k = 6 lookahead.
   Tree exactly as carrydebt449/bbtax449.c: depth-d node image z (root 0), phase 9^d, coin c = (3 - z) mod 4, children t = c, c+4
   (octal input digit), cost popcount(t), next image step(z + t 9^d), step(y) = (9y+5)/8 if y = 3 mod 8 else (9y+9)/8.
   Arithmetic: 5 x 64-bit limbs, exact while every step has 3 valid low bits: m <= 106.
   mode cap W DMAX : every node of total cost <= W (the whole budget-W tree; it is finite on this ghost-free relay), recording
        for each zero-digit run that is later followed by a nonzero digit (a PRE-SEAM run) its length and start depth, and the
        longest trailing run (post-seam).  Prints the max pre-seam run by start depth (d <= DMAX) and overall.
   mode cert DEADLINE "m K type" ... : UNSAT/SAT runs at given (m, budget K); lookahead = max(exact k<=5 table, coarse k=6 table).
        coarse k = 6 table: LB6c(z mod 2^17, d mod 2^10) = min over all d' = d mod 2^10 (d' mod 2^14) of the exact 6-level minimum
        (a lower bound for every true phase, hence admissible).                                                                 */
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
static unsigned char *LB[KL + 1]; static int LBz[KL + 1], LBd[KL + 1];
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
#define C6Z 17
#define C6D 10
static unsigned char *LB6c;
static void build_lb6c(void){
  size_t n = ((size_t)1 << C6Z) << C6D; LB6c = malloc(n); memset(LB6c, 99, n);
  u64 zm = ((u64)1 << C6Z) - 1; int zb5 = LBz[5]; u64 dm5 = ((u64)1 << LBd[5]) - 1;
  #pragma omp parallel for schedule(dynamic, 16)
  for (u64 d = 0; d < ((u64)1 << 14); d++){                 /* exact phase class mod 2^14 for k = 6 */
    u64 h = 1, b = 9; u64 e = d; while (e){ if (e & 1) h = (h * b) & zm; b = (b * b) & zm; e >>= 1; }
    u64 dc = d & (((u64)1 << C6D) - 1);
    for (u64 z = 0; z <= zm; z++){
      int c = (int)((3 - (z & 3)) & 3); int best = 99;
      for (int q = 0; q < 2; q++){ int t = c + 4*q; int cost = __builtin_popcount(t);
        u64 y = (z + (u64)t*h) & zm; u64 z2 = (((y & 7) == 3) ? (9*y + 5) : (9*y + 9)) >> 3;
        cost += LB[5][(((d + 1) & dm5) << zb5) | (z2 & (((u64)1 << zb5) - 1))]; if (cost < best) best = cost; }
      unsigned char *p = &LB6c[(dc << C6Z) | z];
      if (best < *p){
        #pragma omp critical
        { if (best < *p) *p = (unsigned char)best; } } } } }
static inline int lb(int k, int d, U z){ if (k <= 0) return 0;
  if (k >= 6){ int a = LB6c[(((u64)d & (((u64)1 << C6D) - 1)) << C6Z) | (z.w[0] & (((u64)1 << C6Z) - 1))];
    int b = LB[5][(((u64)d & (((u64)1 << LBd[5]) - 1)) << LBz[5]) | (z.w[0] & (((u64)1 << LBz[5]) - 1))]; return a > b ? a : b; }
  return LB[k][(((u64)d & (((u64)1 << LBd[k]) - 1)) << LBz[k]) | (z.w[0] & (((u64)1 << LBz[k]) - 1))]; }
static int USE6 = 1;
static inline int lbx(int k, int d, U z){ if (!USE6 && k > 5) k = 5; return lb(k, d, z); }
/* ---------- transposition table ---------- */
static int M, KB;
#include <stdatomic.h>
static _Atomic u64 *TT; static u64 TTMASK; static int TTKMIN = 6, TTKMAX = 21; static u64 tt_hits, tt_full;
static inline u64 mix(u64 x){ x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
/* entry: [63..57] d (7 bits) | [56..51] S (6 bits) | [50..0] residue tag (51 bits, residue < 2^62 hashed down) ; 0 = empty */
static inline int tt_probe(int d, int S, U z){   /* returns 1 if dominated (cut), 0 otherwise (and records) */
  int k = M - d; if (k < TTKMIN || k > TTKMAX) return 0;
  u64 r = z.w[0] & ((3*k - 1 >= 64) ? ~0ULL : (((u64)1 << (3*k - 1)) - 1));
  u64 h = mix(r * 131 + (u64)d); u64 tag = (mix(h ^ 0x9e3779b97f4a7c15ULL) & (((u64)1 << 51) - 1)) | 1;
  u64 want = ((u64)d << 57) | tag;
  for (int p = 0; p < 16; p++){
    u64 i = (h + p) & TTMASK; u64 cur = atomic_load_explicit(&TT[i], memory_order_relaxed);
    while (1){
      if (cur == 0){ u64 nw = want | ((u64)S << 51);
        if (atomic_compare_exchange_weak(&TT[i], &cur, nw)) return 0; continue; }
      if ((cur & ~(((u64)63) << 51)) != want) break;              /* other key: next slot */
      int Sold = (int)((cur >> 51) & 63);
      if (Sold <= S){ __atomic_fetch_add(&tt_hits, 1, __ATOMIC_RELAXED); return 1; }  /* dominated */
      u64 nw = want | ((u64)S << 51);
      if (atomic_compare_exchange_weak(&TT[i], &cur, nw)) return 0; }
  }
  return 0; }  /* table neighbourhood full: no cut (always sound) */
/* ---------- cert ---------- */
static int M, KB; static volatile int found; static int wit[128];
static u64 dfs(int d, int S, U z, int *dig){
  if (found) return 0;
  if (S + lbx(M - d, d, z) > KB) return 1;
  if (TT && tt_probe(d, S, z)) return 1;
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
  if (S + lbx(M - d, d, z) > KB) return;
  if (d == F){ FR[nf].S = S; FR[nf].z = z; memcpy(FR[nf].dig, dig, sizeof(int) * F); nf++; return; }
  int c = (int)((3 - (z.w[0] & 3)) & 3);
  for (int q = 0; q < 2; q++){ int t = c + 4*q; dig[d] = t; gen(d + 1, S + __builtin_popcount(t), stepU(addmul(z, H[d], t)), dig, F); } }
static int run(int m, int K, u64 *nodes){
  M = m; KB = K; found = 0; int F = m < 14 ? m : 14; nf = 0; int dig[128]; U z0; memset(&z0, 0, sizeof z0);
  gen(0, 0, z0, dig, F); u64 tot = 0;
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:tot)
  for (int i = 0; i < nf; i++){ if (found) continue; int dg[128]; memcpy(dg, FR[i].dig, sizeof(int) * F); tot += dfs(F, FR[i].S, FR[i].z, dg); }
  *nodes = tot + nf; return found; }
/* ---------- allsat: every input of cost <= K surviving m steps; max pre-seam zero run among them ---------- */
typedef struct { u64 nsol, nodes; int premax, postmax, depthmax; int wit[128]; } AS;
static void adfs(AS *A, int d, int S, U z, int *dig){
  A->nodes++;
  if (S + lbx(M - d, d, z) > KB) return;
  if (d == M){
    int last = -1; for (int i = 0; i < M; i++) if (dig[i]) last = i;
    int run = 0, best = 0, bstart = 0;
    for (int i = 0; i < last; i++){ if (dig[i] == 0){ run++; if (run > best){ best = run; bstart = i - run + 1; } } else run = 0; }
    A->nsol++; if (best > A->premax || A->nsol == 1){ if (best > A->premax) A->premax = best; A->depthmax = bstart; memcpy(A->wit, dig, sizeof(int) * M); }
    if (M - 1 - last > A->postmax) A->postmax = M - 1 - last;
    return; }
  int c = (int)((3 - (z.w[0] & 3)) & 3);
  for (int q = 0; q < 2; q++){ int t = c + 4*q; dig[d] = t; adfs(A, d + 1, S + __builtin_popcount(t), stepU(addmul(z, H[d], t)), dig); } }
/* ---------- cap ---------- */
#define DM 128
typedef struct { int premax[DM]; int postmax; u64 nodes; int maxdepth; } Cap;
static int WB;
static void cdfs(Cap *C, int d, int S, U z, int run, int rstart){
  C->nodes++; if (d > C->maxdepth) C->maxdepth = d;
  if (d >= DM - 1){ fprintf(stderr, "depth overflow\n"); exit(1); }
  int c = (int)((3 - (z.w[0] & 3)) & 3); int any = 0;
  for (int q = 0; q < 2; q++){ int t = c + 4*q; int cost = __builtin_popcount(t); if (S + cost > WB) continue; any = 1;
    if (t == 0) cdfs(C, d + 1, S, stepU(addmul(z, H[d], t)), run + 1, run == 0 ? d : rstart);
    else { if (run > 0 && run > C->premax[rstart]) C->premax[rstart] = run;
           cdfs(C, d + 1, S + cost, stepU(addmul(z, H[d], t)), 0, -1); } }
  if (!any || c != 0){ /* branch can't take a zero digit here: a running zero run (if any) ends without a later nonzero digit only if no child fits */ }
  if (!any && run > C->postmax) C->postmax = run; }
int main(int argc, char **argv){
  H[0].w[0] = 1; for (int i = 1; i < NL; i++) H[0].w[i] = 0; for (int i = 1; i < 128; i++){ U z; memset(&z, 0, sizeof z); H[i] = addmul(z, H[i-1], 9); }
  double t0 = omp_get_wtime(); build_lb();
  if (!strcmp(argv[1], "cap")){
    WB = atoi(argv[2]); int DMAX = atoi(argv[3]);
    /* parallel over a depth-10 frontier of the budget tree */
    int F = 10; typedef struct { int d, S, run, rs; U z; } N; N *fr = malloc(sizeof(N) * (1 << F)); int nfr = 0;
    Cap G; memset(&G, 0, sizeof G); for (int i = 0; i < DM; i++) G.premax[i] = 0;
    /* BFS to depth F, recording runs on the way like cdfs does */
    N *cur = malloc(sizeof(N) * (1 << F)), *nxt = malloc(sizeof(N) * (1 << F)); int nc = 1; memset(&cur[0], 0, sizeof(N));
    for (int d = 0; d < F; d++){ int nn = 0;
      for (int i = 0; i < nc; i++){ N v = cur[i]; G.nodes++; int c = (int)((3 - (v.z.w[0] & 3)) & 3); int any = 0;
        for (int q = 0; q < 2; q++){ int t = c + 4*q; int cost = __builtin_popcount(t); if (v.S + cost > WB) continue; any = 1;
          N w = v; w.d = d + 1; w.z = stepU(addmul(v.z, H[d], t));
          if (t == 0){ w.rs = v.run == 0 ? d : v.rs; w.run = v.run + 1; }
          else { if (v.run > 0 && v.run > G.premax[v.rs]) G.premax[v.rs] = v.run; w.run = 0; w.rs = -1; w.S = v.S + cost; }
          nxt[nn++] = w; }
        if (!any && v.run > G.postmax) G.postmax = v.run; }
      if (nn) G.maxdepth = d + 1; N *tmp = cur; cur = nxt; nxt = tmp; nc = nn; }
    for (int i = 0; i < nc; i++) fr[nfr++] = cur[i];
    int nt = omp_get_max_threads(); Cap *loc = calloc(nt, sizeof(Cap));
    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < nfr; i++){ Cap *C = &loc[omp_get_thread_num()]; cdfs(C, fr[i].d, fr[i].S, fr[i].z, fr[i].run, fr[i].rs); }
    for (int t = 0; t < nt; t++){ G.nodes += loc[t].nodes; if (loc[t].postmax > G.postmax) G.postmax = loc[t].postmax; if (loc[t].maxdepth > G.maxdepth) G.maxdepth = loc[t].maxdepth;
      for (int i = 0; i < DM; i++) if (loc[t].premax[i] > G.premax[i]) G.premax[i] = loc[t].premax[i]; }
    int over = 0; for (int i = 0; i < DM; i++) if (G.premax[i] > over) over = G.premax[i];
    printf("CAP W %d nodes %llu maxdepth %d premax %d postmax %d sec %.1f bydepth", WB, (unsigned long long)G.nodes, G.maxdepth, over, G.postmax, omp_get_wtime() - t0);
    for (int i = 0; i <= DMAX; i++) printf(" %d", G.premax[i]); printf("\n"); return 0; }
  if (!strcmp(argv[1], "allsat")){
    USE6 = 0; FR = malloc(sizeof(Fr) << 14);
    for (int a = 2; a + 1 < argc; a += 2){
      int m = atoi(argv[a]), K = atoi(argv[a+1]); double ts = omp_get_wtime();
      M = m; KB = K; int F = m < 14 ? m : 14; nf = 0; int dig[128]; U z0; memset(&z0, 0, sizeof z0); gen(0, 0, z0, dig, F);
      int nt = omp_get_max_threads(); AS *loc = calloc(nt, sizeof(AS));
      #pragma omp parallel for schedule(dynamic, 1)
      for (int i = 0; i < nf; i++){ int dg[128]; memcpy(dg, FR[i].dig, sizeof(int) * F); adfs(&loc[omp_get_thread_num()], F, FR[i].S, FR[i].z, dg); }
      AS G; memset(&G, 0, sizeof G); int bt = -1;
      for (int t = 0; t < nt; t++){ G.nsol += loc[t].nsol; G.nodes += loc[t].nodes; if (loc[t].postmax > G.postmax) G.postmax = loc[t].postmax;
        if (loc[t].nsol && (bt < 0 || loc[t].premax > G.premax)){ G.premax = loc[t].premax; bt = t; } }
      printf("ALLSAT m %d K %d solutions %llu premax %d (run starts at depth %d) postmax %d nodes %llu %.1fs digits", m, K, (unsigned long long)G.nsol, G.premax,
             bt >= 0 ? loc[bt].depthmax : -1, G.postmax, (unsigned long long)G.nodes, omp_get_wtime() - ts);
      if (bt >= 0) for (int i = 0; i < m; i++) printf(" %d", loc[bt].wit[i]); printf("\n"); fflush(stdout); free(loc); }
    return 0; }
  /* cert */
  USE6 = atoi(argv[2]); double DL = atof(argv[3]);
  if (USE6){ build_lb6c(); }
  { char *e = getenv("TTBITS"); int b = e ? atoi(e) : 0; if (b){ TT = calloc((size_t)1 << b, 8); TTMASK = ((u64)1 << b) - 1; }
    char *a = getenv("TTKMIN"); if (a) TTKMIN = atoi(a); char *c2 = getenv("TTKMAX"); if (c2) TTKMAX = atoi(c2);
    printf("TT bits %d kmin %d kmax %d\n", b, TTKMIN, TTKMAX); }
  printf("LB tables built %.1f s (k6 coarse: %d)\n", omp_get_wtime() - t0, USE6); fflush(stdout);
  FR = malloc(sizeof(Fr) << 14);
  for (int a = 4; a + 2 < argc; a += 3){
    if (omp_get_wtime() - t0 > DL){ printf("DEADLINE before m %s K %s\n", argv[a], argv[a+1]); break; }
    int m = atoi(argv[a]), K = atoi(argv[a+1]); int want = !strcmp(argv[a+2], "SAT"); u64 n; double ts = omp_get_wtime();
    if (TT) memset((void*)TT, 0, (TTMASK + 1) * 8);
    int f = run(m, K, &n); double te = omp_get_wtime();
    int ws = 0; for (int i = 0; i < m; i++) ws += __builtin_popcount(wit[i]);
    printf("m %d K %d want %s found %s %s nodes %llu %.1fs", m, K, want ? "SAT" : "UNSAT", f ? "yes" : "no", (f == want) ? "OK" : "MISMATCH", (unsigned long long)n, te - ts);
    if (f){ printf(" weight %d digits", ws); for (int i = 0; i < m; i++) printf(" %d", wit[i]); }
    printf(" tt_cuts %llu\n", (unsigned long long)tt_hits); tt_hits = 0; fflush(stdout); }
  return 0; }
