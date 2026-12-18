/* Build 412 tree engine (E1.2 + E2).  Same machines, coin rule and tilt as walshfive407/tree407.c:
   depth-m node with image z (u128, low 128 - 3m bits exact), phase h = P^m, coin c = least t with z + t h = 3 mod 4,
   children t = c, c + 4 with tilt 2^-popcount(t), next image step(z + t h).
   Per node at depth m (all 2^29 - 1 nodes to depth 28) it records, exactly, as integers bucketed by tilt exponent w:
     RES[m][z mod 2^14]           tilted mass scaled by 2^84                           (operator checks, k <= 4)
     F[m][k][w], FC[m][k][w], G[m][k][w]   node counts: in F_k (k free coins legal from z), in F_k and reached by a t = 0 edge,
                                  in the two ghost cylinders (z = g mod 2^(3k-1)),  k = 1..8
     the node's own k-step landing vector L_k[b] (b = bits 2..4 of the landing point z' + c' P^(m+k-1), summed over the 2^(k-1)
     descendant paths with relative tilt, times 2^-popcount(c'), scaled by 2^(3k-1)), aggregated per (m, k, w):
       AA[b] all nodes, AF[b] nodes in F_k, AG[b] nodes in the ghost cylinders,
       SM = sum L (= M_k), SQ = sum_b |8 L_b - SM| (= 16 g M), SMB = SM over nodes with g >= 1/18 (9 SQ >= 8 SM), SMBF = same and in F_k.
   usage: e2_desertmass412 MACH out.bin   (MACH = B32 | B32P | B52) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64; typedef long long i64;
#define MAXN 28
#define W 90
#define KM 8
#define RB 14
static int mach; static u128 PW[70]; static u64 GH[2][KM + 1];
static u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3; }
static int coin(u128 y, u128 h){ for (int t = 0; t < 8; t++) if (((int)((y + (u128)t * h) & 3)) == 3) return t; return -1; }
typedef struct {
  u128 RES[MAXN + 1][1 << RB];
  u64 F[MAXN + 1][KM + 1][W], FC[MAXN + 1][KM + 1][W], G[MAXN + 1][KM + 1][W];
  u128 AA[MAXN + 1][KM + 1][W][8], AF[MAXN + 1][KM + 1][W][8], AG[MAXN + 1][KM + 1][W][8];
  u128 SM[MAXN + 1][KM + 1][W], SQ[MAXN + 1][KM + 1][W], SMB[MAXN + 1][KM + 1][W], SMBF[MAXN + 1][KM + 1][W];
} Acc;
typedef struct { i64 L[KM + 1][8]; } Lv;   /* L[k][b], k = 1..KM, valid when m + k - 1 <= MAXN */
static int freelen(u128 z){ int k = 0; while (k < KM && (int)(z & 3) == 3){ k++; z = step(z); } return k; }
static void record(Acc *A, int m, int w, u128 z, int tz, const Lv *v){
  A->RES[m][(int)(z & ((1 << RB) - 1))] += ((u128)1) << (84 - w);
  int fl = freelen(z);
  for (int k = 1; k <= KM; k++){
    int inF = fl >= k; u64 msk = (((u64)1) << (3 * k - 1)) - 1;
    int inG = ((u64)z & msk) == GH[0][k] || ((u64)z & msk) == GH[1][k];
    if (inF){ A->F[m][k][w]++; if (tz) A->FC[m][k][w]++; }
    if (inG) A->G[m][k][w]++;
    if (m + k - 1 > MAXN) continue;
    i64 sm = 0, sq = 0; for (int b = 0; b < 8; b++) sm += v->L[k][b];
    for (int b = 0; b < 8; b++){ i64 d = 8 * v->L[k][b] - sm; sq += d < 0 ? -d : d;
      A->AA[m][k][w][b] += v->L[k][b]; if (inF) A->AF[m][k][w][b] += v->L[k][b]; if (inG) A->AG[m][k][w][b] += v->L[k][b]; }
    A->SM[m][k][w] += sm; A->SQ[m][k][w] += sq;
    if (9 * sq >= 8 * sm){ A->SMB[m][k][w] += sm; if (inF) A->SMBF[m][k][w] += sm; }
  }
}
static void dfs(Acc *A, int m, int w, u128 z, int tz, Lv *out){
  memset(out, 0, sizeof(Lv));
  int c = coin(z, PW[m]); u128 y = z + (u128)c * PW[m];
  out->L[1][(int)((y >> 2) & 7)] = ((i64)1) << (2 - __builtin_popcount(c));
  if (m < MAXN){
    for (int q = 0; q < 2; q++){
      int t = c + 4 * q; Lv ch; dfs(A, m + 1, w + __builtin_popcount(t), step(z + (u128)t * PW[m]), t == 0, &ch);
      int s = 3 - __builtin_popcount(t);
      for (int k = 2; k <= KM; k++) for (int b = 0; b < 8; b++) out->L[k][b] += ch.L[k - 1][b] << s;
    }
  }
  record(A, m, w, z, tz, out);
}
/* top levels: serial recursion that hands the depth-D subtrees to the parallel pool */
#define D 9
typedef struct { int m, w, tz; u128 z; } Node; static Node fr[1 << D]; static int nfr; static Lv frL[1 << D];
static void collect(int m, int w, u128 z, int tz){
  if (m == D){ fr[nfr].m = m; fr[nfr].w = w; fr[nfr].z = z; fr[nfr].tz = tz; nfr++; return; }
  int c = coin(z, PW[m]); for (int q = 0; q < 2; q++){ int t = c + 4 * q; collect(m + 1, w + __builtin_popcount(t), step(z + (u128)t * PW[m]), t == 0); } }
