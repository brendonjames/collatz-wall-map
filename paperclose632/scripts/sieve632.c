/* Build 632 Stage B: the single-slice 2-adic lock + wheel-prime sieve for three-bit weight 4, o = 1, k >= 18.
   z0 = 1:  9^u + 9^v + 3*9^w = E + 2^k   (E = 5; unordered pair {u, v} mod 2^15 is the cell, w mod 2^15 is pinned)
   z0 = 2:  9^u + 3*9^v       = E + 2^k   (E = 4; u mod 2^15 is the cell, v mod 2^15 is pinned)
   2-adic lock: k >= 18, so the left side = E mod 2^18; 9 has order 2^15 mod 2^18 and 3^(-1)(E - ...) is = 1 mod 8, so the pinned
   exponent is the exact 9-logarithm mod 2^18 (a 2^18 lookup table).
   Wheel locks: primes p with 9^(2^15) = 1 mod p (ord_p(9) | 2^15), so the cell fixes the left side mod p exactly; then 2^k = L_p mod p
   fixes k mod ord_p(2) or kills the cell (L_p = 0 or not a power of 2).  Locks used: 65537 (ord_2 32), 257 (16), 17 (8), 5 (4),
   41 (20), 193 (96); together k mod 480 = lcm.  A cell survives iff one k residue mod 480 is consistent with every lock.
   Config file (written by sieve632.py): "Z z0", "E2 e" (E mod 2^18), then "P p e_p" (E mod p) per lock prime.
   Output: one line per survivor "S u v w kmod480", and "END cells survivors seconds".
   usage: sieve632 CONFIG OUT */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64;
#define M18 (1u << 18)
#define T15 (1u << 15)
static int NP; static unsigned P[8], EP[8], O9[8], O2[8]; static unsigned *pw9[8]; static int *dl2[8];
int main(int argc, char **argv){
  FILE *c = fopen(argv[1], "r"); int z0 = 0; unsigned E2 = 0; char key[8]; unsigned a, b;
  while (fscanf(c, "%7s", key) == 1){
    if (!strcmp(key, "Z")){ if (fscanf(c, "%d", &z0) != 1) return 1; }
    else if (!strcmp(key, "E2")){ if (fscanf(c, "%u", &E2) != 1) return 1; }
    else if (!strcmp(key, "P")){ if (fscanf(c, "%u %u", &a, &b) != 2) return 1; P[NP] = a; EP[NP] = b; NP++; } }
  fclose(c);
  /* 2-adic tables */
  unsigned *p9 = malloc(sizeof(unsigned) * T15); int *lg9 = malloc(sizeof(int) * M18);
  for (unsigned i = 0; i < M18; i++) lg9[i] = -1;
  { u64 v = 1; for (unsigned x = 0; x < T15; x++){ p9[x] = (unsigned)v; lg9[v] = (int)x; v = v * 9 % M18; } }
  unsigned inv3 = 0; for (unsigned t = 1; t < M18; t += 2) if ((u64)3 * t % M18 == 1){ inv3 = t; break; }
  /* prime tables */
  for (int i = 0; i < NP; i++){
    unsigned p = P[i]; u64 v = 1; unsigned o = 0; do { v = v * 9 % p; o++; } while (v != 1); O9[i] = o;
    pw9[i] = malloc(sizeof(unsigned) * o); v = 1; for (unsigned x = 0; x < o; x++){ pw9[i][x] = (unsigned)v; v = v * 9 % p; }
    if (T15 % o){ fprintf(stderr, "prime %u: ord_9 %u does not divide 2^15\n", p, o); return 2; }
    dl2[i] = malloc(sizeof(int) * p); for (unsigned r = 0; r < p; r++) dl2[i][r] = -1;
    v = 1; o = 0; do { dl2[i][v] = (int)o; v = v * 2 % p; o++; } while (v != 1); O2[i] = o;
    if (480 % o){ fprintf(stderr, "prime %u: ord_2 %u does not divide 480\n", p, o); return 2; } }
  FILE *out = fopen(argv[2], "w"); u64 cells = 0, surv = 0; double t0 = omp_get_wtime();
  unsigned UMAX = T15;
  #pragma omp parallel for schedule(dynamic, 64) reduction(+:cells, surv)
  for (unsigned u = 0; u < UMAX; u++){
    unsigned vlo = (z0 == 1) ? u : 0, vhi = (z0 == 1) ? T15 : 1;
    for (unsigned v = vlo; v < vhi; v++){
      cells++;
      unsigned R; if (z0 == 1) R = (unsigned)(((u64)E2 + 2u * M18 - p9[u] - p9[v]) % M18); else R = (unsigned)(((u64)E2 + M18 - p9[u]) % M18);
      unsigned t = (unsigned)((u64)R * inv3 % M18); int w = lg9[t];
      if (w < 0) continue;                                   /* not 3 * (power of 9) mod 2^18: no k >= 18 */
      /* k mod 480 as a 480-bit mask */
      u64 mask[8]; for (int j = 0; j < 8; j++) mask[j] = ~0ULL; mask[7] = (1ULL << (480 - 448)) - 1;
      int dead = 0;
      for (int i = 0; i < NP && !dead; i++){
        unsigned p = P[i]; u64 L;
        if (z0 == 1) L = ((u64)pw9[i][u % O9[i]] + pw9[i][v % O9[i]] + 3ULL * pw9[i][(unsigned)w % O9[i]] + 4ULL * p - EP[i]) % p;
        else L = ((u64)pw9[i][u % O9[i]] + 3ULL * pw9[i][(unsigned)w % O9[i]] + 4ULL * p - EP[i]) % p;
        int r = dl2[i][L];
        if (r < 0){ dead = 1; break; }
        u64 nm[8] = {0}; for (unsigned k = (unsigned)r; k < 480; k += O2[i]) nm[k >> 6] |= 1ULL << (k & 63);
        u64 any = 0; for (int j = 0; j < 8; j++){ mask[j] &= nm[j]; any |= mask[j]; }
        if (!any) dead = 1; }
      if (dead) continue;
      surv++;
      #pragma omp critical
      { for (unsigned k = 0; k < 480; k++) if (mask[k >> 6] >> (k & 63) & 1) fprintf(out, "S %u %u %d %u\n", u, (z0 == 1) ? v : (unsigned)w, (z0 == 1) ? w : -1, k); }
    } }
  fprintf(out, "END z0 %d cells %llu survivors %llu sec %.1f\n", z0, cells, surv, omp_get_wtime() - t0); fclose(out);
  printf("z0 %d cells %llu survivors %llu sec %.1f\n", z0, cells, surv, omp_get_wtime() - t0);
  return 0; }
