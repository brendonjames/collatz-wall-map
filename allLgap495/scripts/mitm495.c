/* Build 495 E2 engine: for slice (m, L, U), print every word (as a bitmask of its one-positions) with D | N(w),
   D = 2^L - m^U, N(w) = sum_j m^(U-j) 2^(k_j) (j = 1 the lowest one).  Meet in the middle at H = L/2:
   building a half from the bottom up, adding a new top one at position p maps S -> m S + 2^p (all residues mod |D|).
   N = m^(u2) S_low + 2^H S_high  (S_high computed on the upper half's own positions).  Sort the low residues
   r_low = m^(u2) S_low mod |D|, look up -2^H S_high mod |D|.  All arithmetic exact in 128 bits (|D| < 2^63).
   usage: mitm495 m L U   ->  lines "HIT <mask>" and a final "DONE count" */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 MOD, M;
typedef struct { u64 r; u64 mask; } item;
static item *A; static long na, cap;
static void push(u64 r, u64 mask){ if (na == cap){ cap = cap ? 2 * cap : 1 << 16; A = realloc(A, cap * sizeof(item)); } A[na].r = r; A[na].mask = mask; na++; }
static void gen(int n, int u, int p, int left, u64 S, u64 mask, int shift){
  if (left == 0){ push(S, mask); return; }
  if (n - p < left) return;
  /* include p */
  u64 S2 = (u64)(((u128)S * M + (((u128)1 << (p + shift)) % MOD)) % MOD);
  gen(n, u, p + 1, left - 1, S2, mask | (1ULL << (p + shift)), shift);
  gen(n, u, p + 1, left, S, mask, shift);
}
static int cmp(const void *a, const void *b){ u64 x = ((item*)a)->r, y = ((item*)b)->r; return x < y ? -1 : x > y; }
static u64 powmod(u64 b, int e){ u128 r = 1 % MOD, x = b % MOD; while (e){ if (e & 1) r = r * x % MOD; x = x * x % MOD; e >>= 1; } return (u64)r; }
int main(int argc, char **argv){
  M = atoi(argv[1]); int L = atoi(argv[2]), U = atoi(argv[3]);
  u128 two = (u128)1 << L, mU = 1; for (int i = 0; i < U; i++) mU *= M;
  MOD = (u64)(two > mU ? two - mU : mU - two);
  int H = L / 2; long hits = 0;
  for (int u1 = 0; u1 <= U; u1++){
    int u2 = U - u1; if (u1 > H || u2 > L - H) continue;
    /* low half: positions 0..H-1, shift 0; residue times m^u2 */
    na = 0; gen(H, u1, 0, u1, 0, 0, 0);
    u64 f = powmod(M, u2);
    for (long i = 0; i < na; i++) A[i].r = (u64)((u128)A[i].r * f % MOD);
    qsort(A, na, sizeof(item), cmp);
    long nlow = na; item *LOW = A; A = NULL; cap = 0; na = 0;
    /* high half: positions H..L-1; S_high built with the true 2^p (shift H) so N = m^u2 S_low + S_high */
    gen(L - H, u2, 0, u2, 0, 0, H);
    for (long i = 0; i < na; i++){
      u64 key = (MOD - A[i].r % MOD) % MOD;
      long lo = 0, hi = nlow;
      while (lo < hi){ long mid = (lo + hi) / 2; if (LOW[mid].r < key) lo = mid + 1; else hi = mid; }
      for (long j = lo; j < nlow && LOW[j].r == key; j++){ printf("HIT %llu\n", (unsigned long long)(LOW[j].mask | A[i].mask)); hits++; }
    }
    free(LOW); free(A); A = NULL; cap = 0; na = 0;
  }
  printf("DONE %ld\n", hits);
  return 0;
}
