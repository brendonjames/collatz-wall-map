/* Build 327: exact relay tree scanner.  Machines (relay letters, b bits per step, multiplier p):
     B32 : y=3 mod 8 -> (9y+5)/8 ; y=7 mod 8 -> (9y+9)/8 ; relay continues while y = 3 mod 4          (b=3, p=9)
     B32P: same with (9y-7)/8 on 7 mod 8 (positive ghost y = 7)                                     (b=3, p=9)
     B52 : y=3 mod 8 -> (25y+5)/8 ; y=7 mod 8 -> (25y+1)/8 ; while y = 3 mod 4                        (b=3, p=25)
     B53 : B_{5,3} long relay (Build 307): three odd (5z+1)/2 steps then a parity rounding: y -> (125y+39)/16 or (125y+47)/16; while long (b=4, p=125)
     B5  : y=3 mod 4 -> (5y+1)/4 ; y=1 mod 4 -> (5y+3)/4 ; while y odd                                (b=2, p=5)
   Node at depth m: residue r < 2^(b m) (the canonical integer r_W(sigma)), weight w = S2(r), exact image y = y_m(r) (int128).
   Children: r + t 2^(b m) for the t in [0, 2^b) with ok(y + t p^m); weight w + S2(t); image step(y + t p^m).
   The coin of a node: c = the smaller admissible t (B3x: c = (3 - y) mod 4, children c, c+4; B5: c = (1 - y) mod 2, children c, c+2).
   mode HIST MMAX: prints, for every depth m <= MMAX, counts n[m][w][c] (exact integers).
   mode DESERT MMAX: zero-desert length census (how many more steps the integer r relays with zero appended digits).
   mode MK MMAX K: for every depth m <= MMAX and k <= K, max over nodes of M_k(sigma; rho) = sum over depth-(m+k) descendants rho^(dw),
                   for rho in {1/2, 1/4, 0.6}.  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __int128 i128;
static int B, P; static int mach;
static i128 PW[64];
static int ok(i128 y){ if (mach == 3) return (int)(y & 1) == 1;
  if (mach == 4){ /* B53 long return: y, (5y+1)/2, and the next (5z+1)/2 all odd (three odd steps) */
    if (!(y & 1)) return 0; i128 z = (5 * y + 1) / 2; if (!(z & 1)) return 0; z = (5 * z + 1) / 2; return (int)(z & 1); }
  return (int)(y & 3) == 3; }
static i128 step(i128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) / 8 : (9 * y + 9) / 8;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) / 8 : (9 * y - 7) / 8;
  if (mach == 2) return ((y & 7) == 3) ? (25 * y + 5) / 8 : (25 * y + 1) / 8;
  if (mach == 4){ i128 z = (125 * y + 39) / 8; return (z & 1) ? (z + 1) / 2 : z / 2; }
  return ((y & 3) == 3) ? (5 * y + 1) / 4 : (5 * y + 3) / 4; }
static int pc(int t){ return __builtin_popcount(t); }
#define MAXM 40
#define MAXW 130
static unsigned long long H[MAXM + 1][MAXW][8];
static int MMAX;
static void dfs(int m, int w, i128 y){
  int c = -1;
  for (int t = 0; t < (1 << B); t++) if (ok(y + (i128)t * PW[m])) { c = t; break; }
  H[m][w][c < 0 ? 7 : c]++;
  if (m == MMAX) return;
  for (int t = 0; t < (1 << B); t++){ i128 yy = y + (i128)t * PW[m]; if (ok(yy)) dfs(m + 1, w + pc(t), step(yy)); }
}
/* DESERT: for every node, d = number of further zero-cost steps (t = 0 admissible repeatedly: the integer r itself keeps relaying) */
static unsigned long long D[MAXM + 1][64]; static int DMAX;
static void des(int m, i128 y){
  int d = 0; i128 z = y; while (d < 63 && ok(z)) { z = step(z); d++; }
  D[m][d]++;
  if (m == DMAX) return;
  for (int t = 0; t < (1 << B); t++){ i128 yy = y + (i128)t * PW[m]; if (ok(yy)) des(m + 1, step(yy)); }
}
/* MK */
#define KMAX 16
static double RH[3] = {0.5, 0.25, 0.6};
static double best[MAXM + 1][KMAX + 1][3];
static int KK, MM;
static void mk(int m, i128 y, double V[KMAX + 1][3]){
  /* V[k][j] = sum over depth (m+k) descendants of rho_j^(dw), for k <= KK and m + k <= MM + KK */
  for (int k = 0; k <= KK; k++) for (int j = 0; j < 3; j++) V[k][j] = (k == 0);
  if (m < MM + KK){
    for (int t = 0; t < (1 << B); t++){ i128 yy = y + (i128)t * PW[m]; if (!ok(yy)) continue;
      double W[KMAX + 1][3]; mk(m + 1, step(yy), W);
      for (int k = 1; k <= KK; k++) for (int j = 0; j < 3; j++){ double f = 1; for (int q = 0; q < pc(t); q++) f *= RH[j]; V[k][j] += f * W[k - 1][j]; } }
  }
  if (m <= MM) for (int k = 0; k <= KK && m + k <= MM + KK; k++) for (int j = 0; j < 3; j++) if (V[k][j] > best[m][k][j]) best[m][k][j] = V[k][j];
}
int main(int argc, char **argv){
  const char *name = argv[1];
  if (!strcmp(name, "B32")) { mach = 0; B = 3; P = 9; } else if (!strcmp(name, "B32P")) { mach = 1; B = 3; P = 9; }
  else if (!strcmp(name, "B52")) { mach = 2; B = 3; P = 25; } else if (!strcmp(name, "B53")) { mach = 4; B = 4; P = 125; }
  else { mach = 3; B = 2; P = 5; }
  PW[0] = 1; for (int i = 1; i < 64; i++) PW[i] = PW[i - 1] * P;
  if (!strcmp(argv[2], "HIST")){
    MMAX = atoi(argv[3]); dfs(0, 0, 0);
    for (int m = 0; m <= MMAX; m++) for (int w = 0; w < MAXW; w++) for (int c = 0; c < 8; c++) if (H[m][w][c]) printf("%d %d %d %llu\n", m, w, c, H[m][w][c]);
  } else if (!strcmp(argv[2], "DESERT")){
    DMAX = atoi(argv[3]); des(0, 0);
    for (int m = 0; m <= DMAX; m++) for (int d = 0; d < 64; d++) if (D[m][d]) printf("%d %d %llu\n", m, d, D[m][d]);
  } else {
    MM = atoi(argv[3]); KK = atoi(argv[4]); double V[KMAX + 1][3]; mk(0, 0, V);
    for (int m = 0; m <= MM; m++) for (int k = 0; k <= KK; k++) printf("%d %d %.10f %.10f %.10f\n", m, k, best[m][k][0], best[m][k][1], best[m][k][2]);
  }
  return 0; }
