/* Build 380 E2: every rational eta = A/B in lowest terms with 1 <= B <= BMAX and 1 <= eta < EMAX, exact survival in the
   half-open 3/2 half tube: T(eta) = first t >= 0 with frac((3/2)^t eta) >= 1/2.
   State: (3/2)^t eta = q_t + r_t / (2^t B), r_t < 2^t B.  Step: X = 3 (q_t 2^t B + r_t);  q_{t+1} 2^{t+1} B + r_{t+1} = X.
   So r_{t+1} = (3 r_t + (3 q_t mod 2) 2^t B) mod 2^{t+1} B and q_{t+1} = (3 q_t - (3 q_t mod 2)) / 2 + carry.  All integer (u128).
   usage: ratsweep380 BMAX EMAX nthreads   -> histogram, overall champions, per-B maxima */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static long long g(long long a, long long b) { while (b) { long long t = a % b; a = b; b = t; } return a; }
static int life(long long A, long long B, int cap) {
    u128 q = A / B, r = A % B, Y = B;        /* t = 0: eta = q + r/Y, Y = 2^t B */
    for (int t = 0; t < cap; t++) {
        if (2 * r >= Y) return t;            /* frac >= 1/2: out at step t */
        /* next: 3*(qY + r) over 2Y */
        u128 q3 = 3 * q; u128 r3 = 3 * r + (q3 & 1) * Y;   /* 3qY + 3r = (q3 - (q3&1)) Y + r3 = ((q3 - (q3&1))/2)(2Y) + r3 */
        u128 qn = (q3 - (q3 & 1)) / 2; u128 Yn = 2 * Y;
        while (r3 >= Yn) { r3 -= Yn; qn++; }
        q = qn; r = r3; Y = Yn;
    }
    return cap;
}
int main(int argc, char **argv) {
    int BMAX = atoi(argv[1]); long long EMAX = atoll(argv[2]); int nth = atoi(argv[3]); int CAP = 110;
    static unsigned long long hist[128]; static int bmax[1024]; static long long bA[1024]; static unsigned long long nB[1024];
    omp_set_num_threads(nth);
    #pragma omp parallel for schedule(dynamic, 1)
    for (int B = 1; B <= BMAX; B++) {
        unsigned long long h[128] = {0}; int best = -1; long long bestA = 0; unsigned long long n = 0;
        for (long long A = B; A < EMAX * B; A++) {
            if (B > 1 && g(A, B) != 1) continue;
            int T = life(A, B, CAP); h[T]++; n++;
            if (T > best) { best = T; bestA = A; }
        }
        #pragma omp critical
        { for (int i = 0; i < 128; i++) hist[i] += h[i]; bmax[B] = best; bA[B] = bestA; nB[B] = n; }
    }
    unsigned long long tot = 0; for (int i = 0; i < 128; i++) tot += hist[i];
    printf("rationals %llu (B <= %d, 1 <= eta < %lld)\nhist", tot, BMAX, EMAX);
    for (int i = 0; i < 128; i++) if (hist[i]) printf(" %d:%llu", i, hist[i]); printf("\n");
    for (int B = 1; B <= BMAX; B++) printf("B %d count %llu max %d at A %lld\n", B, nB[B], bmax[B], bA[B]);
    return 0;
}
