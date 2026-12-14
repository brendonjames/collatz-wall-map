/* Build 329 P0.1: every 2 <= x0 < 2^LOGN drops strictly below x0 under T (x/2 even, (3x+1)/2 odd); exact tau_max.
   Sieve mod 2^k: for r in [0, 2^k) follow k steps of the parity word of r: T^t(x) = (3^u_t x + c_t)/2^t for every x = r mod 2^k.
   If some t <= k has 3^u_t < 2^t, the class drops at its first such t for every x > c_t/(2^t - 3^u_t) (and not before, since
   3^u_s >= 2^s gives T^s(x) >= x); smaller members are iterated directly.  Survivors (3^u_t >= 2^t for all t <= k) are scanned:
   x = r + j 2^k, start from T^k(x) = 3^u_k j + T^k(r) and iterate in unsigned 128-bit (overflow checked) until below x.
   Usage: scan329 LOGN K [mult] (mult = 3 for 3x+1; mult = 5 runs the 5x+1 control and reports non-dropping starts) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int MULT = 3;
static long direct(u128 x0, long cap){          /* steps until T^t(x0) < x0, or -1 if cap reached */
    u128 y = x0; long t = 0;
    while (y >= x0) { if (t >= cap) return -1;
        if (y & 1) { if (y > (((u128)1 << 126) / MULT)) { fprintf(stderr, "overflow\n"); exit(2); } y = (MULT * y + 1) >> 1; } else y >>= 1; t++; }
    return t; }
int main(int argc, char **argv){
    int LOGN = atoi(argv[1]), K = atoi(argv[2]); if (argc > 3) MULT = atoi(argv[3]);
    long R = 1L << K; double t0 = omp_get_wtime();
    int *surv = malloc(sizeof(int) * R); long ns = 0; uint64_t *A = malloc(8 * R), *Dr = malloc(8 * R);
    unsigned long long maxthr = 0; int maxfirst = 0;
    unsigned long long p3[64]; p3[0] = 1; for (int i = 1; i < 64; i++) p3[i] = p3[i - 1] * MULT;
    for (long r = 0; r < R; r++){
        u128 y = r; int u = 0, first = 0; u128 c = 0;    /* c = 2^t T^t(r) - 3^u r */
        for (int t = 1; t <= K; t++){
            if (y & 1) { y = (MULT * y + 1) >> 1; c = MULT * c + ((u128)1 << (t - 1)); u++; } else { y >>= 1; }
            if (!first && (u128)p3[u] < ((u128)1 << t)) { first = t;
                u128 thr = c / (((u128)1 << t) - p3[u]); if (thr > maxthr) maxthr = (unsigned long long)thr;
                if (t > maxfirst) maxfirst = t; break; }
        }
        if (!first) { surv[ns] = (int)r; A[ns] = p3[u]; Dr[ns] = (uint64_t)y; ns++; }
    }
    fprintf(stderr, "sieve mod 2^%d: %ld survivors (%.4f%%), dropped classes: max first-drop step %d, max threshold %llu\n", K, ns, 100.0 * ns / R, maxfirst, maxthr);
    /* small members of dropped classes, and every x below max(threshold, 2^K): iterate directly */
    unsigned long long lim = maxthr + 1; if (lim < (unsigned long long)R) lim = R;
    long tmax_small = 0; unsigned long long arg_small = 0, bad_small = 0;
    for (unsigned long long x = 2; x < lim; x++){ long s = direct(x, 100000); if (s < 0) { bad_small++; if (bad_small <= 10) printf("NO DROP (cap) x0 = %llu\n", x); continue; } if (s > tmax_small) { tmax_small = s; arg_small = x; } }
    long J = 1L << (LOGN - K); long tmax = 0; unsigned long long arg = 0, bad = 0;
    #pragma omp parallel
    { long lt = 0; unsigned long long la = 0, lb = 0;
      #pragma omp for schedule(dynamic, 64)
      for (long i = 0; i < ns; i++){
        for (long j = 0; j < J; j++){
            u128 x0 = (u128)surv[i] + ((u128)j << K); if (x0 < 2 || x0 < lim) continue;   /* small ones done above */
            u128 y = (u128)A[i] * j + Dr[i]; long t = K;
            while (y >= x0) { if (t > 100000) { lb++; break; }
                if (y & 1) { if (y > (((u128)1 << 126) / MULT)) { fprintf(stderr, "overflow\n"); exit(2); } y = (MULT * y + 1) >> 1; } else y >>= 1; t++; }
            if (t > lt) { lt = t; la = (unsigned long long)x0; }
        } }
      #pragma omp critical
      { if (lt > tmax || (lt == tmax && la < arg)) { tmax = lt; arg = la; } bad += lb; } }
    printf("T = x/2, (%dx+1)/2: all 2 <= x0 < 2^%d checked (sieve mod 2^%d, %ld survivor classes, %ld starts each)\n", MULT, LOGN, K, ns, J);
    printf("direct range x0 < %llu: max stopping time %ld at x0 = %llu, non-dropping (cap 1e5) %llu\n", lim, tmax_small, arg_small, bad_small);
    printf("sieved range: max stopping time %ld at x0 = %llu (dropped classes stop by step %d), non-dropping (cap 1e5) %llu\n", tmax, arg, maxfirst, bad);
    long T = tmax > tmax_small ? tmax : tmax_small; if (maxfirst > T) T = maxfirst;
    printf("tau_max(2^%d) = %ld   wall %.1f s\n", LOGN, T, omp_get_wtime() - t0);
    return 0; }
