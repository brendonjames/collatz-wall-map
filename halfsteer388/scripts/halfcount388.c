/* Build 388 P0.1: exact class counts on the half-open 3/2 half tube residue tree over odd cores.
   Node (r, m): r odd, r < 2^m, the first m skew digits of r are legal.  State carried: z = k_m(r) (the integer r's own
   transducer value after m steps) and the cell top B (cell = [0, B/D) with D = 2^(m+1); the bottom A is always 0 in the
   half-open tube).  Children r + b 2^m (b = 0 free, b = 1 paid, weight +1): k = z + b 3^m, eps = k mod 2.
   Step at depth m (D = 2^(m+1)): eps = 0 always legal, B' = min(3B, D); eps = 1 legal iff 3B > D, B' = min(3B - D, D).
   Class of a node: 0 = digit 1 legal (both children live), 1 = digit 1 forbidden and z even (free child is the lone
   legal child), 2 = digit 1 forbidden and z odd (paid child is the lone legal child; the integer r itself dies here).
   Output: N m w class count for m = 1..M, all exact (unsigned 64-bit), u128 state (fits to m = 70).
   usage: halfcount388 M [splitdepth] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define MM 72
static int M;
static u128 P3[MM + 2];
typedef struct { u128 z, B; int m, w; } node;
static unsigned long long G[MM + 2][MM + 2][3];

static void dfs(node root, unsigned long long (*C)[MM + 2][3]) {
    node *stk = malloc(sizeof(node) * (2 * MM + 8)); int sp = 0; stk[sp++] = root;
    while (sp) {
        node x = stk[--sp];
        int m = x.m; u128 D = (u128)1 << (m + 1);
        int one = (3 * x.B > D);
        int cls = one ? 0 : ((x.z & 1) ? 2 : 1);
        C[m][x.w][cls]++;
        if (m == M) continue;
        for (int b = 0; b < 2; b++) {
            u128 k = x.z + (b ? P3[m] : 0); int e = (int)(k & 1);
            if (e && !one) continue;
            u128 B2 = 3 * x.B - (e ? D : 0); if (B2 > D) B2 = D;
            node y; y.z = (3 * k + e) / 2; y.B = B2; y.m = m + 1; y.w = x.w + b;
            stk[sp++] = y;
        }
    }
    free(stk);
}

int main(int argc, char **argv) {
    M = atoi(argv[1]); int S = argc > 2 ? atoi(argv[2]) : 18; if (S > M) S = M;
    P3[0] = 1; for (int i = 1; i <= MM; i++) P3[i] = P3[i - 1] * 3;
    /* root: r = 1 at m = 1: k0 = 1, eps = 1, legal (3*1 > 2), B' = 1, z = 2 */
    node r0 = { 2, 1, 1, 1 };
    /* breadth-first to depth S to make tasks */
    int cap = 1 << 22; node *Q = malloc(sizeof(node) * cap), *Q2 = malloc(sizeof(node) * cap); int nq = 1; Q[0] = r0;
    memset(G, 0, sizeof G);
    for (int d = 1; d < S; d++) {
        int n2 = 0;
        for (int i = 0; i < nq; i++) {
            node x = Q[i]; int m = x.m; u128 D = (u128)1 << (m + 1); int one = (3 * x.B > D);
            G[m][x.w][one ? 0 : ((x.z & 1) ? 2 : 1)]++;
            for (int b = 0; b < 2; b++) {
                u128 k = x.z + (b ? P3[m] : 0); int e = (int)(k & 1);
                if (e && !one) continue;
                u128 B2 = 3 * x.B - (e ? D : 0); if (B2 > D) B2 = D;
                node y = { (3 * k + e) / 2, B2, m + 1, x.w + b }; Q2[n2++] = y;
            }
        }
        node *t = Q; Q = Q2; Q2 = t; nq = n2;
    }
    #pragma omp parallel
    {
        unsigned long long (*C)[MM + 2][3] = calloc(MM + 2, sizeof(*C));
        #pragma omp for schedule(dynamic, 1)
        for (int i = 0; i < nq; i++) dfs(Q[i], C);
        #pragma omp critical
        for (int a = 0; a <= MM; a++) for (int b = 0; b <= MM; b++) for (int c = 0; c < 3; c++) G[a][b][c] += C[a][b][c];
        free(C);
    }
    for (int m = 1; m <= M; m++) for (int w = 0; w <= m; w++)
        if (G[m][w][0] | G[m][w][1] | G[m][w][2]) printf("N %d %d %llu %llu %llu\n", m, w, G[m][w][0], G[m][w][1], G[m][w][2]);
    return 0;
}
