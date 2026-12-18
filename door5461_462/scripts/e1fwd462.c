// Build 462 E1.A: forward census of the door each odd seed lands through, and its drift.
// For odd x, the orbit's last odd value before 1 is a door (4^k - 1)/3; it lands on 2^(2k).
// Drift D(x) = sum over odd values v on the path from x to 1 (1 excluded) of log(1 + 1/(3v)), so P(x) = exp(D(x)).
// Memo for odd x < N; values above N are walked without memo. Long double sums.
// usage: e1fwd462 N   (prints a census; odd x in [1, N))
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static double *D; static uint8_t *K; static uint64_t N;
static const double TH[] = {0.0005, 0.0007, 0.00087, 0.0009, 0.001, 0.002, 0.01, 0.1, 0.1823215567939546};
#define NTH 9
int main(int argc, char **argv){
  N = strtoull(argv[1], 0, 10);
  uint64_t H = N / 2;
  D = malloc(H * sizeof(double)); K = calloc(H, 1);
  if (!D || !K){ fprintf(stderr, "alloc\n"); return 1; }
  // index i <-> odd x = 2i + 1
  K[0] = 0; D[0] = 0.0; // x = 1: no door (degenerate)
  static long double stv[100000];
  uint64_t cnt[40] = {0}; uint64_t ucnt[40][NTH]; for (int a = 0; a < 40; a++) for (int b = 0; b < NTH; b++) ucnt[a][b] = 0;
  double minD[40], maxD[40]; uint64_t argmin[40], argmax[40], xmin[40]; for (int a = 0; a < 40; a++){ minD[a] = 1e9; argmin[a] = 0; maxD[a] = -1; argmax[a] = 0; xmin[a] = 0; }
  uint64_t near = 0, maxpeak_over = 0;
  for (uint64_t i = 1; i < H; i++){
    uint64_t x0 = 2 * i + 1;
    // walk until a memoised value (< x0 and odd, computed) or a smaller already-done index
    int sp = 0; u128 v = x0; int door = -1;
    while (1){
      if (v < N && (uint64_t)v < x0){ break; }               // memo hit: all odd < x0 are done
      stv[sp] = (long double)v; sp++;
      if (v >= ((u128)1 << 64)) maxpeak_over++;
      u128 y = 3 * v + 1; while (!(y & 1)) y >>= 1;
      if (y == 1){ // v is the door
        int k = 0; u128 t = 3 * v + 1; while (t > 1){ t >>= 2; k++; } door = k; v = 1; break;
      }
      v = y;
      if (sp > 99000){ fprintf(stderr, "stack\n"); return 1; }
    }
    long double acc; int kk;
    if (v == 1){ acc = 0.0L; kk = door; }
    else { acc = D[(uint64_t)v / 2]; kk = K[(uint64_t)v / 2]; }
    // unwind: we only memo x0 itself (in-range larger values get their own pass later; exact either way)
    for (int s = sp - 1; s >= 0; s--){ long double w = stv[s]; acc += log1pl(1.0L / (3.0L * w)); }
    D[i] = (double)acc; K[i] = (uint8_t)kk;
    cnt[kk]++;
    for (int b = 0; b < NTH; b++){
      if (fabs((double)acc - TH[b]) < 1e-12) near++;
      if ((double)acc < TH[b]) ucnt[kk][b]++;
    }
    if (!xmin[kk]) xmin[kk] = x0;
    if (acc > maxD[kk]){ maxD[kk] = (double)acc; argmax[kk] = x0; }
    if (acc < minD[kk]){ minD[kk] = (double)acc; argmin[kk] = x0; }
  }
  printf("N %llu odd seeds %llu (x = 1 excluded) near-threshold %llu peaks above 2^64 %llu\n",
         (unsigned long long)N, (unsigned long long)(H - 1), (unsigned long long)near, (unsigned long long)maxpeak_over);
  printf("thresholds on D = log P:");
  for (int b = 0; b < NTH; b++) printf(" %.6g", TH[b]); printf("\n");
  for (int k = 0; k < 40; k++) if (cnt[k]){
    printf("door k %d x %llu count %llu share %.6e smallest_seed %llu maxD %.9e at %llu minD %.9e at %llu cumul:", k, (unsigned long long)(((1ULL << (2 * k)) - 1) / 3),
      (unsigned long long)cnt[k], (double)cnt[k] / (H - 1), (unsigned long long)xmin[k], maxD[k], (unsigned long long)argmax[k], minD[k], (unsigned long long)argmin[k]);
    for (int b = 0; b < NTH; b++) printf(" %llu", (unsigned long long)ucnt[k][b]);
    printf("\n");
  }
  // dyadic profile for door 7 (5461): count and ultra-soft (D < 0.0009) per [2^j, 2^(j+1))
  printf("door7 dyadic profile j count soft<0.0009 soft<0.00087\n");
  for (int j = 1; j < 64 && (1ULL << j) < N; j++){
    uint64_t lo = 1ULL << j, hi = lo << 1; if (hi > N) hi = N;
    uint64_t c = 0, u = 0, u2 = 0, all = 0;
    for (uint64_t x = lo | 1; x < hi; x += 2){ uint64_t i = x / 2; all++; if (K[i] == 7){ c++; if (D[i] < 0.0009) u++; if (D[i] < 0.00087) u2++; } }
    printf("dy %d odd %llu door7 %llu ultra %llu ultra87 %llu\n", j, (unsigned long long)all, (unsigned long long)c, (unsigned long long)u, (unsigned long long)u2);
  }
  return 0;
}
