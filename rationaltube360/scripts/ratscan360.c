/* Build 360 E2: exact rational census in the 3/2 half tube.  For every coprime P/Q with 1 <= Q <= QMAX and 0 < P/Q < XMAX:
   T(P/Q) = first t >= 0 with frac((3/2)^t P/Q) outside [0, 1/2) (half-open) / [0, 1/2] (closed).
   frac((3/2)^t P/Q) = (P 3^t mod Q 2^t) / (Q 2^t), so the test is the integer comparison  2 (P 3^t mod Q 2^t)  vs  Q 2^t.
   Exact in unsigned __int128 while P 3^t < 2^127 (overflow is flagged and counted, never guessed).
   Records the histogram, the champion (largest T, then least P/Q), and the champion among xi >= 1.
   tube: 0 half-open [0,1/2), 1 closed [0,1/2], 2 critical [0,1/3] u [2/3,1).
   usage: ratscan360 QMAX XMAX tube            (all coprime P/Q)
          ratscan360 AMAX PBITS tube dyadic     (every odd P < 2^PBITS over 2^a, a = 1..AMAX) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static uint64_t gcd(uint64_t a, uint64_t b) { while (b) { uint64_t t = a % b; a = b; b = t; } return a; }
int main(int argc, char **argv) {
    int QMAX = atoi(argv[1]); long XMAX = atol(argv[2]); int closed = atoi(argv[3]); int DY = argc > 4;
    if (DY) { if (QMAX > 60 || XMAX > 40) { fprintf(stderr, "caps\n"); return 1; } }
    unsigned long long hist[200] = {0}, ovf = 0, total = 0;
    int bestT = -1, bestT1 = -1; uint64_t bP = 0, bQ = 1, bP1 = 0, bQ1 = 1;
    double t0 = omp_get_wtime();
    #pragma omp parallel
    {
        unsigned long long h[200] = {0}, ov = 0, tot = 0; int bT = -1, bT1 = -1; uint64_t lP = 0, lQ = 1, lP1 = 0, lQ1 = 1;
        #pragma omp for schedule(dynamic, 4)
        for (int Q = 1; Q <= QMAX; Q++) {
            uint64_t PM = DY ? (1ULL << XMAX) : (uint64_t)XMAX * Q;
            uint64_t QQ = DY ? (1ULL << Q) : (uint64_t)Q;
            for (uint64_t P = 1; P < PM; P += (DY ? 2 : 1)) {
                if (!DY && gcd(P, Q) != 1) continue;
                tot++;
                u128 num = P, den = QQ; int t = 0, dead = 0, of = 0;
                for (;;) {
                    u128 r = num % den;           /* frac = r / den */
                    if (closed == 2 ? (3 * r > den && 3 * r < 2 * den) : closed ? (2 * r > den) : (2 * r >= den)) { dead = 1; break; }
                    if (num > (((u128)1) << 125) || den > (((u128)1) << 125)) { of = 1; break; }
                    num *= 3; den *= 2; t++;
                    if (t >= 199) { of = 1; break; }
                }
                if (of) { ov++; continue; }
                (void)dead; h[t]++;
                /* compare P/Q < lP/lQ via cross multiplication */
                if (t > bT || (t == bT && (u128)P * lQ < (u128)lP * QQ)) { bT = t; lP = P; lQ = QQ; }
                if (P >= QQ && (t > bT1 || (t == bT1 && (u128)P * lQ1 < (u128)lP1 * QQ))) { bT1 = t; lP1 = P; lQ1 = QQ; }
            }
        }
        #pragma omp critical
        {
            for (int i = 0; i < 200; i++) hist[i] += h[i]; ovf += ov; total += tot;
            if (bT > bestT || (bT == bestT && (u128)lP * bQ < (u128)bP * lQ)) { bestT = bT; bP = lP; bQ = lQ; }
            if (bT1 > bestT1 || (bT1 == bestT1 && (u128)lP1 * bQ1 < (u128)bP1 * lQ1)) { bestT1 = bT1; bP1 = lP1; bQ1 = lQ1; }
        }
    }
    printf("ratscan %s QMAX/AMAX %d XMAX/PBITS %ld tube %d: %llu rationals, overflow %llu, %.1f s\n", DY ? "dyadic" : "coprime", QMAX, XMAX, closed, total, ovf, omp_get_wtime() - t0);
    printf("hist"); int mx = 0; for (int i = 0; i < 200; i++) if (hist[i]) mx = i; for (int i = 0; i <= mx; i++) printf(" %llu", hist[i]); printf("\n");
    printf("champion overall: T = %d at %llu/%llu = %.12f\n", bestT, (unsigned long long)bP, (unsigned long long)bQ, (double)bP / bQ);
    printf("champion with xi >= 1: T = %d at %llu/%llu = %.12f\n", bestT1, (unsigned long long)bP1, (unsigned long long)bQ1, (double)bP1 / bQ1);
    return 0;
}
