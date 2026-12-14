/* Build 319 control: macrotreeB5.c = macrotree319.c rewired for B5: y=3 mod 4 -> (5y+1)/4 (letter L), y=1 mod 4 -> (5y+3)/4 (letter l); seed X = sum b_m 4^m.
   Original header: macrotree319.c = Build 293's smintree293.c (weight-capped octal tree T_{<=K} of B_{3,2} long-step words) plus
   (1) OpenMP sharding of a depth-D0 frontier with per-thread counters,
   (2) the w == K fast-forward: at a node of weight K the only legal child is b = 0, which exists iff z = 3 or 7 mod 8, and then
       the child is the true orbit step z -> (9z + 5)/8 or (9z + 9)/8 (no 9^m b term). Every such step is still counted as a node,
   (3) limb-trimmed arithmetic (only the limbs z can occupy at depth m),
   (4) handoff bookkeeping: a handoff is a letter switch L <-> L' between consecutive steps; per node we track the count h,
       and record Hmax(K) and w_hand(h) = min weight over nodes with >= h handoffs, plus the deepest word's letters.
   Usage: macrotree319 K [D0] [MCAP]. Output keeps Build 293's lines (nodes, M, smin, count, bywt, zrun) and adds hand lines. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define NL 13
#define MCAPMAX 250
#define NT 64
typedef struct { uint64_t l[NL]; } big;
static big P9[MCAPMAX + 2];
static int K, MCAP, D0;
typedef struct {
    unsigned long long cnt[MCAPMAX + 2], cntw[64];
    int smin[MCAPMAX + 2], maxdepth, capped, deepw, deeph;
    int path[MCAPMAX + 2], lett[MCAPMAX + 2], deep[MCAPMAX + 2], deepL[MCAPMAX + 2];
    int zrun_max, zrun_start, zrun_w, zr_by_j[MCAPMAX + 2];
    int hmax, wh[MCAPMAX + 2];
    char pad[64];
} st_t;
static st_t ST[NT];
static inline int nlimb(int m) { int n = (m * 32) / 640 + 2; return n > NL ? NL : n; }   /* z_m < 8 * 9^m * 2: 3.17 m + 4 bits */
static inline void mul_add(big *d, const big *a, uint64_t m, uint64_t add, int n) {
    unsigned __int128 c = add;
    for (int i = 0; i < n; i++) { c += (unsigned __int128)a->l[i] * m; d->l[i] = (uint64_t)c; c >>= 64; }
    for (int i = n; i < NL; i++) d->l[i] = 0;
    if (c) { fprintf(stderr, "overflow\n"); exit(2); }
}
static inline void addto(big *a, const big *b, int n) {
    unsigned __int128 c = 0;
    for (int i = 0; i < n; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow2\n"); exit(2); }
}
static inline void shr3(big *a, int n) {
    for (int i = 0; i < n - 1; i++) a->l[i] = (a->l[i] >> 2) | (a->l[i + 1] << 62);
    a->l[n - 1] >>= 2;
}
static inline void visit(st_t *S, int m, int w, int h) {
    S->cnt[m]++; if (w < S->smin[m]) S->smin[m] = w;
    if (h > S->hmax) S->hmax = h;
    if (w < S->wh[h]) S->wh[h] = w;
    if (m > S->maxdepth || (m == S->maxdepth && w < S->deepw)) { S->maxdepth = m; memcpy(S->deep, S->path, sizeof(int) * m); memcpy(S->deepL, S->lett, sizeof(int) * m); S->deepw = w; S->deeph = h; }
}
typedef struct { int m, w, zrun, zstart, h, last; big z; int path[64], lett[64]; } fn_t;
static fn_t *FR; static long nFR = 0, capFR = 0; static int COLLECT = 0;
static void zstats(st_t *S, int m, int b, int w2, int *zrun, int *zstart) {
    int nzr = (b == 0) ? *zrun + 1 : 0, nzs = (b == 0) ? (*zrun ? *zstart : m) : -1;
    if (nzr > S->zrun_max) { S->zrun_max = nzr; S->zrun_start = nzs; S->zrun_w = w2; }
    if (b == 0 && nzr > S->zr_by_j[nzs]) S->zr_by_j[nzs] = nzr;
    *zrun = nzr; *zstart = nzs;
}
static void dfs(st_t *S, int m, const big *z, int w, int zrun, int zstart, int h, int last) {
    if (COLLECT && m == D0) {
        if (nFR == capFR) { capFR = capFR ? 2 * capFR : 4096; FR = realloc(FR, capFR * sizeof(fn_t)); }
        fn_t *f = &FR[nFR++]; f->m = m; f->w = w; f->zrun = zrun; f->zstart = zstart; f->h = h; f->last = last; f->z = *z;
        memcpy(f->path, S->path, sizeof(int) * m); memcpy(f->lett, S->lett, sizeof(int) * m); return;
    }
    visit(S, m, w, h);
    if (m >= MCAP) { S->capped++; return; }
    uint64_t z0 = z->l[0] & 3;
    if (w == K) {                                   /* fast-forward: only b = 0 children, deterministic orbit */
        big u = *z; int mm = m, hh = h, ll = last, zr = zrun, zs = zstart;
        while (mm < MCAP) {
            uint64_t q = u.l[0] & 3; int lp;
            if (q == 3) lp = 0; else if (q == 1) lp = 1; else break;
            int n = nlimb(mm + 1); big t; mul_add(&t, &u, 5, lp ? 3 : 1, n);
            if (t.l[0] & 3) { fprintf(stderr, "not divisible ff\n"); exit(3); }
            shr3(&t, n); u = t;
            S->path[mm] = 0; S->lett[mm] = lp; if (ll >= 0 && ll != lp) hh++; ll = lp;
            zstats(S, mm, 0, w, &zr, &zs);
            if (mm + 1 <= MCAPMAX) S->cntw[w]++;
            mm++; visit(S, mm, w, hh);
        }
        if (mm >= MCAP && ((u.l[0] & 1) == 1)) S->capped++;
        return;
    }
    for (int lp = 0; lp < 2; lp++) {
        uint64_t b = ((lp ? 1 : 3) - z0) & 3;
        int w2 = w + __builtin_popcountll(b);
        if (w2 > K) continue;
        int n = nlimb(m + 1);
        big t; if (b) { mul_add(&t, &P9[m], b, 0, n); addto(&t, z, n); } else t = *z;
        big u; mul_add(&u, &t, 5, lp ? 3 : 1, n);
        if (u.l[0] & 3) { fprintf(stderr, "not divisible\n"); exit(3); }
        shr3(&u, n);
        S->path[m] = (int)b; S->lett[m] = lp;
        int zr = zrun, zs = zstart; zstats(S, m, (int)b, w2, &zr, &zs);
        if (m + 1 <= MCAPMAX) S->cntw[w2]++;
        dfs(S, m + 1, &u, w2, zr, zs, h + ((last >= 0 && last != lp) ? 1 : 0), lp);
    }
}
int main(int argc, char **argv) {
    K = atoi(argv[1]); D0 = argc > 2 ? atoi(argv[2]) : 14; MCAP = argc > 3 ? atoi(argv[3]) : 240;
    memset(&P9[0], 0, sizeof(big)); P9[0].l[0] = 1;
    for (int i = 1; i <= MCAPMAX + 1; i++) mul_add(&P9[i], &P9[i - 1], 5, 0, NL);
    for (int t = 0; t < NT; t++) { memset(&ST[t], 0, sizeof(st_t)); for (int i = 0; i <= MCAPMAX + 1; i++) { ST[t].smin[i] = 1 << 30; ST[t].wh[i] = 1 << 30; } ST[t].zrun_start = -1; ST[t].zrun_w = -1; }
    big z; memset(&z, 0, sizeof z);
    COLLECT = 1; dfs(&ST[0], 0, &z, 0, 0, -1, 0, -1); COLLECT = 0;
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nFR; i++) {
        st_t *S = &ST[omp_get_thread_num()]; fn_t *f = &FR[i];
        memcpy(S->path, f->path, sizeof(int) * f->m); memcpy(S->lett, f->lett, sizeof(int) * f->m);
        dfs(S, f->m, &f->z, f->w, f->zrun, f->zstart, f->h, f->last);
    }
    static st_t A; memset(&A, 0, sizeof A); for (int i = 0; i <= MCAPMAX + 1; i++) { A.smin[i] = 1 << 30; A.wh[i] = 1 << 30; } A.zrun_start = -1;
    for (int t = 0; t < NT; t++) {
        st_t *S = &ST[t];
        for (int i = 0; i <= MCAPMAX + 1; i++) { A.cnt[i] += S->cnt[i]; if (S->smin[i] < A.smin[i]) A.smin[i] = S->smin[i]; if (S->wh[i] < A.wh[i]) A.wh[i] = S->wh[i]; if (S->zr_by_j[i] > A.zr_by_j[i]) A.zr_by_j[i] = S->zr_by_j[i]; }
        for (int i = 0; i < 64; i++) A.cntw[i] += S->cntw[i];
        A.capped += S->capped; if (S->hmax > A.hmax) A.hmax = S->hmax;
        if (S->zrun_max > A.zrun_max) { A.zrun_max = S->zrun_max; A.zrun_start = S->zrun_start; A.zrun_w = S->zrun_w; }
        if (S->maxdepth > A.maxdepth || (S->maxdepth == A.maxdepth && S->maxdepth && S->deepw < A.deepw)) { A.maxdepth = S->maxdepth; A.deepw = S->deepw; A.deeph = S->deeph; memcpy(A.deep, S->deep, sizeof(int) * S->maxdepth); memcpy(A.deepL, S->deepL, sizeof(int) * S->maxdepth); }
    }
    unsigned long long tot = 0; for (int i = 0; i <= MCAPMAX; i++) tot += A.cnt[i];
    printf("K %d nodes %llu M %d capped %d threads %d frontier %ld\n", K, tot, A.maxdepth, A.capped, omp_get_max_threads(), nFR);
    printf("smin"); for (int i = 1; i <= A.maxdepth; i++) printf(" %d", A.smin[i]); printf("\n");
    printf("count"); for (int i = 0; i <= A.maxdepth; i++) printf(" %llu", A.cnt[i]); printf("\n");
    printf("bywt"); for (int i = 0; i <= K; i++) printf(" %llu", A.cntw[i]); printf("\n");
    printf("zrun max %d start %d w %d\n", A.zrun_max, A.zrun_start, A.zrun_w);
    printf("zr_by_j"); for (int i = 0; i <= A.maxdepth; i++) printf(" %d", A.zr_by_j[i]); printf("\n");
    printf("deep w %d digits", A.deepw); for (int i = 0; i < A.maxdepth; i++) printf(" %d", A.deep[i]); printf("\n");
    printf("deep letters "); for (int i = 0; i < A.maxdepth; i++) putchar(A.deepL[i] ? 'l' : 'L'); printf("  handoffs %d\n", A.deeph);
    printf("hmax %d\nw_hand", A.hmax); for (int h = 0; h <= A.hmax; h++) printf(" %d", A.wh[h]); printf("\n");
    return 0;
}
