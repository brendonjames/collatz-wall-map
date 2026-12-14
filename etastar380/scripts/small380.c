/* Build 380: every cell k0 in [K0, K1): exact cell depth T_cell (Build 334 interval engine, half-open) and exact T*(k0)
   (first t with tail tau_t = sum_s eps_{t+s}(2/3)^s >= 3/2) by the windowed integer bracket (W = 60, no floating point):
     R = sum_{s<W} eps_{t+s} 2^s 3^{W-1-s};  dead if 2R >= 3^W;  alive if 2R + 2^{W+1} <= 3^W;  otherwise -> FALLBACK (Python, exact).
   Prints: T* histogram, T_cell histogram, gap (T_cell - T*) histogram, joint table, violations of T* <= T_cell - 2,
   champion (max T*, least k0) per decade, every fallback k0.  usage: small380 K0 K1 nthreads */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define NW 200
#define W 60
#define TM 200
static u128 P3W, P2W1;
typedef struct { unsigned long long hs[TM], hc[TM], hg[TM], joint[64][64]; long long viol, fb; int dmax[20]; long long dchamp[20]; } acc_t;
static int tcell_of(long long k0, uint8_t *e, int *nout) {      /* interval engine; also fills parity word e[0..n) */
    u128 k = k0, A = 0, B = 1; int t = 0;
    while (1) {
        u128 D = (u128)1 << (t + 1); int eps = (int)(k & 1); e[t] = eps;
        u128 A2 = 3 * A, B2 = 3 * B, eD = eps ? D : 0;
        A2 = A2 > eD ? A2 - eD : 0; B2 = B2 > eD ? B2 - eD : 0; if (B2 > D) B2 = D;
        int dead = (A2 >= B2) || (eps == 1 && 3 * B < D);
        k = (3 * k + eps) / 2; t++;
        if (dead) break;
        A = A2; B = B2;  /* D doubles implicitly: values are over D = 2^(t+1) */
        if (t > 120) { *nout = -1; return -1; }
    }
    /* extend the parity word for the lookahead */
    int n = t; while (n < t + W + 2 && n < NW) { int eps = (int)(k & 1); e[n++] = eps; k = (3 * k + eps) / 2; }
    *nout = n; return t;
}
int main(int argc, char **argv) {
    long long K0 = atoll(argv[1]), K1 = atoll(argv[2]); int nth = atoi(argv[3]);
    P3W = 1; for (int i = 0; i < W; i++) P3W *= 3; P2W1 = (u128)1 << (W + 1);
    acc_t *AC = calloc(nth, sizeof(acc_t)); omp_set_num_threads(nth);
    #pragma omp parallel
    {
        acc_t *a = &AC[omp_get_thread_num()]; uint8_t e[NW];
        #pragma omp for schedule(dynamic, 4096)
        for (long long k0 = K0; k0 < K1; k0++) {
            int n; int tc = tcell_of(k0, e, &n);
            if (tc < 0) { a->fb++;
                #pragma omp critical
                printf("FALLBACK %lld cell\n", k0);
                continue; }
            int ts = -1;
            for (int t = 0; t + W <= n; t++) {
                /* exact window sum R = sum_{s<W} e[t+s] 2^s 3^{W-1-s} */
                u128 R = 0; u128 p3 = 1, p2 = (u128)1 << (W - 1);
                for (int s = W - 1; s >= 0; s--) { if (e[t + s]) R += p3 * p2; p3 *= 3; p2 >>= 1; }
                if (2 * R >= P3W) { ts = t; break; }
                if (2 * R + P2W1 <= P3W) continue;
                ts = -2; break;   /* undecided */
            }
            if (ts < 0) { a->fb++;
                #pragma omp critical
                printf("FALLBACK %lld tstar\n", k0);
                continue; }
            if (ts > tc - 2) a->viol++;
            a->hs[ts]++; a->hc[tc]++; a->hg[tc - ts]++;
            if (ts < 64 && tc < 64) a->joint[ts][tc]++;
            int d = 0; for (long long x = k0; x >= 10; x /= 10) d++;
            if (ts > a->dmax[d] || (ts == a->dmax[d] && (a->dchamp[d] == 0 || k0 < a->dchamp[d]))) { a->dmax[d] = ts; a->dchamp[d] = k0; }
        }
    }
    acc_t T; memset(&T, 0, sizeof T);
    for (int i = 0; i < nth; i++) { acc_t *a = &AC[i]; T.viol += a->viol; T.fb += a->fb;
        for (int j = 0; j < TM; j++) { T.hs[j] += a->hs[j]; T.hc[j] += a->hc[j]; T.hg[j] += a->hg[j]; }
        for (int x = 0; x < 64; x++) for (int y = 0; y < 64; y++) T.joint[x][y] += a->joint[x][y];
        for (int d = 0; d < 20; d++) if (a->dmax[d] > T.dmax[d] || (a->dmax[d] == T.dmax[d] && a->dchamp[d] && (T.dchamp[d] == 0 || a->dchamp[d] < T.dchamp[d]))) { T.dmax[d] = a->dmax[d]; T.dchamp[d] = a->dchamp[d]; } }
    printf("range %lld %lld violations(T* > T_cell-2) %lld fallbacks %lld\n", K0, K1, T.viol, T.fb);
    printf("hist_tstar"); for (int j = 0; j < TM; j++) if (T.hs[j]) printf(" %d:%llu", j, T.hs[j]); printf("\n");
    printf("hist_tcell"); for (int j = 0; j < TM; j++) if (T.hc[j]) printf(" %d:%llu", j, T.hc[j]); printf("\n");
    printf("hist_gap"); for (int j = 0; j < TM; j++) if (T.hg[j]) printf(" %d:%llu", j, T.hg[j]); printf("\n");
    for (int d = 0; d < 20; d++) if (T.dchamp[d]) printf("decade %d: T*_max %d champion %lld\n", d + 1, T.dmax[d], T.dchamp[d]);
    printf("joint"); for (int x = 0; x < 64; x++) for (int y = 0; y < 64; y++) if (T.joint[x][y]) printf(" %d,%d:%llu", x, y, T.joint[x][y]); printf("\n");
    return 0;
}
