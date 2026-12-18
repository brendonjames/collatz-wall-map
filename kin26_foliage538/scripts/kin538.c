/* Build 538 P0/E1: kin-wall word-pair histogram and exact slot loads in C (498's e1_498.py, same definitions).
   Slot dynamics: slot k holds residues mod p^k; E: c -> c/2 mod p^k (slot k); O: c' -> (p c' + 1)/2 mod p^k (slot k-1 -> k).
   m_k(t) = distinct residues in slot k at depth t;  M_t(k) = |E(slot k) cap O(slot k-1)| at the step t -> t+1.
   Words: a j-letter word s (bit pos = letter pos) has I_s = sum over odd positions q_1<..<q_a of p^(a-i) 2^(q_i), built by
   I -> p I + 2^pos.  W_{j,a}(p^k) = #{(s, s') : a(s) = a, a(s') = a-1, I_s = p I_s' + 2^j mod p^k};  W* = same with first
   letters (bit 0) different.  Cells with p^k > 2 p^(a-1) 2^j are 0 (the kin wall, PROVED in 498) and are not computed.
   Bound (498, PROVED): M_t(k) <= sum_{j<=t} sum_a m_{k-a}(t-j) W*_{j,a}(p^k); reported as sum_k min(that, min(m_k, m_{k-1})).
   B469(t) = sum_k min(mk, mk1, mk mk1 / N_k), mk = min(C(t,k), N_k), N_k = ord_2(p) p^(k-1).
   All arithmetic exact (unsigned 128-bit values; residues of I mod p^(T+1)).
   usage: kin538 p T J OUT    (slot simulation to depth T+1, words to length J; bound rows for t <= min(T, J)) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static int p, T, J, KMAX; static u128 PK[64];
static int cmp128(const void *a, const void *b){ u128 x = *(const u128 *)a, y = *(const u128 *)b; return x < y ? -1 : x > y; }
static long uniq(u128 *a, long n){ if (!n) return 0; qsort(a, n, sizeof(u128), cmp128); long m = 1; for (long i = 1; i < n; i++) if (a[i] != a[m - 1]) a[m++] = a[i]; return m; }
typedef struct { u128 r; unsigned char f; } kf;
static int cmpkf(const void *a, const void *b){ u128 x = ((const kf *)a)->r, y = ((const kf *)b)->r; return x < y ? -1 : x > y; }
static double lchoose(int n, int k){ return lgamma(n + 1.0) - lgamma(k + 1.0) - lgamma(n - k + 1.0); }
int main(int argc, char **argv){
  p = atoi(argv[1]); T = atoi(argv[2]); J = atoi(argv[3]); FILE *out = fopen(argv[4], "w"); KMAX = T + 2;
  PK[0] = 1; for (int k = 1; k < 64; k++) PK[k] = PK[k - 1] * (u128)p;
  int ordp = 1; { int x = 2 % p; while (x != 1){ x = x * 2 % p; ordp++; } }
  double t0 = omp_get_wtime();
  /* ---------- slot simulation ---------- */
  static long m[64][64]; static long M[64][64]; memset(m, 0, sizeof m); memset(M, 0, sizeof M);
  u128 **S = calloc(64, sizeof(u128 *)); long *sn = calloc(64, sizeof(long));
  S[0] = malloc(sizeof(u128)); S[0][0] = 0; sn[0] = 1; m[0][0] = 1;
  for (int t = 0; t <= T; t++){
    u128 **NS = calloc(64, sizeof(u128 *)); long *nn = calloc(64, sizeof(long));
    for (int k = t + 1; k >= 0; k--){
      u128 pk = PK[k]; long ne = k < 64 ? sn[k] : 0, no = k >= 1 ? sn[k - 1] : 0;
      u128 *E = ne ? malloc(ne * sizeof(u128)) : NULL, *O = no ? malloc(no * sizeof(u128)) : NULL;
      #pragma omp parallel for schedule(static)
      for (long i = 0; i < ne; i++){ u128 c = S[k][i]; E[i] = (c & 1) ? (c + pk) >> 1 : c >> 1; }
      if (no){ u128 pk1 = PK[k - 1];
        #pragma omp parallel for schedule(static)
        for (long i = 0; i < no; i++){ u128 c = S[k - 1][i]; O[i] = (c & 1) ? ((u128)p * c + 1) >> 1 : ((u128)p * (c + pk1) + 1) >> 1; } }
      ne = uniq(E, ne); no = uniq(O, no);
      long inter = 0, i = 0, j = 0; while (i < ne && j < no){ if (E[i] < O[j]) i++; else if (E[i] > O[j]) j++; else { inter++; i++; j++; } }
      if (ne && no) M[t][k] = inter;
      long n = ne + no; u128 *U = n ? malloc(n * sizeof(u128)) : NULL; long q = 0; i = 0; j = 0;
      while (i < ne || j < no){ u128 v; if (j >= no || (i < ne && E[i] < O[j])) v = E[i++]; else if (i >= ne || O[j] < E[i]) v = O[j++]; else { v = E[i++]; j++; } U[q++] = v; }
      free(E); free(O);
      if (k < 64 && S[k]){ free(S[k]); S[k] = NULL; }
      NS[k] = U; nn[k] = q; m[t + 1][k] = q;
    }
    for (int k = 0; k < 64; k++) if (S[k]) free(S[k]);
    free(S); free(sn); S = NS; sn = nn;
    long U = 0; for (int k = 0; k <= t + 2; k++) U += m[t + 1][k];
    fprintf(out, "SLOT p %d t %d U %ld\n", p, t + 1, U); fflush(out);
  }
  for (int k = 0; k < 64; k++) if (S[k]) free(S[k]);
  for (int t = 0; t <= T; t++){ fprintf(out, "M p %d t %d", p, t); for (int k = 0; k <= t + 1; k++) fprintf(out, " %ld", M[t][k]); fprintf(out, "\n"); }
  for (int t = 0; t <= T; t++){ fprintf(out, "m p %d t %d", p, t); for (int k = 0; k <= t + 1; k++) fprintf(out, " %ld", m[t][k]); fprintf(out, "\n"); }
  fprintf(out, "# slot simulation %.1f s\n", omp_get_wtime() - t0); fflush(out);
  /* ---------- words ---------- */
  u128 PB = PK[KMAX];
  long cap = 1L << J; u128 *R = malloc(cap * sizeof(u128)); unsigned char *A = malloc(cap), *F = malloc(cap);
  long nw = 1; R[0] = 0; A[0] = 0; F[0] = 0;     /* the empty word */
  static double Ws[40][40][64]; static double Wt[40][40][64]; memset(Ws, 0, sizeof Ws); memset(Wt, 0, sizeof Wt);
  for (int j = 1; j <= J; j++){
    int pos = j - 1; u128 two = ((u128)1 << pos) % PB;
    for (long i = 0; i < nw; i++){ R[nw + i] = ((u128)p * R[i] + two) % PB; A[nw + i] = A[i] + 1; F[nw + i] = pos == 0 ? 1 : F[i]; }
    nw *= 2;
    /* bucket by a */
    long cnt[40] = {0}; for (long i = 0; i < nw; i++) cnt[A[i]]++;
    long st[41]; st[0] = 0; for (int a = 0; a <= j; a++) st[a + 1] = st[a] + cnt[a];
    long *idx = malloc(nw * sizeof(long)); { long fill[41]; memcpy(fill, st, sizeof fill); for (long i = 0; i < nw; i++) idx[fill[A[i]]++] = i; }
    /* jobs (a, k) */
    int ja[4096], jk[4096], njob = 0; u128 two_j = (u128)1 << j;
    for (int a = 1; a <= j; a++) for (int k = a; k <= KMAX; k++){
      u128 maxD = 2 * PK[a - 1] * two_j; if (PK[k] > maxD) break; ja[njob] = a; jk[njob] = k; njob++; }
    #pragma omp parallel for schedule(dynamic, 1)
    for (int q = 0; q < njob; q++){
      int a = ja[q], k = jk[q]; u128 pk = PK[k]; long n1 = cnt[a], n0 = cnt[a - 1];
      kf *X = malloc((n1 + 1) * sizeof(kf)), *Y = malloc((n0 + 1) * sizeof(kf));
      for (long i = 0; i < n1; i++){ long w = idx[st[a] + i]; X[i].r = R[w] % pk; X[i].f = F[w]; }
      for (long i = 0; i < n0; i++){ long w = idx[st[a - 1] + i]; Y[i].r = ((u128)p * (R[w] % pk) + (two_j % pk)) % pk; Y[i].f = F[w]; }
      qsort(X, n1, sizeof(kf), cmpkf); qsort(Y, n0, sizeof(kf), cmpkf);
      double tot = 0, star = 0; long i = 0, jj = 0;
      while (i < n1 && jj < n0){
        if (X[i].r < Y[jj].r) i++; else if (X[i].r > Y[jj].r) jj++;
        else { u128 r = X[i].r; long x0 = 0, x1 = 0, y0 = 0, y1 = 0;
          while (i < n1 && X[i].r == r){ if (X[i].f) x1++; else x0++; i++; }
          while (jj < n0 && Y[jj].r == r){ if (Y[jj].f) y1++; else y0++; jj++; }
          tot += (double)(x0 + x1) * (y0 + y1); star += (double)x0 * y1 + (double)x1 * y0; } }
      Wt[j][a][k] = tot; Ws[j][a][k] = star; free(X); free(Y);
    }
    free(idx);
    fprintf(out, "# words j %d done (%d cells) %.1f s\n", j, njob, omp_get_wtime() - t0); fflush(out);
    for (int a = 1; a <= j; a++) for (int k = a; k <= KMAX; k++) if (Wt[j][a][k] > 0) fprintf(out, "W %d %d %d %.0f %.0f\n", j, a, k, Wt[j][a][k], Ws[j][a][k]);
    fflush(out);
  }
  /* ---------- bound rows ---------- */
  int TB = T < J ? T : J;
  for (int t = 2; t <= TB; t++){
    double act = 0, bnd = 0, raw = 0, B4 = 0;
    for (int k = 0; k <= t + 1; k++) act += M[t][k];
    for (int k = 1; k <= t + 1; k++){
      double mk = m[t][k], mk1 = m[t][k - 1], tr = mk < mk1 ? mk : mk1, b = 0;
      for (int j = 1; j <= t; j++) for (int a = 1; a <= j && a <= k; a++){ double mi = m[t - j][k - a]; if (mi) b += mi * Ws[j][a][k]; }
      raw += b; bnd += b < tr ? b : tr;
      double Nk = (double)ordp * pow(p, k - 1), Nk1 = k - 1 == 0 ? 1 : (double)ordp * pow(p, k - 2);
      double ck = k <= t ? exp(lchoose(t, k)) : 0, ck1 = exp(lchoose(t, k - 1));
      double a1 = ck < Nk ? ck : Nk, a0 = ck1 < Nk1 ? ck1 : Nk1, v = a1 < a0 ? a1 : a0, ls = a1 * a0 / Nk; if (ls < v) v = ls; B4 += v;
    }
    fprintf(out, "ROW p %d t %d actual %.0f bound %.0f raw %.0f B469 %.1f bound/B469 %.4f actual/B469 %.4f bound/actual %.3f\n", p, t, act, bnd, raw, B4, bnd / B4, act / B4, bnd / (act > 0 ? act : 1));
  }
  fprintf(out, "# total %.1f s\n", omp_get_wtime() - t0); fclose(out); return 0;
}
