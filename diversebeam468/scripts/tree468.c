/* Build 468 E2: B_{3,2} pure-cone record search over every seed X < 2^B as a tape tree, optionally restricted to wall-hugging
   tapes (headroom h = FL[U] - Kb <= HMAX at every return that starts AND ends while Kb < B).
   Letters on y: H y even -> y/2 (Kb+1); S y = 1 mod 4 -> (3y+1)/4 (Kb+2, U+1); L y = 3 mod 8 -> (9y+5)/8; l y = 7 mod 8 ->
   (9y+9)/8 (Kb+3, U+2).  Alive while Kb <= FL[U] (exact table).  A node is a residue class r mod 2^Kb (bits of X above B are 0)
   with z = image of its least member; a letter reads the next dK bits b: z + 3^U b must have the letter's residue (3^U odd, so b is
   unique mod 2^dK); bits at positions >= B must be 0.  Once Kb >= B the seed is fixed and the walk (ring) is deterministic.
   HMAX < 0 = no restriction (exact census of every X < 2^B).  Exact in unsigned __int128 (B <= 64).
   usage: tree468 B HMAX nthreads   prints: B HMAX Tmax champion tape ring nodes wall */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int FL[600], B, HMAX;
static u128 P3[64];
typedef struct { int T; uint64_t X; int tape; unsigned long long nodes; } best;
static inline void upd(best *bs, int T, uint64_t X, int tape){ if (T > bs->T || (T == bs->T && X < bs->X)){ bs->T = T; bs->X = X; bs->tape = tape; } }
static void ring(u128 z, int U, int Kb, int T, uint64_t r, int tape, best *bs){
  for (;;){
    int q = (int)(z & 7), dK, dU;
    if (!(q & 1)){ dK = 1; dU = 0; } else if ((q & 3) == 1){ dK = 2; dU = 1; } else { dK = 3; dU = 2; }
    if (Kb + dK > FL[U + dU]) break;
    if (dK == 1) z >>= 1; else if (dK == 2) z = (3 * z + 1) >> 2; else z = (q == 3) ? (9 * z + 5) >> 3 : (9 * z + 9) >> 3;
    Kb += dK; U += dU; T++; }
  upd(bs, T, r, tape); }
static void dfs(u128 z, int U, int Kb, int T, uint64_t r, best *bs){
  bs->nodes++;
  if (Kb >= B){ ring(z, U, Kb, T, r, T, bs); return; }
  upd(bs, T, r, T);   /* the seed r itself (higher bits 0) dies here only if no child continues; recorded as a floor */
  static const int DK[4] = {1, 2, 3, 3}, DU[4] = {0, 1, 2, 2}, RES[4] = {0, 1, 3, 7}, MOD[4] = {2, 4, 8, 8};
  for (int c = 0; c < 4; c++){
    int dK = DK[c], dU = DU[c];
    if (Kb + dK > FL[U + dU]) continue;
    u128 P = P3[U]; int m = MOD[c];
    int b; for (b = 0; b < m; b++) if ((int)((z + P * (u128)b) & (m - 1)) == RES[c]) break;
    if (Kb + dK > B && (b >> (B - Kb))) continue;          /* would need a bit of X at position >= B */
    int K2 = Kb + dK, U2 = U + dU;
    if (HMAX >= 0 && K2 < B && FL[U2] - K2 > HMAX) continue;   /* wall-hugging restriction on the tape */
    u128 y = z + P * (u128)b, z2;
    if (dK == 1) z2 = y >> 1; else if (dK == 2) z2 = (3 * y + 1) >> 2; else z2 = (c == 2) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
    dfs(z2, U2, K2, T + 1, r | ((uint64_t)b << Kb), bs);
  }
}
typedef struct { u128 z; int U, Kb, T; uint64_t r; } fn;
static fn *FR; static long nF, cF;
static void collect(u128 z, int U, int Kb, int T, uint64_t r, int D, best *bs){
  if (Kb >= B || T == D){ if (nF == cF){ cF = cF ? 2 * cF : 1024; FR = realloc(FR, cF * sizeof(fn)); } FR[nF].z = z; FR[nF].U = U; FR[nF].Kb = Kb; FR[nF].T = T; FR[nF].r = r; nF++; return; }
  bs->nodes++; upd(bs, T, r, T);
  static const int DK[4] = {1, 2, 3, 3}, DU[4] = {0, 1, 2, 2}, RES[4] = {0, 1, 3, 7}, MOD[4] = {2, 4, 8, 8};
  for (int c = 0; c < 4; c++){
    int dK = DK[c], dU = DU[c]; if (Kb + dK > FL[U + dU]) continue;
    u128 P = P3[U]; int m = MOD[c]; int b; for (b = 0; b < m; b++) if ((int)((z + P * (u128)b) & (m - 1)) == RES[c]) break;
    if (Kb + dK > B && (b >> (B - Kb))) continue;
    int K2 = Kb + dK, U2 = U + dU; if (HMAX >= 0 && K2 < B && FL[U2] - K2 > HMAX) continue;
    u128 y = z + P * (u128)b, z2;
    if (dK == 1) z2 = y >> 1; else if (dK == 2) z2 = (3 * y + 1) >> 2; else z2 = (c == 2) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
    collect(z2, U2, K2, T + 1, r | ((uint64_t)b << Kb), D, bs); } }
int main(int argc, char **argv){
  B = atoi(argv[1]); HMAX = atoi(argv[2]); int nth = atoi(argv[3]);
  { /* exact FL[u] = bitlength(3^u) - 1 with a multi-limb product */
    uint32_t L[40] = {1}; int n = 1;
    for (int u = 0; u < 600; u++){ int top = n - 1; while (top > 0 && !L[top]) top--; FL[u] = 32 * top + 31 - __builtin_clz(L[top]);
      uint64_t c = 0; for (int i = 0; i < n; i++){ c += (uint64_t)L[i] * 3; L[i] = (uint32_t)c; c >>= 32; } if (c) L[n++] = (uint32_t)c; } }
  P3[0] = 1; for (int i = 1; i < 64; i++) P3[i] = P3[i - 1] * 3;
  double t0 = omp_get_wtime();
  best b0 = {-1, 0, 0, 0}; collect(0, 0, 0, 0, 0, 12, &b0);
  best *BS = calloc(nth, sizeof(best)); for (int i = 0; i < nth; i++) BS[i].T = -1;
  omp_set_num_threads(nth);
  #pragma omp parallel for schedule(dynamic, 1)
  for (long i = 0; i < nF; i++){ best *bs = &BS[omp_get_thread_num()]; dfs(FR[i].z, FR[i].U, FR[i].Kb, FR[i].T, FR[i].r, bs); }
  best R = b0; unsigned long long nodes = b0.nodes;
  for (int i = 0; i < nth; i++){ nodes += BS[i].nodes; if (BS[i].T > R.T || (BS[i].T == R.T && BS[i].X < R.X)) { R.T = BS[i].T; R.X = BS[i].X; R.tape = BS[i].tape; } }
  printf("B %d HMAX %d Tmax %d champion %llu tape %d ring %d nodes %llu wall %.1f\n", B, HMAX, R.T, (unsigned long long)R.X, R.tape, R.T - R.tape, nodes, omp_get_wtime() - t0);
  return 0; }
