/* Build 383 E1 (relays): exact N_n(q^B) for the 9/8 relay (q=8, p=9, allowed {3,7}) and the
   5/4 B5 relay (q=4, p=5, allowed {1,3}), every tape length B in [BMIN, BMAX] in one DFS.
   A tape is m in [0, q^B); the transducer (350): tank C, pump P = p^t mod q-inverse; for each
   allowed output digit d the input digit b = (d - C) P^{-1} mod q is forced, v = C + P b,
   C' = (p v + e[d]) / q. At depth B the tank is T^B(m) and m's own orbit continues with blank
   tape: ringdown z -> (p z + e[z mod q]) / q while z mod q is allowed. N_{B+R'}(q^B) counts the
   tapes with ringdown >= R'. m = 0 is never legal (0 is not an allowed digit), m = q^B dies at
   step 1, so N_n(q^B) = #{tapes legal for n digits}. Exact in unsigned __int128 (guard).
   usage: relaydisc383 which(9|5) BMIN BMAX nthreads        output: "H B R count" lines (R = ringdown) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int Q, PP, E[8], ALW[8], BMIN, BMAX;
#define RH 64
static unsigned long long H[80][RH]; static unsigned long long OVF[80];
static u128 LIM;
static int ring(u128 z, int *ovf) {
    int r = 0;
    while (ALW[(int)(z % Q)] && r < RH - 1) {
        if (z > LIM) { *ovf = 1; return r; }
        z = (PP * z + E[(int)(z % Q)]) / Q; r++;
    }
    return r;
}
static int inv_mod(int a, int m) { for (int x = 1; x < m; x++) if ((a * x) % m == 1) return x; return -1; }
/* exact version: keep the true pump p^t as u128 */
static void dfs2(int t, u128 C, u128 P, unsigned long long (*h)[RH], unsigned long long *ov) {
    if (t >= BMIN) { int o = 0; int R = ring(C, &o); if (o) ov[t]++; else h[t][R]++; }
    if (t == BMAX) return;
    int Pinv = inv_mod((int)(P % Q), Q);
    for (int d = 0; d < Q; d++) {
        if (!ALW[d]) continue;
        int c = (int)(C % Q);
        int b = ((((d - c) % Q) + Q) % Q * Pinv) % Q;
        u128 v = C + P * (u128)b;
        u128 C2 = (PP * v + E[d]) / Q;
        dfs2(t + 1, C2, P * PP, h, ov);
    }
}
int main(int argc, char **argv) {
    int which = atoi(argv[1]); BMIN = atoi(argv[2]); BMAX = atoi(argv[3]); int nth = atoi(argv[4]);
    memset(ALW, 0, sizeof ALW);
    if (which == 9) { /* 347's relay: canonical e(r) = (-9r) mod 8, then e(3) = 5, e(7) = 9 */
        Q = 8; PP = 9; for (int r = 0; r < 8; r++) E[r] = (8 - r) % 8; E[3] = 5; E[7] = 9; ALW[3] = ALW[7] = 1; }
    else { /* 347's 5/4 ring: canonical e(r) = (-5r) mod 4 = 0, 3, 2, 1 */
        Q = 4; PP = 5; E[0] = 0; E[1] = 3; E[2] = 2; E[3] = 1; ALW[1] = ALW[3] = 1; }
    LIM = ((u128)1) << 120;
    /* sanity: (p r + e[r]) % q == 0 */
    for (int r = 0; r < Q; r++) if ((PP * r + E[r]) % Q != 0) { fprintf(stderr, "bad e[%d]=%d\n", r, E[r]); return 1; }
    /* split at depth F: enumerate frontier serially, then parallel */
    int F = BMAX < 8 ? BMAX : 8; if (F > BMIN) F = BMIN;
    typedef struct { u128 C, P; } st; st *fr = malloc(sizeof(st) * (1u << F)); int nf;
    /* BFS to depth F */
    st *cur = malloc(sizeof(st) * (1u << F)); st *nxt = malloc(sizeof(st) * (1u << F)); int nc = 1; cur[0].C = 0; cur[0].P = 1;
    for (int t = 0; t < F; t++) {
        int nn = 0;
        for (int i = 0; i < nc; i++) {
            u128 C = cur[i].C, P = cur[i].P; int Pinv = inv_mod((int)(P % Q), Q);
            for (int d = 0; d < Q; d++) if (ALW[d]) {
                int c = (int)(C % Q); int b = ((((d - c) % Q) + Q) % Q * Pinv) % Q;
                u128 v = C + P * (u128)b; nxt[nn].C = (PP * v + E[d]) / Q; nxt[nn].P = P * PP; nn++;
            }
        }
        st *tmp = cur; cur = nxt; nxt = tmp; nc = nn;
    }
    nf = nc; memcpy(fr, cur, sizeof(st) * nf);
    omp_set_num_threads(nth);
    #pragma omp parallel
    {
        unsigned long long (*h)[RH] = calloc(80, sizeof *h); unsigned long long *ov = calloc(80, sizeof *ov);
        #pragma omp for schedule(dynamic, 1)
        for (int i = 0; i < nf; i++) dfs2(F, fr[i].C, fr[i].P, h, ov);
        #pragma omp critical
        { for (int t = 0; t < 80; t++) { OVF[t] += ov[t]; for (int r = 0; r < RH; r++) H[t][r] += h[t][r]; } }
        free(h); free(ov);
    }
    for (int B = BMIN; B <= BMAX; B++) {
        printf("H %d ovf %llu", B, OVF[B]);
        for (int r = 0; r < RH; r++) if (H[B][r]) printf(" %d:%llu", r, H[B][r]);
        printf("\n");
    }
    return 0;
}
