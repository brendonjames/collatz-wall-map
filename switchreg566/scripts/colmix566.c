/* Build 566: colmix563.c with DM raised from 29 to 34 (u128 holds 9 B_d up to d = 34: 9^35 < 2^111) and the output tag renamed; nothing else changed.
   Original header follows. Build 563 Stage B1b: spatial base-9 column-mixing audit of the B32 carry transducer, every corner to depth D (default 28).
   For every corner (switch word eps_0..eps_(d-2)) the carry B_d is built by the bi-base right-to-left automaton itself:
     digits (d_(s-1), ..., d_0) = (b_(s-2), ..., b_0, eps_(s-1)) of 9 B_s + eps, r_0 = 0, r_(j+1) = (r_j - d_j) mod 8, c_j = r_(j+1) + floor((r_(j+1) + d_j)/8),
     B_(s+1) = sum c_j 9^j, Q_s = r_s  (cross-checked against the u128 recursion B_(s+1) = (9 B_s + eps + 9^s Q_s)/8 at every node; any mismatch aborts).
   Weight of a nonzero corner: x^(S_2(w - 2)) = x^(c(s0) + sum_(s > s0) pop(Q_s)), c(1) = 2, c(s0) = 3 s0 - 2; the zero corner has x^(3d - 4). x = 16/49 (rho^2).
   Accumulated per depth d (double precision, MEASURED):
     H[d][j][r]   weighted mass of the borrow wave value r_j = r at column j = 1..d-1 of the LAST step (the one that writes B_d), nonzero corners only
     HQ[d][q]     weighted mass of the top digit q = (-B_d) mod 8
     PS[d][r]     sum of psi_r(B_d, 9^d; x) x^S over nonzero corners, r = 1..8 (psi_r = (n0 + x n1)/(1 + x), n0/n1 = the Q_d = 0/1 child passes r - 1 W-tests)
     ZC[d]        x^(3d - 4) + sum over nonzero corners of x^S
   usage: colmix563 D out.txt     (compile: gcc -O2 -fopenmp; run in /tmp only) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define DM 34
static int D; static double XP[200]; static u128 P9[64];
typedef struct { double H[DM+1][DM+1][8]; double HQ[DM+1][8]; double PS[DM+1][9]; double ZC[DM+1]; long long nodes; } Acc;
static volatile int bad = 0;
static int wtests(u128 W, int cap){ int k = 0; while (k < cap){ int m = (int)(W & 7); if (m == 0) W = 9*W/8; else if (m == 7) W = (9*W + 1)/8; else break; k++; } return k; }
static void leaf(Acc *A, int d, u128 B, int S){
  /* d = depth of the corner, B = B_d, S = weight exponent (nonzero corner) */
  double wt = XP[S]; A->ZC[d] += wt; A->HQ[d][(int)((8 - (int)(B & 7)) & 7)] += wt;
  for (int r = 1; r <= 8; r++){
    double n0 = 0, n1 = 0;
    for (int e = 0; e < 2; e++){
      int Q = (int)((16 - (int)(B & 7) - e) & 7); if (Q > 1) continue;
      u128 B1 = (9*B + (u128)e + P9[d]*(u128)Q)/8;
      if (wtests(B1, r - 1) >= r - 1){ if (Q == 0) n0 += 1; else n1 += 1; }
    }
    A->PS[d][r] += wt * (n0 + XP[1]*n1)/(1 + XP[1]);
  }
}
/* node at depth s: carry B_s (s-1 base-9 digits in dg[0..s-2]), had = a 1 has occurred, S = weight exponent if had */
static void dfs(Acc *A, int s, u128 B, const unsigned char *dg, int had, int S){
  A->nodes++;
  if (s == D) return;
  for (int e = 0; e < 2; e++){
    unsigned char dd[DM+2], c[DM+2], rr[DM+2]; dd[0] = (unsigned char)e; for (int i = 0; i < s - 1; i++) dd[i+1] = dg[i];
    int r = 0;
    for (int j = 0; j < s; j++){ int rn = (r - dd[j]) & 7; c[j] = (unsigned char)(rn + (rn + dd[j])/8); r = rn; rr[j+1] = (unsigned char)rn; }
    int Q = r;
    u128 Bn = (9*B + (u128)e + P9[s]*(u128)Q); if (Bn % 8) bad = 1; Bn /= 8;
    { u128 t = 0; for (int j = s - 1; j >= 0; j--) t = 9*t + c[j]; if (t != Bn) bad = 1; }
    int nh = had || e, nS;
    if (had) nS = S + __builtin_popcount(Q); else if (e) nS = (s == 1) ? 2 : 3*s - 2; else nS = 0;
    int d = s + 1;
    if (nh){ leaf(A, d, Bn, nS); double wt = XP[nS]; for (int j = 1; j <= s; j++) A->H[d][j][rr[j]] += wt; }
    else A->ZC[d] += XP[3*d - 4];
    dfs(A, d, Bn, c, nh, nS);
  }
}
#define FR 12
typedef struct { int s; u128 B; unsigned char dg[DM+2]; int had, S; } Fr;
static Fr fr[1 << (FR + 1)]; static int nf = 0;
static void gen(Acc *A, int s, u128 B, const unsigned char *dg, int had, int S){
  if (s == FR){ Fr *f = &fr[nf++]; f->s = s; f->B = B; memcpy(f->dg, dg, DM + 2); f->had = had; f->S = S; return; }
  A->nodes++;
  for (int e = 0; e < 2; e++){
    unsigned char dd[DM+2], c[DM+2], rr[DM+2]; memset(c, 0, sizeof c); dd[0] = (unsigned char)e; for (int i = 0; i < s - 1; i++) dd[i+1] = dg[i];
    int r = 0;
    for (int j = 0; j < s; j++){ int rn = (r - dd[j]) & 7; c[j] = (unsigned char)(rn + (rn + dd[j])/8); r = rn; rr[j+1] = (unsigned char)rn; }
    int Q = r; u128 Bn = (9*B + (u128)e + P9[s]*(u128)Q); if (Bn % 8) bad = 1; Bn /= 8;
    int nh = had || e, nS;
    if (had) nS = S + __builtin_popcount(Q); else if (e) nS = (s == 1) ? 2 : 3*s - 2; else nS = 0;
    int d = s + 1;
    if (nh){ leaf(A, d, Bn, nS); double wt = XP[nS]; for (int j = 1; j <= s; j++) A->H[d][j][rr[j]] += wt; }
    else A->ZC[d] += XP[3*d - 4];
    gen(A, d, Bn, c, nh, nS);
  }
}
int main(int argc, char **argv){
  D = atoi(argv[1]); if (D > DM || D <= FR) { fprintf(stderr, "bad D\n"); return 1; }
  XP[0] = 1; for (int i = 1; i < 200; i++) XP[i] = XP[i-1]*16.0/49.0;
  P9[0] = 1; for (int i = 1; i < 60; i++) P9[i] = P9[i-1]*9;
  int nt = omp_get_max_threads(); Acc **acc = calloc(nt, sizeof(Acc*)); for (int i = 0; i < nt; i++) acc[i] = calloc(1, sizeof(Acc));
  unsigned char z[DM+2]; memset(z, 0, sizeof z);
  acc[0]->ZC[1] += 1;   /* depth 1: the single (zero) corner, weight x^(3*1-4) is not used */
  gen(acc[0], 1, 0, z, 0, 0);
  double t0 = omp_get_wtime();
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nf; i++) dfs(acc[omp_get_thread_num()], fr[i].s, fr[i].B, fr[i].dg, fr[i].had, fr[i].S);
  Acc *T = acc[0];
  for (int t = 1; t < nt; t++){ double *a = (double*)T, *b = (double*)acc[t]; size_t n = (sizeof(Acc) - sizeof(long long))/sizeof(double); for (size_t i = 0; i < n; i++) a[i] += b[i]; T->nodes += acc[t]->nodes; }
  FILE *o = fopen(argv[2], "w");
  fprintf(o, "colmix566 D %d threads %d nodes %lld seconds %.1f automaton_mismatch %d\n", D, nt, T->nodes, omp_get_wtime() - t0, bad);
  for (int d = 2; d <= D; d++){
    fprintf(o, "ZC %d %.17g\n", d, T->ZC[d]);
    fprintf(o, "HQ %d", d); for (int q = 0; q < 8; q++) fprintf(o, " %.17g", T->HQ[d][q]); fprintf(o, "\n");
    fprintf(o, "PS %d", d); for (int r = 1; r <= 8; r++) fprintf(o, " %.17g", T->PS[d][r]); fprintf(o, "\n");
    for (int j = 1; j < d; j++){ fprintf(o, "H %d %d", d, j); for (int r = 0; r < 8; r++) fprintf(o, " %.17g", T->H[d][j][r]); fprintf(o, "\n"); }
  }
  fclose(o); return bad;
}
