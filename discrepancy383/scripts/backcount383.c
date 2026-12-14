/* Build 383 P0: 351's backward count of half-tube words, S(n) for n <= NMAX.
   Build words from the end: N_1 = d; N_k = d 3^(k-1) + 2 N_(k-1); the tail starting at the new
   front letter is N_k / 3^(k-1) and must stay < 3/2, i.e. 2 N_k < 3^k. Every suffix of a legal word
   is legal, so a depth-first walk that prunes at the first failure visits exactly the legal words.
   usage: backcount383 NMAX     output: "S n count" */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static u64 P3[64]; static u64 S[64]; static int NMAX;
static void dfs(int k, u64 Nk) {           /* word of length k is legal, value N_k */
    S[k]++;
    if (k == NMAX) return;
    for (int dd = 0; dd < 2; dd++) {
        u64 N2 = (u64)dd * P3[k] + 2 * Nk;    /* length k+1: d 3^k + 2 N_k */
        if (2 * N2 < P3[k + 1]) dfs(k + 1, N2);
    }
}
int main(int argc, char **argv) {
    NMAX = atoi(argv[1]); P3[0] = 1; for (int i = 1; i < 41; i++) P3[i] = P3[i - 1] * 3;
    dfs(0, 0);
    for (int n = 1; n <= NMAX; n++) printf("S %d %llu\n", n, S[n]);
    return 0;
}
