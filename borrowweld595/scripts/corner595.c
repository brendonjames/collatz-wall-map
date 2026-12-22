/* Build 595: s0-stratified corner engine for the welded borrow-wave law.
   Every switch word e_1..e_(d-1) (mask), carry recursion (bi-base borrow wave, as in borrowwave567/scripts/p567.py):
     B32 : Q = (-B - e) mod 8,  B' = (9B + e + 9^s Q)/8
     B32P: Q = (3e - B) mod 8,  B' = (9B - 3e + 9^s Q)/8
   corner w = sum_s Q_s 8^(s-1); weight exponent S = popcount(w - 2); s0 = first s with e_s = 1 (zero corner w = 0 skipped).
   At every node (word length s = d - 1, d = 2..D) it adds 1 to CNT[d][s0][q][S], q = (-B_d) mod 8 (the top output state).
   Exact u128 throughout: B_d < 9^(d-1) and w < 8^(d-1); D <= 37 keeps 9 * B < 2^128 (checked: abort flag).
   usage: corner595 MACHINE(0|1) D PREFIXBITS OUT   (one OpenMP task per prefix of PREFIXBITS switches; checkpoint line per prefix) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
#define DMAX 38
#define SMAX 116
static int mach, D, PB; static u128 P9[64], P8[64]; static volatile int bad = 0;
typedef u64 Tab[DMAX+1][DMAX][8][SMAX];
static inline int pop128(u128 v){ return __builtin_popcountll((u64)v) + __builtin_popcountll((u64)(v >> 64)); }
static inline void record(u64 *T, int d, int s0, u128 B, u128 w){
  int q = (int)((8 - (int)(B & 7)) & 7); int S = pop128(w - 2);
  if (S >= SMAX) { bad = 1; return; }
  T[(((size_t)d*DMAX + s0)*8 + q)*SMAX + S]++; }
static void walk(u64 *T, int s, u128 B, u128 w, int s0){
  /* node: word of length s-1 done (s-1 switches), carry B = B_s; now choose e_s for s <= D-1 */
  if (s > D - 1) return;
  for (int e = 0; e < 2; e++){
    u128 nB, nw; int Q; int ns0 = s0;
    if (!mach){ Q = (int)((16 - (int)(B & 7) - e) & 7); nB = (9*B + (u128)e + P9[s]*(u128)Q) >> 3; }
    else      { Q = (int)((8 + 3*e - (int)(B & 7)) & 7); nB = (9*B - (u128)(3*e) + P9[s]*(u128)Q) >> 3; }
    if (B >> 123) bad = 1;
    nw = w + (u128)Q * P8[s-1]; if (e && !ns0) ns0 = s;
    if (ns0) record(T, s + 1, ns0, nB, nw);
    walk(T, s + 1, nB, nw, ns0); } }
int main(int argc, char **argv){
  mach = atoi(argv[1]); D = atoi(argv[2]); PB = atoi(argv[3]); if (D > DMAX - 1 || PB >= D - 1){ fprintf(stderr, "bad args\n"); return 1; }
  P9[0] = 1; P8[0] = 1; for (int i = 1; i < 64; i++){ P9[i] = P9[i-1]*9; P8[i] = P8[i-1]*8; }
  size_t TS = sizeof(Tab) / sizeof(u64);
  u64 *G = calloc(TS, sizeof(u64));
  /* prefix nodes of length < PB recorded serially */
  int NP = 1 << PB; double t0 = omp_get_wtime();
  /* serial part: all words of length 1..PB recorded here (walk only to depth PB+1) */
  { int Dsave = D; D = PB + 1; walk(G, 1, 0, 0, 0); D = Dsave; }
  #pragma omp parallel
  { u64 *T = calloc(TS, sizeof(u64));
    #pragma omp for schedule(dynamic, 1)
    for (int p = 0; p < NP; p++){
      u128 B = 0, w = 0; int s0 = 0;
      for (int s = 1; s <= PB; s++){
        int e = (p >> (s - 1)) & 1, Q; u128 nB;
        if (!mach){ Q = (int)((16 - (int)(B & 7) - e) & 7); nB = (9*B + (u128)e + P9[s]*(u128)Q) >> 3; }
        else      { Q = (int)((8 + 3*e - (int)(B & 7)) & 7); nB = (9*B - (u128)(3*e) + P9[s]*(u128)Q) >> 3; }
        w += (u128)Q * P8[s-1]; if (e && !s0) s0 = s; B = nB; }
      walk(T, PB + 1, B, w, s0);
      #pragma omp critical
      { fprintf(stderr, "prefix %d done %.1f s\n", p, omp_get_wtime() - t0); }
    }
    #pragma omp critical
    { for (size_t i = 0; i < TS; i++) G[i] += T[i]; }
    free(T); }
  FILE *o = fopen(argv[4], "w");
  for (int d = 2; d <= D; d++) for (int s0 = 1; s0 < d; s0++) for (int q = 0; q < 8; q++) for (int S = 0; S < SMAX; S++){
    u64 c = G[(((size_t)d*DMAX + s0)*8 + q)*SMAX + S]; if (c) fprintf(o, "C %d %d %d %d %llu\n", d, s0, q, S, c); }
  fprintf(o, "END machine %d D %d prefixbits %d sec %.1f bad %d\n", mach, D, PB, omp_get_wtime() - t0, bad); fclose(o);
  return bad; }
