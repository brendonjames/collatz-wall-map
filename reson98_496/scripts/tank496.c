/* Build 496: exact mod-4 tank counts for three mirror machines, per F-digit tape prefix.
   Machine (p/q): odd-ish start z, write z = q*u + d with d in the legal pair {d0, d1}; T(z) = p*u + f(d).
     9/8 : q = 8, d in {3, 7}, f(3) = 4, f(7) = 9      (the relay of 435/467, copied rule)
     5/4 : q = 4, d in {1, 3}, f(1) = 2, f(3) = 4      (B5 tank map of 430: T(4a + r) = 5a + r + 1)
     7/4 : q = 4, d in {1, 3}, f(1) = 4, f(3) = 6      (T(4a + r) = 7a + r + 3, the only shift that has a mirror at -4)
   A tape is a word in {d0, d1}^B; its start m is the unique m in [0, q^B) that follows it; tank C_B = T^B(m).
   DFS as in 467: carry C = tank of the minimal start so far and P = p^t; the next base-q digit b of m is forced by the
   next letter.  Exact in unsigned __int128 (9^38 < 2^121, 7^38 < 2^107).
   usage: tank496 MACHINE(98|54|74) BMAX F nthreads out_prefix
          prints "B n0 n1 n2 n3"; writes out_prefix_prefix.bin  (uint64 [2^F][BMAX+1][4]) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int BMAX, F, Q, QB, PP, D[2], FD[2];
static int inv_mod_q(int a) { for (int x = 1; x < Q; x++) if ((a * x) % Q == 1) return x; return -1; }
static int PINV[8];
static void dfs(int t, u128 C, u128 P, unsigned long long (*cnt)[4]) {
  cnt[t][(int)(C & 3)]++;
  if (t == BMAX) return;
  int c = (int)(C & (Q - 1)), pi = PINV[(int)(P & (Q - 1))];
  for (int k = 0; k < 2; k++) {
    int d = D[k];
    int b = ((((d - c) & (Q - 1)) * pi) & (Q - 1));
    u128 v = C + P * (u128)b;
    u128 u = v >> QB;
    dfs(t + 1, (u128)PP * u + (u128)FD[k], P * (u128)PP, cnt);
  }
}
int main(int argc, char **argv) {
  int mach = atoi(argv[1]); BMAX = atoi(argv[2]); F = atoi(argv[3]); int nth = atoi(argv[4]); char *pre = argv[5];
  if (mach == 98) { Q = 8; QB = 3; PP = 9; D[0] = 3; D[1] = 7; FD[0] = 4; FD[1] = 9; }
  else if (mach == 54) { Q = 4; QB = 2; PP = 5; D[0] = 1; D[1] = 3; FD[0] = 2; FD[1] = 4; }
  else if (mach == 74) { Q = 4; QB = 2; PP = 7; D[0] = 1; D[1] = 3; FD[0] = 4; FD[1] = 6; }
  else { fprintf(stderr, "machine?\n"); return 1; }
  for (int a = 0; a < Q; a++) PINV[a] = (a & 1) ? inv_mod_q(a) : 0;
  int NT = 1 << F;
  u128 *C0 = malloc(sizeof(u128) * NT), *P0 = malloc(sizeof(u128) * NT);
  for (int i = 0; i < NT; i++) {
    u128 C = 0, P = 1;
    for (int t = 0; t < F; t++) {
      int k = (i >> (F - 1 - t)) & 1; int d = D[k];
      int c = (int)(C & (Q - 1)), pi = PINV[(int)(P & (Q - 1))];
      int b = ((((d - c) & (Q - 1)) * pi) & (Q - 1));
      u128 v = C + P * (u128)b; u128 u = v >> QB;
      C = (u128)PP * u + (u128)FD[k]; P *= (u128)PP;
    }
    C0[i] = C; P0[i] = P;
  }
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
