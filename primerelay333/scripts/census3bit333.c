/* P0.2 filter: all 0 <= i < j < k <= N, is (2^i + 2^j + 2^k) mod 3^39 a ternary string with digits in {0,1} and <= 2 ones?
   Prints survivors "C i j k"; census333.py / confirm333.py confirms each one exactly with big integers. No pin is used. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    int N = atoi(argv[1]); const uint64_t M = 4052555153018976267ULL; /* 3^39 */
    uint64_t *P = malloc(sizeof(uint64_t) * (N + 1)); P[0] = 1 % M;
    for (int e = 1; e <= N; e++) { unsigned __int128 t = (unsigned __int128)P[e - 1] * 2; P[e] = (uint64_t)(t % M); }
    long long surv = 0;
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:surv)
    for (int i = 0; i < N - 1; i++)
        for (int j = i + 1; j < N; j++) {
            uint64_t ab = P[i] + P[j]; if (ab >= M) ab -= M;
            for (int k = j + 1; k <= N; k++) {
                uint64_t x = ab + P[k]; if (x >= M) x -= M;
                int ones = 0, ok = 1;
                for (int d = 0; d < 39; d++) { uint64_t r = x % 3; if (r == 2) { ok = 0; break; } if (r == 1 && ++ones > 2) { ok = 0; break; } x /= 3; }
                if (ok) { surv++;
                    #pragma omp critical
                    printf("C %d %d %d\n", i, j, k); }
            }
        }
    fprintf(stderr, "N %d survivors %lld\n", N, surv);
    return 0;
}
