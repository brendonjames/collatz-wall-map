/* Build 559: exact k-step subtree weight profiles for every residue u mod 2^(3k-1) and every phase 9^e mod 2^(3k-1), k = 1..KMAX.
   For each (u, phase) the k-step subtree's leaf weights give an integer count vector cnt[S] (S = popcount sum, S <= 3k).
   Writes:  "S k shell c_0 c_1 ... c_3k"  for every DISTINCT (shell, count vector), shell = min(free run of u, k);
            "M k e a_0 .. a_3k"          sum over u of cnt (uniform mean numerator) for phase e;
            "Q k e b_0 .. b_6k"          sum over u of cnt (x) cnt (second-moment numerator) for phase e.
   Everything is exact integers. usage: shellk559 MACHINE(0=B32,1=B32P) KMIN KMAX OUT [PHASECAP]
   With PHASECAP, only every (nph/PHASECAP)-th phase is visited (then the shell maxima are LOWER bounds and the M/Q lines cover only those phases). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int mach;
static u64 stepm(u64 y, u64 mask){ u64 r = (y & 7) == 3 ? 9*y + 5 : (mach ? 9*y - 7 : 9*y + 9); return (r >> 3) & mask; }
static int frr(u64 y, int bits, int cap){ int k = 0; while (k < cap && bits >= 2 && (y & 3) == 3){ y = stepm(y, (1ULL << (bits - 3)) - 1); bits -= 3; k++; } return k; }
#define HS (1 << 22)
static u64 hkey[HS][3]; static char hused[HS];
int main(int argc, char **argv){
  mach = atoi(argv[1]); int KMIN = atoi(argv[2]), KMAX = atoi(argv[3]); FILE *f = fopen(argv[4], "w"); u64 cap = argc > 5 ? strtoull(argv[5], 0, 10) : 0;
  for (int k = KMIN; k <= KMAX; k++){
    int n = 3*k - 1; u64 mod = 1ULL << n, mask = mod - 1; int Smax = 3*k;
    memset(hused, 0, sizeof hused); long nd = 0;
    u64 P = 1; u64 nph = n > 3 ? 1ULL << (n - 3) : 1;
    int L = 1 << k; u64 *z = malloc(8 * L); int *S = malloc(4 * L);
    u64 stride = (cap && nph > cap) ? nph / cap : 1;
    for (u64 e = 0; e < nph; e++, P = (P * 9) & mask){
      if (e % stride) continue;
      long long msum[64] = {0}, qsum[128] = {0};
      for (u64 u = 0; u < mod; u++){
        int cnt = 1; z[0] = u; S[0] = 0; u64 ph = P;
        for (int s = 0; s < k; s++){
          int bits = n - 3*s; u64 mk = (1ULL << bits) - 1, mk2 = bits > 3 ? (1ULL << (bits - 3)) - 1 : 0;
          for (int i = cnt - 1; i >= 0; i--){
            u64 zz = z[i]; int c = (int)((3 - zz) & 3);
            z[2*i] = stepm((zz + (u64)c * ph) & mk, mk2); z[2*i+1] = stepm((zz + (u64)(c + 4) * ph) & mk, mk2);
            int s0 = S[i]; S[2*i] = s0 + __builtin_popcount(c); S[2*i+1] = s0 + __builtin_popcount(c + 4);
          }
          cnt *= 2; ph = (ph * 9) & mask;
        }
        int cv[64] = {0}; for (int i = 0; i < L; i++) cv[S[i]]++;
        for (int a = 0; a <= Smax; a++){ msum[a] += cv[a]; if (cv[a]) for (int b = 0; b <= Smax; b++) qsum[a + b] += (long long)cv[a] * cv[b]; }
        int sh = frr(u, n, k);
        /* key: shell + counts packed (each count < 2^6 for k <= 6 ... use 7 bits) */
        u64 kk0 = sh, kk1 = 0, kk2 = 0;
        for (int a = 0; a <= Smax; a++){ u64 v = (u64)cv[a]; if (a < 8) kk0 |= v << (8 + 7*a); else if (a < 17) kk1 |= v << (7*(a - 8)); else kk2 |= v << (7*(a - 17)); }
        u64 h = (kk0 * 0x9E3779B97F4A7C15ULL ^ kk1 * 0xC2B2AE3D27D4EB4FULL ^ kk2 * 0x165667B19E3779F9ULL) >> 42;
        while (hused[h] && !(hkey[h][0] == kk0 && hkey[h][1] == kk1 && hkey[h][2] == kk2)) h = (h + 1) & (HS - 1);
        if (!hused[h]){ hused[h] = 1; hkey[h][0] = kk0; hkey[h][1] = kk1; hkey[h][2] = kk2; nd++;
          fprintf(f, "S %d %d", k, sh); for (int a = 0; a <= Smax; a++) fprintf(f, " %d", cv[a]); fprintf(f, "\n"); }
      }
      fprintf(f, "M %d %llu", k, e); for (int a = 0; a <= Smax; a++) fprintf(f, " %lld", msum[a]); fprintf(f, "\n");
      fprintf(f, "Q %d %llu", k, e); for (int a = 0; a <= 2*Smax; a++) fprintf(f, " %lld", qsum[a]); fprintf(f, "\n");
    }
    free(z); free(S); fflush(f); fprintf(stderr, "k %d distinct %ld\n", k, nd);
  }
  return 0;
}
