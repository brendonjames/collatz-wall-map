/* Build 402 E1: exact affine carry-state census.
   T_p(x) = (p x + 1)/2 (x odd), x/2 (x even); for a prefix r < 2^t: T^t(r + 2^t u) = p^k u + c with k = #odd steps, c = T^t(r).
   U_p(t) = #distinct (k, c) over r < 2^t.  Computed by propagating the DISTINCT states only (merged parents have identical children):
   child b in {0, 1} of (k, c): x = c + b p^k; x even -> (k, x/2); x odd -> (k + 1, (p x + 1)/2).
   mode 'm' (minus): T(x) = (p x - 1)/2 on odd x (the C3 control 3x - 1).
   usage: affinemerge p T [m]   -> prints t U(t) and per-k counts at the last level */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
typedef struct { u128 c; int k; } St;
static int cmp(const void *a, const void *b) {
    const St *x = a, *y = b;
    if (x->k != y->k) return x->k < y->k ? -1 : 1;
    if (x->c != y->c) return x->c < y->c ? -1 : 1;
    return 0;
}
int main(int argc, char **argv) {
    int p = atoi(argv[1]), T = atoi(argv[2]); int minus = argc > 3 && argv[3][0] == 'm';
    u128 pk[200]; pk[0] = 1; for (int i = 1; i < 200; i++) pk[i] = pk[i - 1] * (u128)p;
    size_t n = 1, cap = 1; St *S = malloc(sizeof(St)); S[0].c = 0; S[0].k = 0;
    u128 LIM = ((u128)1) << 124;
    for (int t = 1; t <= T; t++) {
        St *N = malloc(sizeof(St) * 2 * n); size_t m = 0;
        for (size_t i = 0; i < n; i++) {
            for (int b = 0; b < 2; b++) {
                u128 x = S[i].c + (b ? pk[S[i].k] : 0);
                if ((x & 1) == 0) { N[m].k = S[i].k; N[m].c = x >> 1; }
                else { if (x > LIM / p) { fprintf(stderr, "overflow\n"); return 1; } N[m].k = S[i].k + 1; N[m].c = minus ? (p * x - 1) >> 1 : (p * x + 1) >> 1; }
                m++;
            }
        }
        free(S);
        qsort(N, m, sizeof(St), cmp);
        size_t u = 0;
        for (size_t i = 0; i < m; i++) if (u == 0 || cmp(&N[i], &N[u - 1]) != 0) N[u++] = N[i];
        S = realloc(N, sizeof(St) * (u ? u : 1)); n = u;
        printf("t %d U %zu frac %.6f\n", t, n, (double)n / (double)((u128)1 << t));
        fflush(stdout);
    }
    /* per-k counts at the last level */
    printf("perk");
    int k = -1; size_t c = 0;
    for (size_t i = 0; i <= n; i++) {
        if (i == n || S[i].k != k) { if (k >= 0) printf(" %d:%zu", k, c); if (i == n) break; k = S[i].k; c = 0; }
        c++;
    }
    printf("\n");
    return 0;
}
