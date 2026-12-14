/* Build 343: Gibbs coin-to-coin transition scanner (extends Build 327's gibbs327.c).
   Images are tracked as unsigned 128-bit residues mod 2^128 (exact low bits; each step divides by 2^3 (B53: 2^4), so at depth m
   the low 128 - 3m (B53: 128 - 4m) bits are exact: >= 44 bits at m = 28, we use <= 11).  Cross-checked against Build 327's int128 histograms.
   Machines: B32 (9y+5)/8,(9y+9)/8 | B32P (9y+5)/8,(9y-7)/8 | B52 (25y+5)/8,(25y+1)/8 | B53 long relay (b=4) | B5 (5y+1)/4,(5y+3)/4 (b=2).
   For every node at depth m >= 1 (weight w = S2(r), coin c = smallest admissible t, image z):
     C [m][w][c]                         coin histogram (327 sync)
     T [m][w][cp][s][c]                  cp = parent coin, s = 0 if the node took t = cp, 1 if t = cp + 2^(b-1); c = own coin
     Z5[m][w][zp mod 32][s][c]           zp = parent image (determinism test of c_m given z_(m-1) mod 32 and s)
     Z8[m][w][z mod 256]                 own image mod 256
   mode HIST <mach> <MMAX> <outfile>  (OpenMP over the depth-6 subtrees)
   mode WORDS <mach> <m> <outfile>    binary: for every word sigma (bit j = letter at step j: 0 = first branch (y=3 mod 8), 1 = second), int8 w, int8 c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int B, mach; static u128 PW[64];
static int ok(u128 y){ if (mach == 3) return (int)(y & 1) == 1;
  if (mach == 4){ if (!(y & 1)) return 0; u128 z = (5 * y + 1) >> 1; if (!(z & 1)) return 0; z = (5 * z + 1) >> 1; return (int)(z & 1); }
  return (int)(y & 3) == 3; }
static u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  if (mach == 2) return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3;
  if (mach == 4){ u128 z = (125 * y + 39) >> 3; return (z & 1) ? (z + 1) >> 1 : z >> 1; }
  return ((y & 3) == 3) ? (5 * y + 1) >> 2 : (5 * y + 3) >> 2; }
#define MAXM 34
#define MAXW 128
typedef struct { unsigned long long C[MAXM+1][MAXW][8], T[MAXM+1][MAXW][8][2][8], Z5[MAXM+1][MAXW][32][2][8], Z8[MAXM+1][MAXW][256]; } Hist;
static int MMAX;
static int coin(u128 y, int m){ for (int t = 0; t < (1 << B); t++) if (ok(y + (u128)t * PW[m])) return t; return -1; }
static void dfs(Hist *h, int m, int w, u128 y, int cp, int s, int zp){
  int c = coin(y, m), ci = c < 0 ? 7 : c;
  if (m >= 1){ h->C[m][w][ci]++; h->T[m][w][cp][s][ci]++; h->Z5[m][w][zp][s][ci]++; h->Z8[m][w][(int)(y & 255)]++; }
  if (m == MMAX || c < 0) return;
  int half = 1 << (B - 1);
  for (int k = 0; k < 2; k++){ int t = c + k * half; u128 yy = y + (u128)t * PW[m]; if (ok(yy)) dfs(h, m + 1, w + __builtin_popcount(t), step(yy), c, k, (int)(y & 31)); }
}
/* collect the depth-6 frontier */
typedef struct { int m, w, cp, s, zp; u128 y; } Node;
static Node fr[1 << 12]; static int nfr;
static void front(Hist *h, int m, int w, u128 y, int cp, int s, int zp, int D){
  if (m == D){ fr[nfr++] = (Node){m, w, cp, s, zp, y}; return; }
  int c = coin(y, m), ci = c < 0 ? 7 : c;
  if (m >= 1){ h->C[m][w][ci]++; h->T[m][w][cp][s][ci]++; h->Z5[m][w][zp][s][ci]++; h->Z8[m][w][(int)(y & 255)]++; }
  if (c < 0) return;
  int half = 1 << (B - 1);
  for (int k = 0; k < 2; k++){ int t = c + k * half; u128 yy = y + (u128)t * PW[m]; if (ok(yy)) front(h, m + 1, w + __builtin_popcount(t), step(yy), c, k, (int)(y & 31), D); }
}
static int setm(const char *n){ int P;
  if (!strcmp(n, "B32")) { mach = 0; B = 3; P = 9; } else if (!strcmp(n, "B32P")) { mach = 1; B = 3; P = 9; }
  else if (!strcmp(n, "B52")) { mach = 2; B = 3; P = 25; } else if (!strcmp(n, "B53")) { mach = 4; B = 4; P = 125; }
  else { mach = 3; B = 2; P = 5; }
  PW[0] = 1; for (int i = 1; i < 64; i++) PW[i] = PW[i - 1] * (u128)P; return P; }