static int idx;
static void top(Acc *A, int m, int w, u128 z, int tz, Lv *out){
  if (m == D){ *out = frL[idx++]; return; }
  memset(out, 0, sizeof(Lv));
  int c = coin(z, PW[m]); u128 y = z + (u128)c * PW[m];
  out->L[1][(int)((y >> 2) & 7)] = ((i64)1) << (2 - __builtin_popcount(c));
  for (int q = 0; q < 2; q++){
    int t = c + 4 * q; Lv ch; top(A, m + 1, w + __builtin_popcount(t), step(z + (u128)t * PW[m]), t == 0, &ch);
    int s = 3 - __builtin_popcount(t);
    for (int k = 2; k <= KM; k++) for (int b = 0; b < 8; b++) out->L[k][b] += ch.L[k - 1][b] << s;
  }
  record(A, m, w, z, tz, out);
}
static u64 inv_mod(u64 a, int bits){ u64 x = 1; for (int i = 0; i < 7; i++) x = x * (2 - a * x); return bits >= 64 ? x : x & ((((u64)1) << bits) - 1); }
int main(int argc, char **argv){
  u64 P;
  if (!strcmp(argv[1], "B32")) { mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")) { mach = 1; P = 9; } else { mach = 2; P = 25; }
  PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i - 1] * (u128)P;
  /* ghosts as 2-adic integers: B32: -5, -9; B32P: 7, -5; B52: -5/17, -1/17 */
  for (int k = 1; k <= KM; k++){ u64 msk = (((u64)1) << (3 * k - 1)) - 1; u64 a, b;
    if (mach == 0){ a = (u64)-5; b = (u64)-9; } else if (mach == 1){ a = 7; b = (u64)-5; }
    else { u64 i17 = inv_mod(17, 64); a = (u64)-5 * i17; b = (u64)-1 * i17; }
    GH[0][k] = a & msk; GH[1][k] = b & msk; }
  nfr = 0; collect(0, 0, 0, 0);
  int nt = omp_get_max_threads(); Acc **acc = calloc(nt, sizeof(Acc *)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(Acc));
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nfr; i++) dfs(acc[omp_get_thread_num()], fr[i].m, fr[i].w, fr[i].z, fr[i].tz, &frL[i]);
  Acc *A = acc[0]; for (int i = 1; i < nt; i++){ u128 *a = (u128 *)A, *b = (u128 *)acc[i];
    /* Acc is a mix of u128 and u64 blocks: add field by field */
    for (size_t j = 0; j < sizeof(A->RES) / 16; j++) ((u128 *)A->RES)[j] += ((u128 *)acc[i]->RES)[j];
    for (size_t j = 0; j < sizeof(A->F) / 8; j++){ ((u64 *)A->F)[j] += ((u64 *)acc[i]->F)[j]; ((u64 *)A->FC)[j] += ((u64 *)acc[i]->FC)[j]; ((u64 *)A->G)[j] += ((u64 *)acc[i]->G)[j]; }
    for (size_t j = 0; j < sizeof(A->AA) / 16; j++){ ((u128 *)A->AA)[j] += ((u128 *)acc[i]->AA)[j]; ((u128 *)A->AF)[j] += ((u128 *)acc[i]->AF)[j]; ((u128 *)A->AG)[j] += ((u128 *)acc[i]->AG)[j]; }
    for (size_t j = 0; j < sizeof(A->SM) / 16; j++){ ((u128 *)A->SM)[j] += ((u128 *)acc[i]->SM)[j]; ((u128 *)A->SQ)[j] += ((u128 *)acc[i]->SQ)[j];
      ((u128 *)A->SMB)[j] += ((u128 *)acc[i]->SMB)[j]; ((u128 *)A->SMBF)[j] += ((u128 *)acc[i]->SMBF)[j]; }
    (void)a; (void)b; }
  idx = 0; Lv root; top(A, 0, 0, 0, 0, &root);
  FILE *f = fopen(argv[2], "wb"); fwrite(A, sizeof(Acc), 1, f); fclose(f);
  fprintf(stderr, "%s: %d frontier nodes, Acc %zu bytes\n", argv[1], nfr, sizeof(Acc)); return 0; }
