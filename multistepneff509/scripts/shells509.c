/* Build 509 E1/E2: exact k-step subtree multipliers M_k(u; w) on the residue ring Z/2^(3k-1), split into free-run shells
   S_r = F_r \ F_{r+1} (r = freerun of u, capped at k; S_k = F_k).  w in {1/2, 1/4, 4/7, 16/49}.
   Lines:  P k d shell count  max[4] min[4] sum[4]                  (phase h = P^d, d = 0..ND-1)
           A k shell count max[4] min[4] sum[4]                     (all phases h = 1 mod 8 when k <= 5; else the ND depth phases)
           B k d rhoidx mu bad badshell[0..k]                       (E2: bad set {u : M_k(u; rho^2) >= mu(rho)^2}, mu = mean_u M_k(u; rho))
   usage: shells509 MACHINE kmin kmax ND out.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#include "common509.h"
static const double WV[4] = {0.5, 0.25, 4.0/7.0, 16.0/49.0};
typedef struct { double mx[4], mn[4], sm[4]; u64 n; } Sh;
static void shinit(Sh *s){ for (int i = 0; i < 4; i++){ s->mx[i] = -1; s->mn[i] = 1e300; s->sm[i] = 0; } s->n = 0; }
static void shadd(Sh *s, double *v){ for (int i = 0; i < 4; i++){ if (v[i] > s->mx[i]) s->mx[i] = v[i]; if (v[i] < s->mn[i]) s->mn[i] = v[i]; s->sm[i] += v[i]; } s->n++; }
static void shmerge(Sh *a, Sh *b){ for (int i = 0; i < 4; i++){ if (b->mx[i] > a->mx[i]) a->mx[i] = b->mx[i]; if (b->mn[i] < a->mn[i]) a->mn[i] = b->mn[i]; a->sm[i] += b->sm[i]; } a->n += b->n; }
static void pl(FILE *f, Sh *s){ fprintf(f, " %llu", s->n); for (int i = 0; i < 4; i++) fprintf(f, " %.17g", s->mx[i]); for (int i = 0; i < 4; i++) fprintf(f, " %.17g", s->mn[i]); for (int i = 0; i < 4; i++) fprintf(f, " %.17g", s->sm[i]); fprintf(f, "\n"); }
/* evaluate all residues at phase h; fill shells; optionally the E2 bad-set counts */
static void phase(int k, u64 h, Sh *sh, double *mu2, u64 *bad, u64 badsh[2][16]){
  u64 n = 1ULL << (3*k - 1); int nt = omp_get_max_threads();
  Sh loc[64][16]; for (int t = 0; t < nt; t++) for (int r = 0; r <= k; r++) shinit(&loc[t][r]);
  double *V = malloc(sizeof(double) * n * 4); unsigned char *RR = malloc(n);
  #pragma omp parallel for schedule(dynamic,4096)
  for (u64 u = 0; u < n; u++){ unsigned p[40] = {0}; subpoly(u, h, k, p, 0); double v[4];
    for (int i = 0; i < 4; i++){ double acc = 0, w = 1; for (int s = 0; s <= 3*k; s++){ acc += p[s]*w; w *= WV[i]; } v[i] = acc; V[u*4+i] = acc; }
    int r = fr64(u, k); RR[u] = r; shadd(&loc[omp_get_thread_num()][r], v); }
  for (int r = 0; r <= k; r++){ shinit(&sh[r]); for (int t = 0; t < nt; t++) shmerge(&sh[r], &loc[t][r]); }
  if (mu2){ for (int q = 0; q < 2; q++){ double mu = 0; for (int r = 0; r <= k; r++) mu += sh[r].sm[2*q]; mu /= n; mu2[q] = mu;
      bad[q] = 0; for (int r = 0; r <= k; r++) badsh[q][r] = 0;
      for (u64 u = 0; u < n; u++) if (V[u*4 + 2*q + 1] >= mu*mu){ bad[q]++; badsh[q][RR[u]]++; } } }
  free(V); free(RR); }
int main(int argc, char **argv){
  setmach(argv[1]); int kmin = atoi(argv[2]), kmax = atoi(argv[3]), ND = atoi(argv[4]); FILE *f = fopen(argv[5], "w");
  double t0 = omp_get_wtime();
  for (int k = kmin; k <= kmax; k++){
    u64 n = 1ULL << (3*k - 1), msk = n - 1; Sh all[16]; for (int r = 0; r <= k; r++) shinit(&all[r]);
    u64 h = 1; Sh sh[16]; double mu2[2]; u64 bad[2], badsh[2][16];
    for (int d = 0; d < ND; d++){ phase(k, h & msk, sh, (k <= 8) ? mu2 : NULL, bad, badsh);
      for (int r = 0; r <= k; r++){ fprintf(f, "P %d %d %d", k, d, r); pl(f, &sh[r]); if (k > 5) shmerge(&all[r], &sh[r]); }
      for (int q = 0; q < 2; q++){ fprintf(f, "B %d %d %d %.17g %llu", k, d, q, mu2[q], bad[q]); for (int r = 0; r <= k; r++) fprintf(f, " %llu", badsh[q][r]); fprintf(f, "\n"); }
      h = (h * PP) & msk; }
    if (k <= 5) for (u64 g = 1; g < n; g += 8){ phase(k, g, sh, NULL, NULL, NULL); for (int r = 0; r <= k; r++) shmerge(&all[r], &sh[r]); }
    for (int r = 0; r <= k; r++){ fprintf(f, "A %d %d", k, r); pl(f, &all[r]); }
    fflush(f); fprintf(stderr, "k %d done %.1f s\n", k, omp_get_wtime() - t0); }
  fclose(f); return 0; }
