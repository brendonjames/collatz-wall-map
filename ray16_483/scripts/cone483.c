/* Build 483 E1: key-lock meet-in-the-middle cone (453's engine, rewritten in C for s = 7, 8).
   Find every (e, X), e < 2L, X a multiset of s exponents in [0, L), with  sum_{x in X} 3^x = Q_e (mod K),  K a product of key primes.
   Split X = A + B, A a 4-multiset (hashed by its sum mod K), B an (s-4)-multiset; for each e and B look up Q_e - B.  Every multiset
   is some A + B, so the search is complete (each hit is printed once per split; Python deduplicates).
   input file: L s K, then L values 3^a mod K, then 2L values Q_e mod K.   usage: cone483 infile > hits */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static int L, S; static uint64_t K, pw[400], Q[800];
static int NF; static uint64_t FP[32]; static long FH[32]; static uint64_t *FHv[32]; static uint64_t Fpw[32][400], Fbase[32][800];
static int passes(int e, const int *A, const int *B, int nb){ for (int f = 0; f < NF; f++){ uint64_t p = FP[f]; u128 t = Fbase[f][e] + 8 * (u128)p; for (int i = 0; i < 4; i++) t -= Fpw[f][A[i]]; for (int i = 0; i < nb; i++) t -= Fpw[f][B[i]]; uint64_t v = (uint64_t)(t % p);
    long lo = 0, hi = FH[f]; while (lo < hi){ long md = (lo + hi) / 2; if (FHv[f][md] < v) lo = md + 1; else hi = md; } if (lo == FH[f] || FHv[f][lo] != v) return 0; } return 1; }
static uint64_t *hk; static uint32_t *hv; static uint64_t HM; static int (*Aset)[4]; static long nA;
static inline uint64_t addm(uint64_t a, uint64_t b){ uint64_t c = a + b; return c >= K ? c - K : c; }
static inline uint64_t mix(uint64_t x){ x ^= x >> 31; x *= 0x9E3779B97F4A7C15ULL; x ^= x >> 29; return x; }
int main(int argc, char **argv){
  FILE *f = fopen(argv[1], "r"); if (fscanf(f, "%d %d %lu", &L, &S, &K) != 3) return 1;
  for (int i = 0; i < L; i++) if (fscanf(f, "%lu", &pw[i]) != 1) return 1;
  for (int i = 0; i < 2 * L; i++) if (fscanf(f, "%lu", &Q[i]) != 1) return 1;
  /* optional filters: NF, then per filter: p h  H[h] (sorted)  3^a mod p (L)  (256 + Q_e) mod p (2L); a hit is printed only if T mod p lies in H */
  if (fscanf(f, "%d", &NF) != 1) NF = 0;
  for (int k = 0; k < NF; k++){ if (fscanf(f, "%lu %ld", &FP[k], &FH[k]) != 2) return 1; FHv[k] = malloc(8 * FH[k]);
    for (long i = 0; i < FH[k]; i++) if (fscanf(f, "%lu", &FHv[k][i]) != 1) return 1;
    for (int i = 0; i < L; i++) if (fscanf(f, "%lu", &Fpw[k][i]) != 1) return 1;
    for (int i = 0; i < 2 * L; i++) if (fscanf(f, "%lu", &Fbase[k][i]) != 1) return 1; }
  fclose(f);
  nA = 0; long cap = 1; for (int i = 0; i < 4; i++) cap = cap * (L + i) / (i + 1);
  Aset = malloc(sizeof(int[4]) * cap);
  HM = 1; while (HM < 2 * (uint64_t)cap) HM <<= 1; hk = malloc(8 * HM); hv = malloc(4 * HM);
  for (uint64_t i = 0; i < HM; i++) hv[i] = 0xffffffffu;
  for (int a = 0; a < L; a++) for (int b = a; b < L; b++) for (int c = b; c < L; c++) for (int d = c; d < L; d++){
    uint64_t s = addm(addm(pw[a], pw[b]), addm(pw[c], pw[d])); Aset[nA][0] = a; Aset[nA][1] = b; Aset[nA][2] = c; Aset[nA][3] = d;
    uint64_t h = mix(s) & (HM - 1); while (hv[h] != 0xffffffffu) h = (h + 1) & (HM - 1); hk[h] = s; hv[h] = (uint32_t)nA; nA++; }
  int nb = S - 4; long nB = 1; for (int i = 0; i < nb; i++) nB = nB * (L + i) / (i + 1);
  int (*Bset)[4] = malloc(sizeof(int[4]) * (nB + 1)); uint64_t *sB = malloc(8 * (nB + 1)); long m = 0;
  if (nb == 3){ for (int a = 0; a < L; a++) for (int b = a; b < L; b++) for (int c = b; c < L; c++){ Bset[m][0] = a; Bset[m][1] = b; Bset[m][2] = c; sB[m++] = addm(addm(pw[a], pw[b]), pw[c]); } }
  else if (nb == 4){ for (int a = 0; a < L; a++) for (int b = a; b < L; b++) for (int c = b; c < L; c++) for (int d = c; d < L; d++){ Bset[m][0] = a; Bset[m][1] = b; Bset[m][2] = c; Bset[m][3] = d; sB[m++] = addm(addm(pw[a], pw[b]), addm(pw[c], pw[d])); } }
  else if (nb == 1){ for (int a = 0; a < L; a++){ Bset[m][0] = a; sB[m++] = pw[a]; } }
  else if (nb == 2){ for (int a = 0; a < L; a++) for (int b = a; b < L; b++){ Bset[m][0] = a; Bset[m][1] = b; sB[m++] = addm(pw[a], pw[b]); } }
  else return 2;
  long hits = 0;
  #pragma omp parallel for schedule(dynamic, 64) reduction(+:hits)
  for (long j = 0; j < m; j++){
    for (int e = 0; e < 2 * L; e++){
      uint64_t t = Q[e] >= sB[j] ? Q[e] - sB[j] : Q[e] + K - sB[j];
      uint64_t h = mix(t) & (HM - 1);
      while (hv[h] != 0xffffffffu){ if (hk[h] == t && passes(e, Aset[hv[h]], Bset[j], nb)){ int *A = Aset[hv[h]];
          #pragma omp critical
          { printf("%d", e); for (int i = 0; i < 4; i++) printf(" %d", A[i]); for (int i = 0; i < nb; i++) printf(" %d", Bset[j][i]); printf("\n"); }
          hits++; }
        h = (h + 1) & (HM - 1); } } }
  fprintf(stderr, "L %d s %d: A %ld B %ld lookups %ld hits %ld\n", L, S, nA, m, m * 2L * L, hits);
  return 0; }
