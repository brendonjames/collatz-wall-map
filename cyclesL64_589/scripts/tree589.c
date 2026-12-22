/* Build 589: copied verbatim from beam262k_537/scripts/tree537.c (read-only).
   Build 497 E2: tree468.c (copied logic) made faster and widened past 64 bits.
   Changes: (1) the next block b is computed directly, b = (RES - z) * 3^U mod 2^dK (3^U is its own inverse mod 8),
   instead of a search loop; (2) the seed r is unsigned __int128 so B can pass 64; (3) frontier split depth D is a
   parameter (deeper split = finer OpenMP load balance); (4) an overflow guard: every image z is checked < 2^123 before a
   9z step (any hit aborts the run with an error, so no silent wrap); (5) an optional wall-clock cap: tasks not started by
   the cap are skipped and the run is marked PARTIAL.  Letters, cone rule, ordering and tie-breaks are 468's.
   Letters on y: H y even -> y/2 (Kb+1); S y = 1 mod 4 -> (3y+1)/4 (Kb+2, U+1); L y = 3 mod 8 -> (9y+5)/8; l y = 7 mod 8 ->
   (9y+9)/8 (Kb+3, U+2).  Alive while Kb <= FL[U] (exact table).
   usage: tree497 B nthreads D capsec [first_task]   (first_task > 0: only frontier tasks i >= first_task, to finish a capped run)
   prints: B Tmax champion tape ring nodes wall status */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int FL[700], B;
static u128 P3[100];
static const u128 ZLIM = ((u128)1) << 123;
static volatile int OVF = 0;
typedef struct { int T; u128 X; int tape; unsigned long long nodes; } best;
static inline void upd(best *bs, int T, u128 X, int tape){ if (T > bs->T || (T == bs->T && X < bs->X)){ bs->T = T; bs->X = X; bs->tape = tape; } }
static void ring(u128 z, int U, int Kb, int T, u128 r, int tape, best *bs){
  for (;;){
    int q = (int)(z & 7), dK, dU;
    if (!(q & 1)){ dK = 1; dU = 0; } else if ((q & 3) == 1){ dK = 2; dU = 1; } else { dK = 3; dU = 2; }
    if (Kb + dK > FL[U + dU]) break;
    if (z >= ZLIM){ OVF = 1; return; }
    if (dK == 1) z >>= 1; else if (dK == 2) z = (3 * z + 1) >> 2; else z = (q == 3) ? (9 * z + 5) >> 3 : (9 * z + 9) >> 3;
    Kb += dK; U += dU; T++; }
  upd(bs, T, r, tape); }
static const int DK[4] = {1, 2, 3, 3}, DU[4] = {0, 1, 2, 2}, RES[4] = {0, 1, 3, 7};
static inline int child(u128 z, int U, int Kb, int c, u128 *z2, int *b){
  int dK = DK[c], dU = DU[c];
  if (Kb + dK > FL[U + dU]) return 0;
  int m1 = (1 << dK) - 1; int p8 = (int)(P3[U] & 7);
  int bb = ((RES[c] - (int)(z & 7)) * p8) & m1;
  if (Kb + dK > B && (bb >> (B - Kb))) return 0;
  if (z >= ZLIM){ OVF = 1; return 0; }
  u128 y = z + P3[U] * (u128)bb;
  if (dK == 1) *z2 = y >> 1; else if (dK == 2) *z2 = (3 * y + 1) >> 2; else *z2 = (c == 2) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  *b = bb; return 1; }
static void dfs(u128 z, int U, int Kb, int T, u128 r, best *bs){
  bs->nodes++;
  if (Kb >= B){ ring(z, U, Kb, T, r, T, bs); return; }
  upd(bs, T, r, T);
  for (int c = 0; c < 4; c++){ u128 z2; int b; if (!child(z, U, Kb, c, &z2, &b)) continue;
    dfs(z2, U + DU[c], Kb + DK[c], T + 1, r | ((u128)b << Kb), bs); } }
typedef struct { u128 z, r; int U, Kb, T; } fn;
static fn *FR; static long nF, cF;
static void collect(u128 z, int U, int Kb, int T, u128 r, int D, best *bs){
  if (Kb >= B || T == D){ if (nF == cF){ cF = cF ? 2 * cF : 1024; FR = realloc(FR, cF * sizeof(fn)); } FR[nF].z = z; FR[nF].U = U; FR[nF].Kb = Kb; FR[nF].T = T; FR[nF].r = r; nF++; return; }
  bs->nodes++; upd(bs, T, r, T);
  for (int c = 0; c < 4; c++){ u128 z2; int b; if (!child(z, U, Kb, c, &z2, &b)) continue;
    collect(z2, U + DU[c], Kb + DK[c], T + 1, r | ((u128)b << Kb), D, bs); } }
static void pr128(u128 x){ char s[50]; int i = 49; s[i] = 0; if (!x) s[--i] = '0'; while (x){ s[--i] = '0' + (int)(x % 10); x /= 10; } printf("%s", s + i); }
int main(int argc, char **argv){
  B = atoi(argv[1]); int nth = atoi(argv[2]); int D = atoi(argv[3]); double cap = atof(argv[4]); long first = argc > 5 ? atol(argv[5]) : 0;
  { uint32_t L[60] = {1}; int n = 1;
    for (int u = 0; u < 700; u++){ int top = n - 1; while (top > 0 && !L[top]) top--; FL[u] = 32 * top + 31 - __builtin_clz(L[top]);
      uint64_t c = 0; for (int i = 0; i < n; i++){ c += (uint64_t)L[i] * 3; L[i] = (uint32_t)c; c >>= 32; } if (c) L[n++] = (uint32_t)c; } }
  P3[0] = 1; for (int i = 1; i < 80; i++) P3[i] = P3[i - 1] * 3;   /* 3^79 < 2^126; U stays far below (U <= ~60 at B = 72) */
  double t0 = omp_get_wtime();
  best b0 = {-1, 0, 0, 0}; collect(0, 0, 0, 0, 0, D, &b0);
  best *BS = calloc(nth, sizeof(best)); for (int i = 0; i < nth; i++) BS[i].T = -1;
  long skipped = 0;
  omp_set_num_threads(nth);
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:skipped)
  for (long i = 0; i < nF; i++){
    if (i < first) continue;
    if (cap > 0 && omp_get_wtime() - t0 > cap){ skipped++; continue; }
    best *bs = &BS[omp_get_thread_num()]; dfs(FR[i].z, FR[i].U, FR[i].Kb, FR[i].T, FR[i].r, bs); }
  best R = b0; unsigned long long nodes = b0.nodes;
  for (int i = 0; i < nth; i++){ nodes += BS[i].nodes; if (BS[i].T > R.T || (BS[i].T == R.T && BS[i].X < R.X)) { R.T = BS[i].T; R.X = BS[i].X; R.tape = BS[i].tape; } }
  printf("B %d Tmax %d champion ", B, R.T); pr128(R.X);
  printf(" tape %d ring %d nodes %llu wall %.1f tasks %ld first %ld skipped %ld status %s\n", R.tape, R.T - R.tape, nodes, omp_get_wtime() - t0, nF, first, skipped,
         OVF ? "OVERFLOW" : (skipped ? "PARTIAL" : "EXACT"));
  return OVF ? 2 : 0; }
