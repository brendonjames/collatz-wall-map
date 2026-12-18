/* Build 437 E2 helper: exact law of R = Phi_0(T-1) for a fresh uniform parity word, queried at given headroom values.
   Prefix-rule cell (half-open): headroom H_n = min_{t<n} (3/2 - r_t(n)) (3/2)^{n-t}, stored as M_n = H_n 2^{n+1}:
     M_1 = 9 - 6 eps_0,  M_{n+1} = 3 (min(M_n, 3 2^n) - eps_n 2^{n+1});  alive at step n iff M_n > 0; T = first n with M_n <= 0.
   Phi_n 3^{n-1} = P_n:  P_1 = eps_0,  P_{n+1} = 3 P_n + eps_n 2^n.   R = Phi_{T-1} = P_{T-1} / 3^{T-2}.
   Query q: H_q = Mq / 2^{jq+1}.  Output: for each query, exact dyadic mass of leaves with R < H_q (strict), plus the alive mass
   left at depth NF (unresolved, a common additive error bar). Mass is accumulated as integer counts of 2^-NF units.
   usage: glue437 NF < queries ("Mq jq" lines)  */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128; typedef __int128 i128;
static int NF, Q; static long long *QM; static int *QJ; static double *QV; static u128 P3[90];
static u128 *CNT; static u128 ALIVE;  /* counts in units of 2^-NF */
static int lessRH(u128 P, int Tm1, int q) {   /* R = P/3^{Tm1-1} < Mq/2^{jq+1}  (Tm1 = T-1 >= 1) */
    return (u128)P * ((u128)1 << (QJ[q] + 1)) < (u128)QM[q] * P3[Tm1 - 1];
}
static void dfs(int n, i128 M, u128 P) {      /* state after n letters, alive (M > 0) */
    if (n == NF) { ALIVE += 1; return; }
    for (int e = 0; e < 2; e++) {
        i128 m2 = (n == 0) ? (i128)(9 - 6 * e) : 3 * ((M < (i128)3 << n ? M : (i128)3 << n) - (i128)e * ((i128)1 << (n + 1)));
        u128 P2 = (n == 0) ? (u128)e : 3 * P + (u128)e * ((u128)1 << n);
        if (m2 > 0) { dfs(n + 1, m2, P2); continue; }
        /* dies at T = n + 1; R = Phi_n = P / 3^{n-1}; weight 2^{-(n+1)} = 2^{NF-n-1} units */
        u128 wgt = (u128)1 << (NF - n - 1);
        int lo = 0, hi = Q;   /* queries sorted increasing: find first q with R < H_q */
        while (lo < hi) { int mid = (lo + hi) / 2; if (lessRH(P, n, mid)) hi = mid; else lo = mid + 1; }
        if (lo < Q) CNT[lo] += wgt;   /* R < H_q for all q >= lo; prefix-summed at output */
    }
}
static void pu(u128 x) { char b[50]; int i = 49; b[i] = 0; if (!x) b[--i] = '0'; while (x) { b[--i] = '0' + (int)(x % 10); x /= 10; } fputs(b + i, stdout); }
int main(int argc, char **argv) {
    NF = atoi(argv[1]); P3[0] = 1; for (int i = 1; i < 90; i++) P3[i] = 3 * P3[i - 1];
    QM = malloc(8 * 4096); QJ = malloc(4 * 4096); QV = malloc(8 * 4096);
    while (scanf("%lld %d", &QM[Q], &QJ[Q]) == 2) { QV[Q] = (double)QM[Q] / (double)((u128)1 << (QJ[Q] + 1)); Q++; }
    for (int i = 1; i < Q; i++) if (QV[i] <= QV[i - 1]) { fprintf(stderr, "queries must be strictly increasing\n"); return 3; }
    CNT = calloc(Q, sizeof(u128));
    dfs(0, 0, 0);
    u128 acc = 0;
    printf("NF %d unit 2^-%d alive_units ", NF, NF); pu(ALIVE); printf("\n");
    for (int q = 0; q < Q; q++) { acc += CNT[q]; printf("%lld %d ", QM[q], QJ[q]); pu(acc); printf("\n"); }
    return 0;
}
