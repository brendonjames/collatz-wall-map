/* Build 332: binge-exit weight census on the weight-capped relay tree T_{<=K}.
   A node W (depth m >= 1) is TERMINAL when its least residue X = r_W stops after exactly m long steps, i.e. the image
   z_m = y_m(X) is not a long-step residue (B_{3,2}: z mod 8 not in {3,7}; B_5: z even).  For each terminal node:
     B_{3,2}: if y_m = 1 mod 4 take the short step (3y+1)/4, then halve down to odd; if y_m even halve down to odd.
     B_5    : y_m is even; halve down to odd.
   y_next = that odd value;  w_in = S2(X) (sum of digit weights), w_exit = S2(y_m), w_out = S2(y_next), dw = w_out - w_in.
   Tables by binge depth m: count, min dw, mean w_out/w_in, count with dw <= 0, deepest m with dw <= 0 (+ its digits).
   usage: exitweight332 MACHINE(0 = B32, 1 = B5) K [D0] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define NL 8
#define MC 150
typedef struct { uint64_t l[NL]; } big;
static int MAC, K, BITS, BASE, P, D0; static volatile int CAPHIT = 0;
static big PW[MC + 2];
typedef struct { unsigned long long cnt[MC], neg[MC], dwh[MC][200]; double rat[MC]; int mindw[MC]; int deepneg, deepdig[MC], deepw, deepdw; unsigned long long nodes; } st_t;
static st_t ST[64];
static void mul_small(big *d, const big *a, uint64_t m, uint64_t add) { unsigned __int128 c = add; for (int i = 0; i < NL; i++) { c += (unsigned __int128)a->l[i] * m; d->l[i] = (uint64_t)c; c >>= 64; } if (c) { fprintf(stderr, "ovf\n"); exit(2); } }
static void add_big(big *a, const big *b) { unsigned __int128 c = 0; for (int i = 0; i < NL; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; } }
static void shr(big *a, int s) { while (s >= 64) { for (int i = 0; i < NL - 1; i++) a->l[i] = a->l[i + 1]; a->l[NL - 1] = 0; s -= 64; } if (s) { for (int i = 0; i < NL - 1; i++) a->l[i] = (a->l[i] >> s) | (a->l[i + 1] << (64 - s)); a->l[NL - 1] >>= s; } }
static int pc(const big *a) { int s = 0; for (int i = 0; i < NL; i++) s += __builtin_popcountll(a->l[i]); return s; }
static int iszero(const big *a) { for (int i = 0; i < NL; i++) if (a->l[i]) return 0; return 1; }
static int ctz(const big *a) { for (int i = 0; i < NL; i++) if (a->l[i]) return 64 * i + __builtin_ctzll(a->l[i]); return -1; }
static void terminal(st_t *S, int m, const big *z, int w, const int *dig) {
    big y = *z;
    if (iszero(&y)) return;
    if (MAC == 0 && (y.l[0] & 1)) { big t; mul_small(&t, &y, 3, 1); shr(&t, 2); y = t; }   /* y = 1 mod 4: short step */
    int s = ctz(&y); shr(&y, s);
    int wo = pc(&y), dw = wo - w;
    S->cnt[m]++; S->rat[m] += (double)wo / w; S->dwh[m][dw + 100]++;
    if (dw < S->mindw[m]) S->mindw[m] = dw;
    if (dw <= 0) { S->neg[m]++; if (m > S->deepneg || (m == S->deepneg && dw < S->deepdw)) { S->deepneg = m; S->deepw = w; S->deepdw = dw; memcpy(S->deepdig, dig, sizeof(int) * m); } }
}
static void dfs(st_t *S, int m, const big *z, int w, int *dig) {
    S->nodes++;
    int lo = (int)(z->l[0] & (BASE - 1));
    int isterm = MAC == 0 ? !(lo == 3 || lo == 7) : !(lo & 1);
    if (m >= 1 && isterm) terminal(S, m, z, w, dig);
    if (m >= MC - 1) { CAPHIT = 1; return; }
    for (int lp = 0; lp < 2; lp++) {
        int tgt = MAC == 0 ? (lp ? 7 : 3) : (lp ? 1 : 3), e = MAC == 0 ? (lp ? 9 : 5) : (lp ? 3 : 1);
        int b = ((tgt - lo) % BASE + BASE) % BASE;       /* P^m = 1 mod BASE for P = 9 (BASE 8) and P = 5 (BASE 4) */
        int w2 = w + __builtin_popcount(b); if (w2 > K) continue;
        big t = *z; if (b) { big q; mul_small(&q, &PW[m], b, 0); add_big(&t, &q); }
        big u; mul_small(&u, &t, P, e);
        if (u.l[0] & (BASE - 1)) { fprintf(stderr, "nondiv\n"); exit(3); }
        shr(&u, BITS); dig[m] = b; dfs(S, m + 1, &u, w2, dig);
    }
}
typedef struct { int m, w; big z; int dig[64]; } fr_t;
static fr_t *FR; static long nfr, cap;
static void collect(int m, const big *z, int w, int *dig) {
    if (m == D0) { if (nfr == cap) { cap = cap ? 2 * cap : 1024; FR = realloc(FR, cap * sizeof(fr_t)); } FR[nfr].m = m; FR[nfr].w = w; FR[nfr].z = *z; memcpy(FR[nfr].dig, dig, sizeof(int) * m); nfr++; return; }
    st_t *S = &ST[0]; S->nodes++;
    int lo = (int)(z->l[0] & (BASE - 1)); int isterm = MAC == 0 ? !(lo == 3 || lo == 7) : !(lo & 1);
    if (m >= 1 && isterm) terminal(S, m, z, w, dig);
    for (int lp = 0; lp < 2; lp++) {
        int tgt = MAC == 0 ? (lp ? 7 : 3) : (lp ? 1 : 3), e = MAC == 0 ? (lp ? 9 : 5) : (lp ? 3 : 1);
        int b = ((tgt - lo) % BASE + BASE) % BASE; int w2 = w + __builtin_popcount(b); if (w2 > K) continue;
        big t = *z; if (b) { big q; mul_small(&q, &PW[m], b, 0); add_big(&t, &q); }
        big u; mul_small(&u, &t, P, e); shr(&u, BITS); dig[m] = b; collect(m + 1, &u, w2, dig);
    }
}
int main(int argc, char **argv) {
    MAC = atoi(argv[1]); K = atoi(argv[2]); D0 = argc > 3 ? atoi(argv[3]) : 12;
    BITS = MAC == 0 ? 3 : 2; BASE = 1 << BITS; P = MAC == 0 ? 9 : 5;
    memset(&PW[0], 0, sizeof(big)); PW[0].l[0] = 1; for (int i = 1; i <= MC; i++) mul_small(&PW[i], &PW[i - 1], P, 0);
    for (int t = 0; t < 64; t++) { memset(&ST[t], 0, sizeof(st_t)); for (int m = 0; m < MC; m++) ST[t].mindw[m] = 1 << 20; ST[t].deepneg = -1; }
    big z; memset(&z, 0, sizeof z); int dig[MC];
    collect(0, &z, 0, dig);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nfr; i++) { int d2[MC]; memcpy(d2, FR[i].dig, sizeof(int) * FR[i].m); dfs(&ST[omp_get_thread_num()], FR[i].m, &FR[i].z, FR[i].w, d2); }
    st_t A; memset(&A, 0, sizeof A); for (int m = 0; m < MC; m++) A.mindw[m] = 1 << 20; A.deepneg = -1;
    for (int t = 0; t < 64; t++) { st_t *S = &ST[t]; A.nodes += S->nodes;
        for (int m = 0; m < MC; m++) { A.cnt[m] += S->cnt[m]; A.neg[m] += S->neg[m]; A.rat[m] += S->rat[m]; if (S->mindw[m] < A.mindw[m]) A.mindw[m] = S->mindw[m]; for (int k = 0; k < 200; k++) A.dwh[m][k] += S->dwh[m][k]; }
        if (S->deepneg > A.deepneg || (S->deepneg == A.deepneg && S->deepdw < A.deepdw)) { A.deepneg = S->deepneg; A.deepw = S->deepw; A.deepdw = S->deepdw; memcpy(A.deepdig, S->deepdig, sizeof(int) * S->deepneg); } }
    printf("MACHINE %s K %d nodes %llu (root included)\n", MAC ? "B5" : "B32", K, A.nodes);
    printf("%4s %12s %7s %10s %12s\n", "m", "terminal", "min_dw", "mean_ratio", "dw<=0");
    unsigned long long hist[200] = {0};
    for (int m = 1; m < MC; m++) if (A.cnt[m]) { printf("%4d %12llu %7d %10.4f %12llu\n", m, A.cnt[m], A.mindw[m], A.rat[m] / A.cnt[m], A.neg[m]); for (int k = 0; k < 200; k++) hist[k] += A.dwh[m][k]; }
    printf("dw histogram (all depths):"); for (int k = 0; k < 200; k++) if (hist[k]) printf(" %d:%llu", k - 100, hist[k]); printf("\n");
    printf("deepest dw<=0 binge: m %d w_in %d dw %d digits", A.deepneg, A.deepw, A.deepdw); for (int i = 0; i < A.deepneg; i++) printf(" %d", A.deepdig[i]); printf("\n");
    printf("depth cap MC=%d hit: %s\n", MC, CAPHIT ? "YES (census incomplete)" : "no");
    return 0;
}
