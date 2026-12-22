/* Build 559: exact relay-tree walker with a root filter, an arbitrary root and an arbitrary starting phase.
   usage: walk559 MACHINE(0=B32,1=B32P) ROOTLETTER(-1 = none, else the only letter allowed at the first step) D Z0 E0 ECUT OUT
   Tree: node (z, depth s) has letter c = (3 - z) mod 4 and children step(z + t 9^(E0+s)), t in {c, c+4}, weight popcount(t).
   Writes "H d u S count" for every depth d = 1..D (u = image mod 32, S = weight) and, at depth D, "P prefix u S count" with
   prefix = the first ECUT branch bits (0 = letter c, 1 = letter c+4) and u = image mod 32. 128-bit integers (exact to D + E0 <= 36). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __int128 i128; typedef unsigned long long u64;
static int mach, RL, D, E0, EC; static i128 P9[80];
static u64 (*H)[32][128]; static u64 (*PH)[32][128];
static inline i128 fdiv8(i128 v){ return v >= 0 ? v / 8 : -((-v + 7) / 8); }
static inline i128 step(i128 n){ int r = (int)(((n % 8) + 8) % 8);
  if (r == 3) return fdiv8(9*n + 5); return mach ? fdiv8(9*n - 7) : fdiv8(9*n + 9); }
static void walk(i128 z, int s, int S, int pre){
  if (s == D) return;
  int c = (int)(((3 - z) % 4 + 4) % 4);
  for (int b = 0; b < 2; b++){
    int t = c + 4*b; if (s == 0 && RL >= 0 && t != RL) continue;
    i128 zz = step(z + (i128)t * P9[E0 + s]); int SS = S + __builtin_popcount(t);
    int u = (int)(((zz % 32) + 32) % 32); int np = s < EC ? (pre | (b << s)) : pre;
    H[s + 1][u][SS]++;
    if (s + 1 == D) PH[np][u][SS]++;
    walk(zz, s + 1, SS, np);
  }
}
int main(int argc, char **argv){
  mach = atoi(argv[1]); RL = atoi(argv[2]); D = atoi(argv[3]); i128 z0 = 0; { const char *p = argv[4]; int neg = 0; if (*p == '-'){ neg = 1; p++; } while (*p) z0 = z0*10 + (*p++ - '0'); if (neg) z0 = -z0; }
  E0 = atoi(argv[5]); EC = atoi(argv[6]);
  P9[0] = 1; for (int i = 1; i < 80; i++) P9[i] = P9[i-1] * 9;
  H = calloc(D + 1, sizeof *H); PH = calloc(1 << EC, sizeof *PH);
  walk(z0, 0, 0, 0);
  FILE *f = fopen(argv[7], "w");
  for (int d = 1; d <= D; d++) for (int u = 0; u < 32; u++) for (int S = 0; S < 128; S++) if (H[d][u][S]) fprintf(f, "H %d %d %d %llu\n", d, u, S, H[d][u][S]);
  for (int p = 0; p < (1 << EC); p++) for (int u = 0; u < 32; u++) for (int S = 0; S < 128; S++) if (PH[p][u][S]) fprintf(f, "P %d %d %d %llu\n", p, u, S, PH[p][u][S]);
  fclose(f); return 0;
}