static void words(int m, int M, int w, u128 y, unsigned idx, signed char *out){
  if (m == M){ int c = coin(y, m); out[2 * idx] = w; out[2 * idx + 1] = c < 0 ? 7 : c; return; }
  int c = coin(y, m); int half = 1 << (B - 1);
  for (int k = 0; k < 2; k++){ int t = c + k * half; u128 yy = y + (u128)t * PW[m];
    /* letter = which branch the image takes: first (y = 3 mod 8 class / lower class) = 0 */
    int letter = (B == 3) ? ((int)(yy & 7) == 7) : k;
    if (ok(yy)) words(m + 1, M, w + __builtin_popcount(t), step(yy), idx | ((unsigned)letter << m), out); }
}
int main(int argc, char **argv){
  setm(argv[2]);
  if (!strcmp(argv[1], "WORDS")){
    int M = atoi(argv[3]); signed char *o = calloc(2u << M, 1); for (unsigned i = 0; i < (2u << M); i++) o[i] = -1;
    words(0, M, 0, 0, 0, o); FILE *f = fopen(argv[4], "wb"); fwrite(o, 1, 2u << M, f); fclose(f); return 0; }
  MMAX = atoi(argv[3]); int D = MMAX < 8 ? 1 : 6;
  Hist *g = calloc(1, sizeof(Hist)); nfr = 0; front(g, 0, 0, 0, 0, 0, 0, D);
  int nt = omp_get_max_threads(); Hist **hs = calloc(nt, sizeof(Hist*)); for (int i = 0; i < nt; i++) hs[i] = calloc(1, sizeof(Hist));
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nfr; i++){ Hist *h = hs[omp_get_thread_num()]; dfs(h, fr[i].m, fr[i].w, fr[i].y, fr[i].cp, fr[i].s, fr[i].zp); }
  for (int i = 0; i < nt; i++){ unsigned long long *a = (unsigned long long*)g, *b = (unsigned long long*)hs[i]; size_t n = sizeof(Hist) / 8; for (size_t j = 0; j < n; j++) a[j] += b[j]; }
  FILE *f = fopen(argv[4], "w");
  for (int m = 1; m <= MMAX; m++) for (int w = 0; w < MAXW; w++){
    for (int c = 0; c < 8; c++) if (g->C[m][w][c]) fprintf(f, "C %d %d %d %llu\n", m, w, c, g->C[m][w][c]);
    for (int a = 0; a < 8; a++) for (int s = 0; s < 2; s++) for (int c = 0; c < 8; c++) if (g->T[m][w][a][s][c]) fprintf(f, "T %d %d %d %d %d %llu\n", m, w, a, s, c, g->T[m][w][a][s][c]);
    for (int a = 0; a < 32; a++) for (int s = 0; s < 2; s++) for (int c = 0; c < 8; c++) if (g->Z5[m][w][a][s][c]) fprintf(f, "Z5 %d %d %d %d %d %llu\n", m, w, a, s, c, g->Z5[m][w][a][s][c]);
    for (int a = 0; a < 256; a++) if (g->Z8[m][w][a]) fprintf(f, "Z8 %d %d %d %llu\n", m, w, a, g->Z8[m][w][a]); }
  fclose(f); return 0; }
