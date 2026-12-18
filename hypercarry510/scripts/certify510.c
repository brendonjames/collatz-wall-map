/* Build 510 E1: the 2^m-candidate all-K certifier.
   Walks every integer r < 8^m whose first m steps are free (exactly 2^m of them), digit by digit in base 8:
   a node at depth k is r < 8^k with its exact k-step iterate y_k; lifting r' = r + a 8^k moves the iterate to y_k + a 9^k,
   and the next step is free iff a = 3 - y_k mod 4 (two choices of a). At depth m every leaf integer is run forward until its
   free run ends. For every leaf we record f = freerun(r) and mb = least m' with r < 8^m'.
   Output: H mb f count  (histogram), MIN f y (least leaf with freerun exactly f), and the max f.
   usage: certify510 RELAY m      RELAY = B32 (+5,+9) or B32P (+5,-7). Exact unsigned 128-bit; guarded against overflow. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int M, E7neg; static u128 P9[64];
#define FMAX 160
#define LIM (((u128)1) << 124)
static inline u128 step(u128 y){ if ((y & 7) == 3) return (9*y + 5) >> 3; return E7neg ? (9*y - 7) >> 3 : (9*y + 9) >> 3; }
typedef struct { u64 h[48][FMAX]; u128 mn[FMAX]; int overflow; } Acc;
static void pr(u128 x, char *b){ char t[64]; int i = 0; if (!x){ strcpy(b, "0"); return; } while (x){ t[i++] = '0' + (int)(x % 10); x /= 10; } for (int j = 0; j < i; j++) b[j] = t[i-1-j]; b[i] = 0; }
static inline int bl(u128 x){ u64 hi = (u64)(x >> 64), lo = (u64)x; return hi ? 128 - __builtin_clzll(hi) : (lo ? 64 - __builtin_clzll(lo) : 0); }
static void leaf(Acc *A, u128 r, u128 y){
  int f = M; while ((y & 3) == 3 && f < FMAX - 1){ if (y >= LIM){ A->overflow = 1; break; } y = step(y); f++; }
  int mb = (bl(r) + 2) / 3; A->h[mb][f]++; if (A->mn[f] == 0 || r < A->mn[f]) A->mn[f] = r; }
static void dfs(Acc *A, int k, u128 r, u128 y){
  if (k == M){ leaf(A, r, y); return; }
  int a0 = (int)((3 - (int)(y & 3)) & 3);
  for (int a = a0; a < 8; a += 4){ u128 yy = y + (u128)a * P9[k]; dfs(A, k + 1, r + ((u128)a << (3*k)), step(yy)); } }
#define FD 14
static u128 FR[1 << FD], FY[1 << FD]; static int nf;
static void gen(int k, u128 r, u128 y){ if (k == FD){ FR[nf] = r; FY[nf] = y; nf++; return; }
  int a0 = (int)((3 - (int)(y & 3)) & 3); for (int a = a0; a < 8; a += 4){ u128 yy = y + (u128)a * P9[k]; gen(k + 1, r + ((u128)a << (3*k)), step(yy)); } }
int main(int argc, char **argv){
  E7neg = !strcmp(argv[1], "B32P"); M = atoi(argv[2]);
  P9[0] = 1; for (int i = 1; i < 64; i++) P9[i] = P9[i-1] * 9;
  double t0 = omp_get_wtime(); int nt = omp_get_max_threads();
  Acc **acc = calloc(nt, sizeof(Acc*)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(Acc));
  if (M <= FD){ dfs(acc[0], 0, 0, 0); }
  else { nf = 0; gen(0, 0, 0);
    #pragma omp parallel for schedule(dynamic,1)
    for (int i = 0; i < nf; i++) dfs(acc[omp_get_thread_num()], FD, FR[i], FY[i]); }
  Acc *T = acc[0]; for (int t = 1; t < nt; t++){ for (int a = 0; a < 48; a++) for (int f = 0; f < FMAX; f++) T->h[a][f] += acc[t]->h[a][f];
    for (int f = 0; f < FMAX; f++) if (acc[t]->mn[f] && (!T->mn[f] || acc[t]->mn[f] < T->mn[f])) T->mn[f] = acc[t]->mn[f]; T->overflow |= acc[t]->overflow; }
  printf("RELAY %s m %d sec %.1f overflow %d\n", argv[1], M, omp_get_wtime() - t0, T->overflow);
  int fmax = 0; char b[64];
  for (int a = 0; a < 48; a++) for (int f = 0; f < FMAX; f++) if (T->h[a][f]){ printf("H %d %d %llu\n", a, f, T->h[a][f]); if (f > fmax) fmax = f; }
  for (int f = 0; f < FMAX; f++) if (T->mn[f]){ pr(T->mn[f], b); printf("MIN %d %s\n", f, b); }
  printf("FMAX %d\n", fmax); return 0; }
