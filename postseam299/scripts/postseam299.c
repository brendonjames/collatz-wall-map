/* Build 299: exhaustive post-seam scan of the B_{3,2} return map on octaves [2^N, 2^(N+1)).
   R(y) = y/2 (even); (3y+1)/4 (y = 1,5 mod 8); (9y+5)/8 (y = 3 mod 8); (9y+9)/8 (y = 7 mod 8).
   Exact unsigned 128-bit arithmetic with an overflow assertion. Per seed:
     tau(y)  = first t >= 1 with R^t(y) < y (first passage),
     B(y)    = last t in [1, Tmax] with R^t(y) >= y (latest bad exact window), with a proved early exit:
               z_k + 9 <= (9/8)^k (z + 9), so once (9/8)^(Tmax-t) (z+9) < y+9 the orbit can never climb back to y,
     for each c: W = ceil(c log2 y) (double, as in Build 292), fail_c = [R^W(y) >= y], d = log2 R^W(y) - log2 y,
     and the max of d over each (y mod 64, R^W(y) mod 64) pair (for the residue-potential LP).
   usage: postseam299 N   (scans octave N with OpenMP) -> stdout text block */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
typedef unsigned long long u64;
#define NC 14
static const double CS[NC] = {0.25, 0.33, 0.40, 0.50, 0.60, 0.70, 0.75, 0.80, 0.85, 0.90, 1.00, 1.05, 1.10, 1.25};
static inline u128 R(u128 y) {
    unsigned r = (unsigned)(y & 7);
    if (!(r & 1)) return y >> 1;
    if (r == 1 || r == 5) return (3 * y + 1) >> 2;
    if (r == 3) return (9 * y + 5) >> 3;
    return (9 * y + 9) >> 3;
}
static double lg128(u128 z) { return log2((double)z); }
int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    u64 lo = 1ULL << N, hi = 1ULL << (N + 1);
    const double L98 = log2(9.0 / 8.0);
    u64 fails[NC]; memset(fails, 0, sizeof fails);
    double worst[NC]; u64 worsty[NC];
    for (int i = 0; i < NC; i++) { worst[i] = -1e9; worsty[i] = 0; }
    static double tab[NC][64][64];
    for (int i = 0; i < NC; i++) for (int a = 0; a < 64; a++) for (int b = 0; b < 64; b++) tab[i][a][b] = -1e300;
    int taumax = 0; u64 tauy = 0; double tauratio = 0; u64 tauratio_y = 0;
    double bratio = 0; u64 by = 0; int bmaxv = 0; u64 unresolved = 0;
    double fpratio = 0; u64 fpy = 0;   /* (tau-1)/log2 y : smallest c with first passage within ceil(c log2 y) */
    u128 zmax = 0;
    #pragma omp parallel
    {
        u64 f_[NC]; memset(f_, 0, sizeof f_);
        double w_[NC]; u64 wy_[NC];
        for (int i = 0; i < NC; i++) { w_[i] = -1e9; wy_[i] = 0; }
        double (*t_)[64][64] = malloc(sizeof(double) * NC * 64 * 64);
        for (int i = 0; i < NC; i++) for (int a = 0; a < 64; a++) for (int b = 0; b < 64; b++) t_[i][a][b] = -1e300;
        int tm_ = 0; u64 ty_ = 0; double tr_ = 0; u64 try_ = 0; double br_ = 0; u64 by_ = 0; int bm_ = 0; u64 un_ = 0;
        double fr_ = 0; u64 fy_ = 0; u128 zm_ = 0;
        #pragma omp for schedule(dynamic, 65536)
        for (u64 y = lo; y < hi; y++) {
            double ly = log2((double)y);
            int Wc[NC]; int Wmaxc = 0;
            for (int i = 0; i < NC; i++) { Wc[i] = (int)ceil(CS[i] * ly); if (Wc[i] > Wmaxc) Wmaxc = Wc[i]; }
            int Tmax = (int)ceil(2.0 * ly) + 4; if (Tmax < Wmaxc) Tmax = Wmaxc;
            u128 z = y; int tau = 0, B = 0; int resolved = 0;
            for (int t = 1; t <= Tmax; t++) {
                z = R(z);
                if (z >> 120) { fprintf(stderr, "overflow\n"); exit(1); }
                if (z > zm_) zm_ = z;
                if (z >= (u128)y) B = t; else if (!tau) tau = t;
                for (int i = 0; i < NC; i++) if (Wc[i] == t) {
                    double d = lg128(z) - ly;
                    if (z >= (u128)y) f_[i]++;
                    if (d > w_[i]) { w_[i] = d; wy_[i] = y; }
                    int a = (int)(y & 63), b = (int)(z & 63);
                    if (d > t_[i][a][b]) t_[i][a][b] = d;
                }
                if (z < (u128)y && t >= Wmaxc) {
                    /* can the orbit climb back to y within Tmax? */
                    double room = (Tmax - t) * L98;
                    if (room < log2((double)(y + 9)) - log2((double)(z + 9)) - 1e-9) { resolved = 1; break; }
                }
            }
            if (!resolved && z >= (u128)y) un_++;
            if (!tau) tau = 9999;
            if (tau > tm_ || (tau == tm_ && y < ty_)) { tm_ = tau; ty_ = y; }
            double r1 = tau / ly; if (r1 > tr_) { tr_ = r1; try_ = y; }
            double r2 = (tau - 1) / ly; if (r2 > fr_) { fr_ = r2; fy_ = y; }
            double r3 = B / ly; if (r3 > br_) { br_ = r3; by_ = y; bm_ = B; }
        }
        #pragma omp critical
        {
            for (int i = 0; i < NC; i++) {
                fails[i] += f_[i];
                if (w_[i] > worst[i]) { worst[i] = w_[i]; worsty[i] = wy_[i]; }
                for (int a = 0; a < 64; a++) for (int b = 0; b < 64; b++) if (t_[i][a][b] > tab[i][a][b]) tab[i][a][b] = t_[i][a][b];
            }
            if (tm_ > taumax || (tm_ == taumax && ty_ < tauy)) { taumax = tm_; tauy = ty_; }
            if (tr_ > tauratio) { tauratio = tr_; tauratio_y = try_; }
            if (fr_ > fpratio) { fpratio = fr_; fpy = fy_; }
            if (br_ > bratio) { bratio = br_; by = by_; bmaxv = bm_; }
            unresolved += un_;
            if (zm_ > zmax) zmax = zm_;
        }
        free(t_);
    }
    printf("OCTAVE %d seeds %llu\n", N, (unsigned long long)(hi - lo));
    printf("TAU max %d at y %llu ; max tau/log2y %.6f at y %llu ; max (tau-1)/log2y %.6f at y %llu\n", taumax, tauy, tauratio, tauratio_y, fpratio, fpy);
    printf("BAD latest-bad-window B/log2y max %.6f at y %llu (B=%d) ; unresolved %llu ; max bits seen %d\n", bratio, by, bmaxv, unresolved,
           (int)(zmax >> 64 ? 64 + 64 - __builtin_clzll((u64)(zmax >> 64)) : 64 - __builtin_clzll((u64)zmax)));
    for (int i = 0; i < NC; i++) printf("C %.2f fails %llu worst %.6f at %llu\n", CS[i], fails[i], worst[i], worsty[i]);
    for (int i = 0; i < NC; i++) {
        printf("TAB %.2f", CS[i]);
        for (int a = 0; a < 64; a++) for (int b = 0; b < 64; b++) if (tab[i][a][b] > -1e299) printf(" %d:%d:%.9f", a, b, tab[i][a][b]);
        printf("\n");
    }
    return 0;
}
