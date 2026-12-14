/* Build 306: exhaustive {0,1}-digit census of 2^n in base b (3, 4 or 5) over n in [n0, n1).
   x = 2^n mod b^k (b^k < 2^62), exact.  The k digits of x are the bottom k digits of 2^n (zero-padded when 2^n < b^k, which never
   creates a fake digit >= 2).  A digit >= 2 in the window proves 2^n has a digit >= 2.  Window survivors are printed for exact
   re-checking; running records of j_min (position of the first digit >= 2) are printed too.
   Usage: census406 b k n0 n1 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    int b = atoi(argv[1]), k = atoi(argv[2]);
    uint64_t n0 = strtoull(argv[3], 0, 10), n1 = strtoull(argv[4], 0, 10);
    uint64_t M = 1; for (int i = 0; i < k; i++) M *= (uint64_t)b;
    /* x = 2^n0 mod M */
    u128 r = 1, base = 2 % M; uint64_t e = n0;
    while (e) { if (e & 1) r = r * base % M; base = base * base % M; e >>= 1; }
    uint64_t x = (uint64_t)r, surv = 0, pass_all = 0; int rec = -1;
    for (uint64_t n = n0; n < n1; n++) {
        uint64_t y = x; int j = 0;
        while (j < k) { if (y % b >= 2) break; y /= b; j++; }
        if (j == k) { printf("S %llu\n", (unsigned long long)n); surv++; }
        if (j > rec && n >= 9) { rec = j; printf("R %llu %d\n", (unsigned long long)n, j); }
        x <<= 1; if (x >= M) x -= M;
    }
    fprintf(stderr, "base %d window %d n in [%llu, %llu): window survivors %llu\n", b, k, (unsigned long long)n0, (unsigned long long)n1, (unsigned long long)surv);
    return 0;
}
