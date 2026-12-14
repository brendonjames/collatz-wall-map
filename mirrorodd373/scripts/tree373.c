/* Build 373 tree scanner (B32 / B32P / B52, the b = 3 relay family), extends coinmix343.c.
   Records per depth n <= MMAX:  Hp[n][z mod 2^17] = sum of 2^-w (long double, the tilted mass at rho = 1/2 before normalising)
                                 Hc[n][z mod 2^17] = node count (rho = 1)
                                 C[n][w][z mod 2^11] exact counts for n <= NEX
   and checks the k-step determinism law for k = 1..4: the coin at depth m recomputed from (z_(m-k) mod 2^(2+3k), the k child choices,
   P^(m-k)) by the local table must equal the true coin.  Images are u128 (low 128 - 3n bits exact). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int mach; static u128 PW[70]; static u64 P;
static int ok(u128 y){ return (int)(y & 3) == 3; }
static u128 step(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3; }
static int coin(u128 y, u128 h){ for (int t = 0; t < 8; t++) if (ok(y + (u128)t * h)) return t; return -1; }
#define MAXM 34
#define B17 (1 << 17)
#define NEX 22
#define B11 2048
typedef struct { long double Hp[MAXM + 1][B17]; u64 Hc[MAXM + 1][B17]; u64 C[NEX + 1][72][B11]; u64 chk[5], bad[5]; } Hist;
static int MMAX;
/* local recomputation: u = z_(m-k) mod 2^K, choices s_j, h = P^(m-k) */
static int local_coin(u64 u, int K, int k, const int *s, u128 h){
  u128 mask = (((u128)1) << K) - 1; u128 y = u & mask;
  for (int j = 0; j < k; j++){ int c = coin(y, h); int t = c + 4 * s[j]; y = step(y + (u128)t * h); h *= P; }
  return coin(y, h); }
static void dfs(Hist *H, int m, int w, u128 y, u128 *anc, int *sp){
  int c = coin(y, PW[m]);
  long double wt = 1.0L; for (int i = 0; i < w; i++) wt *= 0.5L;
  int u17 = (int)(y & (B17 - 1));
  H->Hp[m][u17] += wt; H->Hc[m][u17]++;
  if (m <= NEX) H->C[m][w][(int)(y & (B11 - 1))]++;
  anc[m] = y;
  for (int k = 1; k <= 4; k++) if (m >= k && m <= 28){
    int K = 2 + 3 * k; int lc = local_coin((u64)(anc[m - k] & ((((u128)1) << K) - 1)), K, k, sp + (m - k), PW[m - k]);
    H->chk[k]++; if (lc != c) H->bad[k]++; }
  if (m == MMAX) return;
  for (int q = 0; q < 2; q++){ int t = c + 4 * q; sp[m] = q; dfs(H, m + 1, w + __builtin_popcount(t), step(y + (u128)t * PW[m]), anc, sp); }
}
typedef struct { int m, w; u128 y; u128 anc[8]; int sp[8]; } Node;
static Node fr[1 << 10]; static int nfr;
static void front(Hist *H, int m, int w, u128 y, u128 *anc, int *sp, int D){
  if (m == D){ Node *n = &fr[nfr++]; n->m = m; n->w = w; n->y = y; memcpy(n->anc, anc, sizeof(u128) * 8); memcpy(n->sp, sp, sizeof(int) * 8); return; }
  int c = coin(y, PW[m]); long double wt = 1.0L; for (int i = 0; i < w; i++) wt *= 0.5L;
  int u17 = (int)(y & (B17 - 1)); H->Hp[m][u17] += wt; H->Hc[m][u17]++; H->C[m][w][(int)(y & (B11 - 1))]++; anc[m] = y;
  for (int k = 1; k <= 4; k++) if (m >= k){ int K = 2 + 3 * k; int lc = local_coin((u64)(anc[m - k] & ((((u128)1) << K) - 1)), K, k, sp + (m - k), PW[m - k]); H->chk[k]++; if (lc != c) H->bad[k]++; }
  for (int q = 0; q < 2; q++){ int t = c + 4 * q; sp[m] = q; front(H, m + 1, w + __builtin_popcount(t), step(y + (u128)t * PW[m]), anc, sp, D); }
}
int main(int argc, char **argv){
  if (!strcmp(argv[1], "B32")) { mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")) { mach = 1; P = 9; } else { mach = 2; P = 25; }
  MMAX = atoi(argv[2]); PW[0] = 1; for (int i = 1; i < 70; i++) PW[i] = PW[i - 1] * (u128)P;
  int D = 6; Hist *g = calloc(1, sizeof(Hist)); u128 anc[MAXM + 2]; int sp[MAXM + 2]; nfr = 0; front(g, 0, 0, 0, anc, sp, D);
  int nt = omp_get_max_threads(); Hist **hs = calloc(nt, sizeof(Hist*)); for (int i = 0; i < nt; i++) hs[i] = calloc(1, sizeof(Hist));
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nfr; i++){ Hist *h = hs[omp_get_thread_num()]; u128 a[MAXM + 2]; int s[MAXM + 2]; memcpy(a, fr[i].anc, sizeof(u128) * 8); memcpy(s, fr[i].sp, sizeof(int) * 8); dfs(h, fr[i].m, fr[i].w, fr[i].y, a, s); }
  for (int i = 0; i < nt; i++){ for (int m = 0; m <= MAXM; m++) for (int u = 0; u < B17; u++){ g->Hp[m][u] += hs[i]->Hp[m][u]; g->Hc[m][u] += hs[i]->Hc[m][u]; }
    for (int m = 0; m <= NEX; m++) for (int w = 0; w < 72; w++) for (int u = 0; u < B11; u++) g->C[m][w][u] += hs[i]->C[m][w][u];
    for (int k = 0; k < 5; k++){ g->chk[k] += hs[i]->chk[k]; g->bad[k] += hs[i]->bad[k]; } }
  char fn[256]; sprintf(fn, "%s_Hp.bin", argv[3]); FILE *f = fopen(fn, "wb");
  for (int m = 0; m <= MMAX; m++){ static double tmp[B17]; for (int u = 0; u < B17; u++) tmp[u] = (double)g->Hp[m][u]; fwrite(tmp, 8, B17, f); } fclose(f);
  sprintf(fn, "%s_Hc.bin", argv[3]); f = fopen(fn, "wb"); for (int m = 0; m <= MMAX; m++) fwrite(g->Hc[m], 8, B17, f); fclose(f);
  sprintf(fn, "%s_C.bin", argv[3]); f = fopen(fn, "wb"); for (int m = 0; m <= NEX && m <= MMAX; m++) fwrite(g->C[m], 8, 72 * B11, f); fclose(f);
  sprintf(fn, "%s_det.txt", argv[3]); f = fopen(fn, "w");
  for (int k = 1; k <= 4; k++) fprintf(f, "k=%d K=%d nodes_checked=%llu mismatches=%llu (depths k..min(MMAX,28))\n", k, 2 + 3 * k, g->chk[k], g->bad[k]);
  fclose(f); return 0; }
