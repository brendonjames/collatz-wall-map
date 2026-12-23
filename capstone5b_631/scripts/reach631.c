/* Build 631 Stage B1: which carry residues B_d mod 8^m are reached INSIDE one first-switch stratum.
   Stratum 1: e_1 = 1, e_2..e_(d-1) free.  Stratum 2: e_1 = 0, e_2 = 1, e_3..e_(d-1) free.  Stratum 0 = the whole cube (every word).
   Exact u128 carry: B32  Q = (-B - e) mod 8, B' = (9B + e + 9^s Q)/8;  B32P  Q = (3e - B) mod 8, B' = (9B - 3e + 9^s Q)/8.
   For every depth d = 2..D a bitset over B_d mod 8^MM (atomic OR); then the number of distinct residues mod 8^m, m = 1..MM, is printed.
   usage: reach631 MACH STRATUM D MM */
#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int mach, ST, D, MM; static u128 P9[64]; static u64 MODM; static u64 *BS[64];
static inline void mark(int d, u128 B){ u64 r = (u64)(B % MODM); __atomic_fetch_or(&BS[d][r >> 6], 1ULL << (r & 63), __ATOMIC_RELAXED); }
static inline u128 step(u128 B, int s, int e){
  int Q; if (!mach){ Q = (int)((16 - (int)(B & 7) - e) & 7); return (9*B + (u128)e + P9[s]*(u128)Q) >> 3; }
  Q = (int)((8 + 3*e - (int)(B & 7)) & 7); return (9*B - (u128)(3*e) + P9[s]*(u128)Q) >> 3; }
static void walk(int s, u128 B){ /* B = B_s; choose e_s */
  if (s > D - 1) return;
  for (int e = 0; e < 2; e++){ u128 nB = step(B, s, e); mark(s + 1, nB); walk(s + 1, nB); } }
int main(int argc, char **argv){
  mach = atoi(argv[1]); ST = atoi(argv[2]); D = atoi(argv[3]); MM = atoi(argv[4]);
  P9[0] = 1; for (int i = 1; i < 64; i++) P9[i] = P9[i-1] * 9;
  MODM = 1; for (int i = 0; i < MM; i++) MODM *= 8;
  for (int d = 0; d <= D; d++) BS[d] = calloc(MODM / 64 + 1, 8);
  /* forced prefix */
  u128 B = 0; int s = 1;
  if (ST == 1){ B = step(B, 1, 1); s = 2; mark(2, B); }
  else if (ST == 2){ B = step(B, 1, 0); B = step(B, 2, 1); s = 3; mark(3, B); }
  /* fan out 2^PB prefixes as parallel tasks */
  int PB = 14; if (PB > D - s - 1) PB = D - s - 1; if (PB < 0) PB = 0;
  { /* serial: depths s+1 .. s+PB */ int Dsave = D; D = s + PB; walk(s, B); D = Dsave; }
  #pragma omp parallel for schedule(dynamic, 1)
  for (int p = 0; p < (1 << PB); p++){
    u128 b = B; for (int j = 0; j < PB; j++) b = step(b, s + j, (p >> j) & 1);
    walk(s + PB, b); }
  for (int d = 2; d <= D; d++){
    printf("mach %d stratum %d d %d", mach, ST, d);
    for (int m = 1; m <= MM; m++){
      u64 mod = 1; for (int i = 0; i < m; i++) mod *= 8; u64 cnt = 0;
      /* residue r mod 8^m is reached iff some R = r mod 8^m is set */
      unsigned char *hit = calloc(mod, 1);
      for (u64 w = 0; w < MODM / 64 + 1; w++){ u64 x = BS[d][w]; while (x){ int b = __builtin_ctzll(x); x &= x - 1; u64 R = w * 64 + b; if (R < MODM) hit[R % mod] = 1; } }
      for (u64 r = 0; r < mod; r++) cnt += hit[r]; free(hit);
      printf(" m%d %llu/%llu", m, (unsigned long long)cnt, (unsigned long long)mod); }
    printf("\n"); }
  return 0; }
