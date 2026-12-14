/* Build 381: state-branching census of the m x+1 pure cone (m^{U_t} >= 2^t) with a finite tape.
   Active phase (t < B): tank C, pump m^U, input bit b; choose the parity d, then b = (d - C) mod 2, v = C + m^U b,
   C' = d ? (m v + 1)/2 : v/2  (Build 350's transducer, PROVED there).  Only cone-surviving prefixes are expanded.
   A node at depth B whose last input bit is 1 is a B-bit seed x0; its ringdown is the plain orbit of the tank (blank tape):
   R = number of further steps that stay in the cone.  Exact integer thresholds umin[t] come from umin381.py.
   usage: cone381 m BMIN BMAX nthreads umin_file cap
   output per B: seeds, R_max, champion, its U_B, mean R, capped/overflow counts; per (B, U_B): count, sum R, max R;
          per B: top-50 (x0, R, U_B) and the R histogram. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define BM 40
#define TOPK 50
#define RH 4096
static int M, BMIN, BMAX, CAP; static int umin[8192];
typedef struct { unsigned long long seeds, sumR, capped, ovf; int Rmax; unsigned long long champ; int champU;
                 unsigned long long cntU[BM + 1], sumRU[BM + 1]; int maxRU[BM + 1];
                 int ntop; unsigned long long tx[TOPK]; int tR[TOPK], tU[TOPK]; unsigned long long hR[RH]; } bst;
typedef struct { bst b[BM + 1]; } acc_t;
static void topadd(bst *s, unsigned long long x0, int R, int U) {
    if (s->ntop < TOPK) { s->tx[s->ntop] = x0; s->tR[s->ntop] = R; s->tU[s->ntop] = U; s->ntop++; return; }
    int w = 0; for (int i = 1; i < TOPK; i++) if (s->tR[i] < s->tR[w] || (s->tR[i] == s->tR[w] && s->tx[i] > s->tx[w])) w = i;
    if (R > s->tR[w] || (R == s->tR[w] && x0 < s->tx[w])) { s->tx[w] = x0; s->tR[w] = R; s->tU[w] = U; }
}
static int ringdown(u128 z, int t, int U, int *ovf) {      /* returns R, or CAP if not finished */
    const u128 LIM = ((u128)1) << 122; int r = 0;
    while (r < CAP) {
        if (z > LIM) { *ovf = 1; return CAP; }
        int d = (int)(z & 1); z = d ? (M * z + 1) >> 1 : z >> 1; t++; U += d;
        if (U < umin[t]) return r;
        r++;
    }
    return CAP;
}
static void record(bst *s, unsigned long long x0, int R, int UB, int ovf) {
    if (R >= CAP) { if (ovf) s->ovf++; else s->capped++; return; }
    s->seeds++; s->sumR += R; s->hR[R < RH ? R : RH - 1]++;
    s->cntU[UB]++; s->sumRU[UB] += R; if (R > s->maxRU[UB]) s->maxRU[UB] = R;
    if (R > s->Rmax || (R == s->Rmax && x0 < s->champ)) { s->Rmax = R; s->champ = x0; s->champU = UB; }
    topadd(s, x0, R, UB);
}
static void dfs(acc_t *A, int t, u128 C, int U, u128 PU, unsigned long long x0) {
    if (t >= BMAX) return;
    for (int d = 0; d < 2; d++) {
        int b = (int)((d - (int)(C & 1)) & 1); u128 v = C + (b ? PU : 0);
        int U2 = U + d; if (U2 < umin[t + 1]) continue;
        u128 C2 = d ? (M * v + 1) >> 1 : v >> 1; u128 PU2 = d ? PU * M : PU;
        unsigned long long x2 = x0 | ((unsigned long long)b << t);
        int B = t + 1;
        if (b == 1 && B >= BMIN) { int ovf = 0; int R = ringdown(C2, B, U2, &ovf); record(&A->b[B], x2, R, U2, ovf); }
        dfs(A, t + 1, C2, U2, PU2, x2);
    }
}
typedef struct { int t, U; u128 C, PU; unsigned long long x0; } fr_t;
static fr_t *FR; static long nfr, cap;
static void collect(acc_t *A, int t, u128 C, int U, u128 PU, unsigned long long x0, int TOPD) {
    if (t == TOPD) { if (nfr == cap) { cap = cap ? 2 * cap : 4096; FR = realloc(FR, cap * sizeof(fr_t)); } FR[nfr++] = (fr_t){t, U, C, PU, x0}; return; }
    for (int d = 0; d < 2; d++) {
        int b = (int)((d - (int)(C & 1)) & 1); u128 v = C + (b ? PU : 0);
        int U2 = U + d; if (U2 < umin[t + 1]) continue;
        u128 C2 = d ? (M * v + 1) >> 1 : v >> 1; u128 PU2 = d ? PU * M : PU;
        unsigned long long x2 = x0 | ((unsigned long long)b << t);
        int B = t + 1;
        if (b == 1 && B >= BMIN) { int ovf = 0; int R = ringdown(C2, B, U2, &ovf); record(&A->b[B], x2, R, U2, ovf); }
        collect(A, t + 1, C2, U2, PU2, x2, TOPD);
    }
}
int main(int argc, char **argv) {
    M = atoi(argv[1]); BMIN = atoi(argv[2]); BMAX = atoi(argv[3]); int nth = atoi(argv[4]); CAP = atoi(argv[6]);
    FILE *f = fopen(argv[5], "r"); int n = 0; while (n < 8192 && fscanf(f, "%d", &umin[n]) == 1) n++; fclose(f);
    if (n < BMAX + CAP + 2) { fprintf(stderr, "umin table too short\n"); return 2; }
    omp_set_num_threads(nth);
    acc_t *A = calloc(nth + 1, sizeof(acc_t));
    int TOPD = BMAX > 18 ? 16 : BMAX;
    collect(&A[nth], 0, 0, 0, 1, 0, TOPD);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nfr; i++) dfs(&A[omp_get_thread_num()], FR[i].t, FR[i].C, FR[i].U, FR[i].PU, FR[i].x0);
    for (int B = BMIN; B <= BMAX; B++) {
        bst T; memset(&T, 0, sizeof T); T.Rmax = -1;
        for (int i = 0; i <= nth; i++) { bst *s = &A[i].b[B];
            T.seeds += s->seeds; T.sumR += s->sumR; T.capped += s->capped; T.ovf += s->ovf;
            if (s->Rmax > T.Rmax || (s->Rmax == T.Rmax && s->champ < T.champ)) { T.Rmax = s->Rmax; T.champ = s->champ; T.champU = s->champU; }
            for (int u = 0; u <= BM; u++) { T.cntU[u] += s->cntU[u]; T.sumRU[u] += s->sumRU[u]; if (s->maxRU[u] > T.maxRU[u]) T.maxRU[u] = s->maxRU[u]; }
            for (int j = 0; j < RH; j++) T.hR[j] += s->hR[j];
            for (int j = 0; j < s->ntop; j++) topadd(&T, s->tx[j], s->tR[j], s->tU[j]); }
        printf("B %d seeds %llu Rmax %d champion %llu champU %d meanR %.4f capped %llu ovf %llu\n", B, T.seeds, T.Rmax, T.champ, T.champU,
               T.seeds ? (double)T.sumR / T.seeds : 0.0, T.capped, T.ovf);
        printf("JOINT %d", B); for (int u = 0; u <= BM; u++) if (T.cntU[u]) printf(" %d:%llu:%llu:%d", u, T.cntU[u], T.sumRU[u], T.maxRU[u]); printf("\n");
        printf("TOP %d", B); for (int j = 0; j < T.ntop; j++) printf(" %llu:%d:%d", T.tx[j], T.tR[j], T.tU[j]); printf("\n");
        printf("HIST %d", B); for (int j = 0; j < RH; j++) if (T.hR[j]) printf(" %d:%llu", j, T.hR[j]); printf("\n");
        fflush(stdout);
    }
    return 0;
}
