/* Build 467 E1: exact mod-4 tank counts of the 9/8 relay for every B <= BMAX.
   Relay: z = 8u + 3 -> 9u + 4,  z = 8u + 7 -> 9u + 9  (i.e. (9z + 5)/8 and (9z + 9)/8), other residues illegal.
   A tape is a word in {3, 7}^B; its start m is the unique m in [0, 8^B) following it; the tank is C_B = T^B(m).
   Same DFS as 435 (C = tank of the minimal start so far, P = 9^t; choose the next base-8 digit b of m), but only C mod 4 is
   tallied, at every depth, and per depth-F prefix (for the autopsy).  Exact in unsigned __int128 (9^34 < 2^106).
   usage: tank467 BMAX F nthreads out_prefix   -> prints "B n0 n1 n2 n3"; writes out_prefix_prefix.bin (uint64 [2^F][BMAX+1][4]) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int BMAX, F;
static const int PINV[8] = {0, 1, 0, 3, 0, 5, 0, 7};   /* inverses mod 8 of odd residues (9^t = 1 mod 8 anyway) */
static void dfs(int t, u128 C, u128 P, unsigned long long (*cnt)[4]) {
  cnt[t][(int)(C & 3)]++;
  if (t == BMAX) return;
  int c = (int)(C & 7), pi = PINV[(int)(P & 7)];
  for (int k = 0; k < 2; k++) {
    int d = k ? 7 : 3;
    int b = ((((d - c) & 7) * pi) & 7);
    u128 v = C + P * (u128)b;               /* v = d mod 8 */
    u128 u = v >> 3;
    dfs(t + 1, 9 * u + (d == 3 ? 4 : 9), P * 9, cnt);
  }
}
int main(int argc, char **argv) {
  BMAX = atoi(argv[1]); F = atoi(argv[2]); int nth = atoi(argv[3]); char *pre = argv[4];
  int NT = 1 << F;
  u128 *C0 = malloc(sizeof(u128) * NT), *P0 = malloc(sizeof(u128) * NT);
  /* frontier at depth F, task index = tape prefix bits (first digit = most significant; bit 1 = digit 7) */
  unsigned long long (*low)[4] = calloc(F + 1, sizeof *low);   /* counts at depths < F, computed here */
  for (int i = 0; i < NT; i++) {
    u128 C = 0, P = 1;
    for (int t = 0; t < F; t++) {
      if (i == 0) low[t][(int)(C & 3)]++;   /* placeholder; depth < F counts are recomputed below */
      int d = ((i >> (F - 1 - t)) & 1) ? 7 : 3;
      int c = (int)(C & 7), pi = PINV[(int)(P & 7)];
      int b = ((((d - c) & 7) * pi) & 7);
      u128 v = C + P * (u128)b; u128 u = v >> 3;
      C = 9 * u + (d == 3 ? 4 : 9); P *= 9;
    }
    C0[i] = C; P0[i] = P;
  }
  /* exact counts for depths < F by a small direct pass */
  unsigned long long (*sm)[4] = calloc(F + 1, sizeof *sm);
  { int sb = BMAX; BMAX = F - 1 < 0 ? 0 : F - 1; dfs(0, 0, 1, sm); BMAX = sb; }
  unsigned long long *PRE = calloc((size_t)NT * (BMAX + 1) * 4, 8);
  omp_set_num_threads(nth);
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < NT; i++) {
    unsigned long long (*cnt)[4] = calloc(BMAX + 1, sizeof *cnt);
    dfs(F, C0[i], P0[i], cnt);
    memcpy(PRE + (size_t)i * (BMAX + 1) * 4, cnt, sizeof(unsigned long long) * (BMAX + 1) * 4);
    free(cnt);
  }
  for (int B = 0; B <= BMAX; B++) {
    unsigned long long n[4] = {0, 0, 0, 0};
    if (B < F) { for (int r = 0; r < 4; r++) n[r] = sm[B][r]; }
    else for (int i = 0; i < NT; i++) for (int r = 0; r < 4; r++) n[r] += PRE[((size_t)i * (BMAX + 1) + B) * 4 + r];
    printf("B %d %llu %llu %llu %llu\n", B, n[0], n[1], n[2], n[3]);
  }
  char fn[512]; snprintf(fn, sizeof fn, "%s_prefix.bin", pre); FILE *f = fopen(fn, "wb");
  fwrite(PRE, 8, (size_t)NT * (BMAX + 1) * 4, f); fclose(f);
  return 0;
}
