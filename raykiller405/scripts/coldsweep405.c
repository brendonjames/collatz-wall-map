/* Build 405 independent L = 72 co-weight sweep (own class list, own stepping, 192-bit Montgomery; no code from 371).
   Classes: c in [0, g), g = 2*3^12, with 2^c mod 3^13 having only 0/1 trits.  Sub-classes n = c + o72 + g t, t < o72/g.
   Bz = (13 - wt K) + min_{e < 144} S3((Q_e - (2^n - K)) mod 3^72 - 1)   (residue 0 -> 0, 371's convention).
   usage: coldsweep405 TH   prints every cell with Bz <= TH (line: cell c t Bz e) and the per-sub-class histogram. */
#include <stdio.h>
#include <stdlib.h>
#include "cold405.h"
int main(int argc, char **argv){
  int TH = atoi(argv[1]); s3_init();
  const int L = 72; const long g = 2L * 531441; const u128 o72 = 70607251260ULL; const long C = (long)(o72 / g);
  u192 M = {{1, 0, 0}}; for (int i = 0; i < L; i++){ u192 t; add192(&t, &M, &M); add192(&M, &t, &M); }
  u192 one = {{1, 0, 0}}; sub192(&M, &M, &one);
  u192 Mo = M; int v = 0; while (!(Mo.w[0] & 1)){ Mo.w[0] = (Mo.w[0] >> 1) | (Mo.w[1] << 63); Mo.w[1] = (Mo.w[1] >> 1) | (Mo.w[2] << 63); Mo.w[2] >>= 1; v++; }
  mont MT; mont_setup(&MT, &Mo);
  u192 p3[72]; p3[0] = one; for (int i = 1; i < L; i++){ u192 t; add192(&t, &p3[i - 1], &p3[i - 1]); add192(&p3[i], &t, &p3[i - 1]); }
  u192 Q[144], acc = {{0, 0, 0}};
  for (int e = 0; e < 144; e++){ Q[e] = acc; u192 t; uint64_t cy = add192(&t, &acc, &p3[(13 + e) % L]); if (cy || cmp192(&t, &M) >= 0){ u192 u; sub192(&u, &t, &M); t = u; } acc = t; }
  /* classes */
  const uint64_t P13 = 1594323; long *cls = malloc(sizeof(long) * 8192); uint64_t *Ks = malloc(sizeof(uint64_t) * 8192); int nc = 0;
  uint64_t x = 1;
  for (long c = 0; c < g; c++){ uint64_t y = x; int ok = 1; for (int i = 0; i < 13; i++){ if (y % 3 == 2){ ok = 0; break; } y /= 3; } if (ok){ cls[nc] = c; Ks[nc] = x; nc++; } x = 2 * x % P13; }
  fprintf(stderr, "classes %d, sub-classes per class %ld\n", nc, C);
  u192 st; pow2_mont(&MT, &st, (u128)g);
  long hist[300] = {0}; int gmin = 1 << 30;
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nc; i++){
    uint64_t K = Ks[i]; int wk = s3_64(K); u192 Ku = {{K, 0, 0}};
    u192 y; pow2_mont(&MT, &y, (u128)cls[i] + o72 - v);
    long lh[300] = {0}; int lmin = 1 << 30;
    for (long t = 0; t < C; t++){
      u192 X; from_mont(&MT, &X, &y); for (int k = 0; k < v; k++){ u192 tt; add192(&tt, &X, &X); X = tt; }
      u192 Y; if (cmp192(&X, &Ku) >= 0) sub192(&Y, &X, &Ku); else { u192 tt; add192(&tt, &X, &M); sub192(&Y, &tt, &Ku); }
      int mz = 1 << 30, ea = -1;
      for (int e = 0; e < 144; e++){ u192 V; if (cmp192(&Q[e], &Y) >= 0) sub192(&V, &Q[e], &Y); else { u192 tt; add192(&tt, &Q[e], &M); sub192(&V, &tt, &Y); }
        int s = iszero192(&V) ? 0 : s3_192(&V); if (s < mz){ mz = s; ea = e; } }
      int z = 13 - wk + mz; lh[z < 299 ? z : 299]++; if (z < lmin) lmin = z;
      if (z <= TH){
        #pragma omp critical
        { printf("cell c %ld t %ld Bz %d e %d\n", cls[i], t, z, ea); fflush(stdout); } }
      montmul(&MT, &y, &y, &st); }
    #pragma omp critical
    { for (int k = 0; k < 300; k++) hist[k] += lh[k]; if (lmin < gmin) gmin = lmin; } }
  printf("GLOBAL co-weight floor (sub-class level) %d\nhist", gmin); for (int k = 0; k < 300; k++) if (hist[k]) printf(" %d:%ld", k, hist[k]); printf("\n");
  return 0; }
