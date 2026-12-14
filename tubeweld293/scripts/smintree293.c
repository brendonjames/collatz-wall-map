/* Build 293: exhaust the weight-capped octal tree T_{<=K} of B_{3,2} long-step words.
   Node = word W of length m; state z_m = R^m(r_W) exact (multi-limb), weight w = S2(r_W).
   Child via octal digit b at column m: R^m(r_W + 8^m b) = z_m + 9^m b; next letter L needs that = 3 mod 8, L' needs 7 mod 8.
   Usage: smintree293 K [MCAP]   Output: per-depth node counts and min weight, M(K), zero-desert stats, deepest path digits. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define NL 13
#define MCAPMAX 250
typedef struct { uint64_t l[NL]; } big;
static big P9[MCAPMAX + 2];
static int K, MCAP;
static unsigned long long cnt[MCAPMAX + 2], cntw[64];
static int smin[MCAPMAX + 2], maxdepth = 0, capped = 0;
static int path[MCAPMAX + 2], deep[MCAPMAX + 2], deepw;
static int zrun_max = 0, zrun_start = -1, zrun_w = -1;
static int zr_by_j[MCAPMAX + 2];     /* max zero-run starting at column j */
static void mulsmall_add(big *dst, const big *a, uint64_t m, uint64_t add) {
    unsigned __int128 c = add;
    for (int i = 0; i < NL; i++) { c += (unsigned __int128)a->l[i] * m; dst->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow\n"); exit(2); }
}
static void addto(big *a, const big *b) {
    unsigned __int128 c = 0;
    for (int i = 0; i < NL; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow2\n"); exit(2); }
}
static void shr3(big *a) {
    for (int i = 0; i < NL - 1; i++) a->l[i] = (a->l[i] >> 3) | (a->l[i + 1] << 61);
    a->l[NL - 1] >>= 3;
}
static void dfs(int m, const big *z, int w, int zrun, int zstart) {
    cnt[m]++; if (w < smin[m]) smin[m] = w;
    if (m > maxdepth) { maxdepth = m; memcpy(deep, path, sizeof(int) * m); deepw = w; }
    if (m >= MCAP) { capped++; return; }
    uint64_t z0 = z->l[0] & 7;
    for (int lp = 0; lp < 2; lp++) {
        uint64_t b = ((lp ? 7 : 3) - z0) & 7;
        int w2 = w + __builtin_popcountll(b);
        if (w2 > K) continue;
        big t;
        mulsmall_add(&t, &P9[m], b, 0); addto(&t, z);
        big u; mulsmall_add(&u, &t, 9, lp ? 9 : 5);
        if (u.l[0] & 7) { fprintf(stderr, "not divisible\n"); exit(3); }
        shr3(&u);
        path[m] = (int)b;
        int nzr = (b == 0) ? zrun + 1 : 0, nzs = (b == 0) ? (zrun ? zstart : m) : -1;
        if (nzr > zrun_max) { zrun_max = nzr; zrun_start = nzs; zrun_w = w2; }
        if (b == 0 && nzr > zr_by_j[nzs]) zr_by_j[nzs] = nzr;
        if (m + 1 <= MCAPMAX) cntw[w2]++;
        dfs(m + 1, &u, w2, nzr, nzs);
    }
}
int main(int argc, char **argv) {
    K = atoi(argv[1]); MCAP = argc > 2 ? atoi(argv[2]) : 240;
    memset(&P9[0], 0, sizeof(big)); P9[0].l[0] = 1;
    for (int i = 1; i <= MCAPMAX + 1; i++) mulsmall_add(&P9[i], &P9[i - 1], 9, 0);
    for (int i = 0; i <= MCAPMAX + 1; i++) smin[i] = 1 << 30;
    big z; memset(&z, 0, sizeof z);
    dfs(0, &z, 0, 0, -1);
    unsigned long long tot = 0; for (int i = 0; i <= MCAPMAX; i++) tot += cnt[i];
    printf("K %d nodes %llu M %d capped %d\n", K, tot, maxdepth, capped);
    printf("smin"); for (int i = 1; i <= maxdepth; i++) printf(" %d", smin[i]); printf("\n");
    printf("count"); for (int i = 0; i <= maxdepth; i++) printf(" %llu", cnt[i]); printf("\n");
    printf("bywt"); for (int i = 0; i <= K; i++) printf(" %llu", cntw[i]); printf("\n");
    printf("zrun max %d start %d w %d\n", zrun_max, zrun_start, zrun_w);
    printf("zr_by_j"); for (int i = 0; i <= maxdepth; i++) printf(" %d", zr_by_j[i]); printf("\n");
    printf("deep w %d digits", deepw); for (int i = 0; i < maxdepth; i++) printf(" %d", deep[i]); printf("\n");
    return 0;
}
