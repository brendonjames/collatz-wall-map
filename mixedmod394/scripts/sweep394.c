/* sweep394.c -- exact full-cycle sweep of S3(2^n mod 3^L - 1) for n in [n0, n0 + P), P = ord of 2 on the odd part.
   Reports the minimum, the first n attaining it, the minimum off the shadow class n = 8 mod P, and the S3 histogram.
   usage: sweep394 L n0 P   (3^L - 1 must be < 2^62) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    int L = atoi(argv[1]); long long n0 = atoll(argv[2]); long long P = atoll(argv[3]);
    uint64_t M = 1; for (int i = 0; i < L; i++) M *= 3; M -= 1;
    uint64_t x = 1; for (long long i = 0; i < n0; i++) x = (x * 2) % M;
    long long hist[300] = {0}; int mn = 1000, mn_off = 1000; long long at = -1, at_off = -1;
    for (long long k = 0; k < P; k++) {
        long long n = n0 + k;
        uint64_t y = x; int s = 0;
        while (y) { s += (int)(y % 3); y /= 3; }
        hist[s]++;
        if (s < mn) { mn = s; at = n; }
        if ((n - 8) % P != 0 && s < mn_off) { mn_off = s; at_off = n; }
        x = (x << 1); if (x >= M) x -= M;
    }
    printf("L=%d M=%llu n0=%lld P=%lld  min S3 = %d at n = %lld;  min off the n = 8 mod P shadow = %d at n = %lld\n",
           L, (unsigned long long)M, n0, P, mn, at, mn_off, at_off);
    printf("histogram (S3: count) up to the first 12 nonzero bins:");
    int shown = 0; for (int s = 0; s < 300 && shown < 12; s++) if (hist[s]) { printf(" %d:%lld", s, hist[s]); shown++; }
    printf("\n");
    return 0;
}
