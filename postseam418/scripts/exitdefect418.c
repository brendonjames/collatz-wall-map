/* Build 418 E1b: census of the exit-born defect on the TWIN98 chart of the B32 relay (z = y + 7).
   TWIN98: z -> (9z + d)/8, d = -9z mod 8 in [-3, 4] (unique).  Pinned (relay-legal) letters: z = 2 mod 8 (d = -2), z = 6 mod 8 (d = +2).
   For each seed z0 in [lo, hi) with z0 = 2, 6 mod 8: exit time T = min{t : z_t mod 8 not in {2, 6}} (= relay length of y0 = z0 - 7).
   Real shadow residual (Build 401 P0.3): Delta_s = (1/9) sum_j (8/9)^j d_(s+j), computed backward from s = H (truncation error <= 4 (8/9)^(H-s)).
   Tube point x_s = (z_s + Delta_s)/8; side sigma_s = -1 if frac(x_s) <= 4/9, +1 if >= 5/9; the first s >= T with frac in (4/9, 5/9) is G (tube exit).
   Exit-born defect (Build 401: on the prefix D_t = (8/9)^(T-t) E_T):
       E_T = (1/9) sum_{s = T}^{G-1} (8/9)^(s-T) (d_s - 2 sigma_s)     [truncated at the tube exit G; the dropped tail is <= 7/9 (8/9)^(G-T) x 9]
   Output: per exit time T = 1..8 and per exit residue z_T mod 8, a 160-bin histogram of E_T on [-4, 4], moments, and the G - T law.
   usage: exitdefect418 lo hi out.txt ; __int128 orbits, H = 400 steps. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef __int128 i128;
#define H 400
#define NB 160
static int twin_d(i128 z){ int r = (int)(((z % 8) + 8) % 8); int d = ((-9 * r) % 8 + 8) % 8; if (d > 4) d -= 8; return d; }
int main(int argc, char **argv){
  long long lo = atoll(argv[1]), hi = atoll(argv[2]);
  static long long hist[9][8][NB]; static double s1[9][8], s2[9][8]; static long long cnt[9][8], gl[64], trunc_big = 0, n = 0;
  i128 z[H + 1]; int d[H + 1]; double Dl[H + 1];
  for (long long z0 = lo; z0 < hi; z0++){
    int r0 = (int)(z0 % 8); if (r0 != 2 && r0 != 6) continue; n++;
    z[0] = z0; for (int t = 0; t < H; t++){ d[t] = twin_d(z[t]); z[t + 1] = (9 * z[t] + d[t]) / 8; }
    int T = 0; while (T < H && (((int)(z[T] % 8) == 2) || ((int)(z[T] % 8) == 6))) T++;
    Dl[H] = 0; for (int s = H - 1; s >= 0; s--) Dl[s] = d[s] / 9.0 + (8.0 / 9.0) * Dl[s + 1];
    double E = 0, w = 1.0 / 9; int G = T;
    for (int s = T; s < H - 60; s++){
      double x = ((double)((int)(((z[s] % 8) + 8) % 8)) + Dl[s]) / 8.0; double fr = x - floor(x); int sg;
      if (fr <= 4.0 / 9) sg = -1; else if (fr >= 5.0 / 9) sg = 1; else { G = s; break; }
      E += w * (d[s] - 2 * sg); w *= 8.0 / 9; G = s + 1; }
    if (G - T >= 300) trunc_big++;
    int tt = T > 8 ? 8 : T; int er = (int)(((z[T] % 8) + 8) % 8);
    int b = (int)floor((E + 4.0) / 8.0 * NB); if (b < 0) b = 0; if (b >= NB) b = NB - 1;
    hist[tt][er][b]++; s1[tt][er] += E; s2[tt][er] += E * E; cnt[tt][er]++; gl[(G - T) > 63 ? 63 : (G - T)]++; }
  FILE *f = fopen(argv[3], "w");
  fprintf(f, "SEEDS %lld TRUNC300 %lld\nGMINUST", n, trunc_big); for (int i = 0; i < 64; i++) fprintf(f, " %lld", gl[i]); fprintf(f, "\n");
  for (int t = 1; t <= 8; t++) for (int e = 0; e < 8; e++) if (cnt[t][e]){
    fprintf(f, "T %d R %d N %lld MEAN %.9f SD %.9f H", t, e, cnt[t][e], s1[t][e] / cnt[t][e], sqrt(s2[t][e] / cnt[t][e] - pow(s1[t][e] / cnt[t][e], 2)));
    for (int b = 0; b < NB; b++) fprintf(f, " %lld", hist[t][e][b]); fprintf(f, "\n"); }
  fclose(f); return 0; }
