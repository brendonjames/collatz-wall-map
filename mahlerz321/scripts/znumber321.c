/* Build 321 E2: exact sweep of the 3/2 "Z-number" tube {(3/2)^t xi} in [0, 1/2) (half-open, the real problem) and its closed
   relaxation [0, 1/2]. Reduction (PROVED in build321.md): the allowed part of the unit cell [k, k+1) is [k, k+1/2); its image
   under x -> 3x/2 meets the allowed set in at most ONE piece (plus, in the closed variant only, one extra single point), and the
   piece sits in cell k' = ceil(3k/2). Write the piece as x_t = k_t + delta, delta in [A/D, B/D) with D = 2^(t+1). Then
     eps = k_t mod 2,  A' = max(3A - eps*D, 0),  B' = min(3B - eps*D, D),  D' = 2D,  k_(t+1) = (3 k_t + eps)/2,
   all exact integers (A, B <= D). Half-open: the piece dies when A' >= B'. Closed: dies when A' > B', and when eps = 1 and A = 0
   an extra point (delta = 1/2 in cell (3k-1)/2) is born and followed exactly.
   T(k) = number of steps survived = first t at which the piece is empty (t = 0 means [k, k+1/2) itself; it never is).
   Usage: znumber321 K0 K1 closed(0/1). Prints the depth histogram, T_max and its champions. OpenMP over k. */
#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
typedef __int128 i128;
static int TCAP = 118;
static int surv(i128 k, i128 A, i128 B, i128 D, int t, int closed) {
    int best = 0;                                       /* deepest point branch spawned so far */
    for (;;) {
        if (t >= TCAP) return -1;                       /* overflow guard: report, never guess */
        int eps = (int)(k & 1);
        if (closed && eps == 1 && A == 0) {              /* extra point: x_(t+1) = (3k-1)/2 + 1/2 exactly */
            i128 kp = (3 * k - 1) / 2, Dp = 2 * D;        /* point delta = 1/2 = D/Dp, as degenerate [D, D] over Dp */
            int r = surv(kp, D, D, Dp, t + 1, closed);
            if (r < 0) return -1; if (r > best) best = r;
        }
        i128 A2 = 3 * A - eps * D, B2 = 3 * B - eps * D;
        if (A2 < 0) A2 = 0; if (B2 > D) B2 = D;
        k = (3 * k + eps) / 2; D = 2 * D; t++;
        A = A2; B = B2;
        if (closed ? (A > B) : (A >= B)) return best > t ? best : t;
    }
}
int main(int argc, char **argv) {
    long long K0 = atoll(argv[1]), K1 = atoll(argv[2]); int closed = atoi(argv[3]);
    static long long hist[200]; long long over = 0; int tmax = 0;
    #pragma omp parallel
    {
        long long h[200] = {0}, ov = 0; int tm = 0;
        #pragma omp for schedule(dynamic, 65536)
        for (long long k = K0; k <= K1; k++) {
            int T = surv((i128)k, 0, 1, 2, 0, closed);
            if (T < 0) { ov++; continue; }
            h[T]++; if (T > tm) tm = T;
        }
        #pragma omp critical
        { for (int i = 0; i < 200; i++) hist[i] += h[i]; over += ov; if (tm > tmax) tmax = tm; }
    }
    printf("range %lld %lld closed %d Tmax %d overflow %lld\nhist", K0, K1, closed, tmax, over);
    for (int i = 0; i <= tmax; i++) printf(" %lld", hist[i]); printf("\nchampions");
    int shown = 0;
    for (long long k = K0; k <= K1 && shown < 20; k++) { int T = surv((i128)k, 0, 1, 2, 0, closed); if (T == tmax) { printf(" %lld", k); shown++; } }
    printf("\n");
    return 0;
}
