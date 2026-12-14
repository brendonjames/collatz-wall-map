/* Build 308: multi-bit #406 scanner.  Finds all X = 2^i + 2^j (i < j <= N) or 2^i + 2^j + 2^k (i < j < k <= N)
 * whose base-b digits (b = 3 or 5) are all in {0,1}, through a 3-stage filter on the LOW digits:
 *   stage 1: lookup table ok1[X mod b^e1]  (e1 = 16 for b = 3: 43 MB; e1 = 11 for b = 5: 49 MB)
 *   stage 2: X mod b^e2 in uint64 (b^e2 * 3 < 2^64)
 *   stage 3: X mod b^e3 in unsigned __int128 (b^e3 * 3 < 2^128)
 * Survivors of stage 3 are printed and then verified EXACTLY (full big-integer base-b expansion) in Python.
 * The filter is one-sided: a true solution always survives (its low digits are {0,1} at every stage).
 * usage: multibit406 b w N      (w = 2 or 3 bits; also w = 1 for the plain #406 sanity check) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef unsigned __int128 u128;
static int ok_digits128(u128 x, int b, int e) { for (int t = 0; t < e; t++) { if (x % b > 1) return 0; x /= b; } return 1; }
int main(int argc, char **argv) {
    int b = atoi(argv[1]), w = atoi(argv[2]); int N = atoi(argv[3]);
    int e1 = b == 3 ? 16 : 11, e2 = b == 3 ? 39 : 26, e3 = b == 3 ? 79 : 54;
    uint32_t M1 = 1; for (int t = 0; t < e1; t++) M1 *= b;
    uint64_t M2 = 1; for (int t = 0; t < e2; t++) M2 *= b;
    u128 M3 = 1; for (int t = 0; t < e3; t++) M3 *= b;
    uint8_t *ok = calloc(M1, 1);
    /* enumerate {0,1}-digit residues mod b^e1 */
    for (uint32_t s = 0; s < (1u << e1); s++) { uint32_t v = 0, pw = 1; for (int t = 0; t < e1; t++) { if (s >> t & 1) v += pw; pw *= b; } ok[v] = 1; }
    uint32_t *r1 = malloc(4 * (N + 1)); uint64_t *r2 = malloc(8 * (N + 1)); u128 *r3 = malloc(16 * (N + 1));
    r1[0] = 1; r2[0] = 1; r3[0] = 1;
    for (int i = 1; i <= N; i++) { r1[i] = (uint32_t)((2ull * r1[i - 1]) % M1); r2[i] = (2 * r2[i - 1]) % M2; r3[i] = (2 * r3[i - 1]) % M3; }
    clock_t c0 = clock(); long long s1 = 0, s2 = 0, s3 = 0;
    if (w == 1) {
        for (int i = 0; i <= N; i++) if (ok[r1[i]]) { s1++; if (ok_digits128(r2[i], b, e2)) { s2++; if (ok_digits128(r3[i], b, e3)) { s3++; printf("S %d\n", i); } } }
    } else if (w == 2) {
        for (int j = 1; j <= N; j++) {
            uint32_t rj = r1[j];
            for (int i = 0; i < j; i++) {
                uint32_t v = r1[i] + rj; if (v >= M1) v -= M1;
                if (!ok[v]) continue;
                s1++;
                uint64_t v2 = r2[i] + r2[j]; if (v2 >= M2) v2 -= M2;
                if (!ok_digits128(v2, b, e2)) continue;
                s2++;
                u128 v3 = r3[i] + r3[j]; if (v3 >= M3) v3 -= M3;
                if (!ok_digits128(v3, b, e3)) continue;
                s3++; printf("S %d %d\n", i, j);
            }
        }
    } else {
        for (int k = 2; k <= N; k++) for (int j = 1; j < k; j++) {
            uint32_t rjk = r1[j] + r1[k]; if (rjk >= M1) rjk -= M1;
            for (int i = 0; i < j; i++) {
                uint32_t v = r1[i] + rjk; if (v >= M1) v -= M1;
                if (!ok[v]) continue;
                s1++;
                uint64_t v2 = (r2[i] + r2[j]) % M2; v2 = (v2 + r2[k]) % M2;
                if (!ok_digits128(v2, b, e2)) continue;
                s2++;
                u128 v3 = (r3[i] + r3[j]) % M3; v3 = (v3 + r3[k]) % M3;
                if (!ok_digits128(v3, b, e3)) continue;
                s3++; printf("S %d %d %d\n", i, j, k);
            }
        }
    }
    printf("DONE b=%d w=%d N=%d stage1=%lld stage2=%lld stage3=%lld cpu=%.2fs\n", b, w, N, s1, s2, s3, (double)(clock() - c0) / CLOCKS_PER_SEC);
    return 0;
}
