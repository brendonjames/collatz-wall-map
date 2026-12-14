/* Build 329: exhaust the weight-capped pure excursion cone of the 3x+1 map T (x/2 on even, (3x+1)/2 on odd).
   Node = parity word W of length t: residue r_W < 2^t, state z = T^t(r_W) exact, U = number of odd steps, weight w = S2(r_W).
   T^t(r_W + 2^t b) = z + 3^U b, so the D child reads b = z mod 2 and the U child reads b = 1 - (z mod 2): one child is free, the other
   costs one bit, at every node.  Cone (pure, = the 2^38 floor cone for t < 301,994): keep a node iff 3^U >= 2^t, tested exactly with
   FL[U] = floor(U log2 3).  Exhaust every node with w <= KMAX.
   Fast-forward at w == KMAX: only the free child is allowed, and it is T applied to the integer z (the seed's own orbit).  The walk
   runs on z mod 2^64 with tracked validity (1 bit per step), falling back to exact multi-limb arithmetic when validity runs out.
   Usage: collatz329 KMAX MCAP D0 [noff]  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define NT 8
#define NL 80
#define MMAX 8200
typedef struct { uint64_t l[NL]; } big;
static big *PU; static int *PLEN, *FL; static int NPU = 2 * MMAX;
static int KMAX, MCAP, D0, NOFF = 0;
typedef struct { unsigned long long cnt_w[64], capped, ffnodes, fflow, ffbig; unsigned long long *cnt_m; int *emin; int maxd_w[64]; char *path, *deep; int deepw, deepm; } stats;
static stats ST[NT];
static inline void mul3p1_shr(big *z, int n){ unsigned __int128 c = 1; for (int i = 0; i < n; i++){ c += (unsigned __int128)z->l[i] * 3; z->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow\n"); exit(2); } for (int i = 0; i < n - 1; i++) z->l[i] = (z->l[i] >> 1) | (z->l[i + 1] << 63); z->l[n - 1] >>= 1; }
static inline void shr1(big *z, int n){ for (int i = 0; i < n - 1; i++) z->l[i] = (z->l[i] >> 1) | (z->l[i + 1] << 63); z->l[n - 1] >>= 1; }
static inline void addp(big *z, const big *p, int n){ unsigned __int128 c = 0; for (int i = 0; i < n; i++){ c += (unsigned __int128)z->l[i] + p->l[i]; z->l[i] = (uint64_t)c; c >>= 64; } if (c) { fprintf(stderr, "overflow2\n"); exit(2); } }
static inline void visit(stats *S, int t, int w){
    S->cnt_m[t]++; S->cnt_w[w]++; if (w < S->emin[t]) S->emin[t] = w; if (t > S->maxd_w[w]) S->maxd_w[w] = t;
    if (t > S->deepm || (t == S->deepm && w < S->deepw)) { S->deepm = t; S->deepw = w; memcpy(S->deep, S->path, t); } }
static void ffbig(stats *S, int t, int U, big z){
    S->ffbig++;
    for (;;){
        if (t >= MCAP) { S->capped++; return; }
        int odd = z.l[0] & 1, U2 = U + odd;
        if (t + 1 > FL[U2]) return;
        int n = PLEN[U2 + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        if (odd) mul3p1_shr(&z, n); else shr1(&z, n);
        S->path[t] = odd ? 'U' : 'D'; t++; U = U2; visit(S, t, KMAX); S->ffnodes++;
    } }
static int fflow(stats *S, int t, int U, uint64_t zl, int v){   /* dry run on z mod 2^v; commit only if the cone breaks first */
    static __thread char lets[MMAX + 2]; int j = 0, tt = t, UU = U;
    for (;;){
        if (tt >= MCAP) return 0;
        if (v < 2) return 0;
        int odd = zl & 1, U2 = UU + odd;
        if (tt + 1 > FL[U2]) break;
        zl = odd ? (3 * zl + 1) >> 1 : zl >> 1; v--; lets[j++] = odd ? 'U' : 'D'; tt++; UU = U2;
    }
    for (int i = 0; i < j; i++) { S->path[t + i] = lets[i]; visit(S, t + i + 1, KMAX); }
    S->ffnodes += j; S->fflow++; return 1; }
typedef struct { int t, U, w; big z; char path[64]; } fnode;
static fnode *FR; static long nFR = 0, capFR = 0; static int COLLECT = 0;
static void dfs(stats *S, int t, int U, const big *z, int w){
    if (COLLECT && t == D0){
        if (nFR == capFR) { capFR = capFR ? 2 * capFR : 1024; FR = realloc(FR, capFR * sizeof(fnode)); }
        FR[nFR].t = t; FR[nFR].U = U; FR[nFR].w = w; FR[nFR].z = *z; memcpy(FR[nFR].path, S->path, t); nFR++; return; }
    visit(S, t, w);
    if (t >= MCAP) { S->capped++; return; }
    int zo = z->l[0] & 1;
    for (int c = 0; c < 2; c++){                      /* c = 0: D, c = 1: U */
        int b = c == 0 ? zo : 1 - zo, w2 = w + b, U2 = U + c;
        if (w2 > KMAX) continue;
        if (t + 1 > FL[U2]) continue;
        int n = PLEN[U2 + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        if (!NOFF && !COLLECT && w2 == KMAX && t + 1 < MCAP){
            uint64_t y = z->l[0] + (b ? PU[U].l[0] : 0), ul = c ? (3 * y + 1) >> 1 : y >> 1;
            S->path[t] = c ? 'U' : 'D'; visit(S, t + 1, KMAX);
            if (fflow(S, t + 1, U2, ul, 63)) continue;
            big u = *z; if (b) addp(&u, &PU[U], n); if (c) mul3p1_shr(&u, n); else shr1(&u, n);
            ffbig(S, t + 1, U2, u); continue; }
        big u = *z; if (b) addp(&u, &PU[U], n); if (c) mul3p1_shr(&u, n); else shr1(&u, n);
        S->path[t] = c ? 'U' : 'D';
        dfs(S, t + 1, U2, &u, w2);
    } }
int main(int argc, char **argv){
    KMAX = atoi(argv[1]); MCAP = atoi(argv[2]); D0 = atoi(argv[3]); NOFF = argc > 4 ? atoi(argv[4]) : 0;
    if (MCAP > MMAX) MCAP = MMAX;
    PU = calloc(NPU, sizeof(big)); PLEN = calloc(NPU, sizeof(int)); FL = calloc(NPU, sizeof(int));
    PU[0].l[0] = 1; PLEN[0] = 1; FL[0] = 0;
    for (int i = 1; i < NPU; i++){
        unsigned __int128 c = 0; for (int j = 0; j < NL; j++){ c += (unsigned __int128)PU[i - 1].l[j] * 3; PU[i].l[j] = (uint64_t)c; c >>= 64; }
        if (c) { PLEN[i] = 999; FL[i] = 1 << 30; continue; }
        int L = NL; while (L > 1 && !PU[i].l[L - 1]) L--; PLEN[i] = L; FL[i] = 64 * (L - 1) + 63 - __builtin_clzll(PU[i].l[L - 1]); }
    for (int t = 0; t < NT; t++){ memset(&ST[t], 0, sizeof(stats)); ST[t].cnt_m = calloc(MMAX + 2, 8); ST[t].emin = malloc((MMAX + 2) * sizeof(int));
        for (int i = 0; i <= MMAX + 1; i++) ST[t].emin[i] = 1 << 30; for (int i = 0; i < 64; i++) ST[t].maxd_w[i] = -1;
        ST[t].path = calloc(MMAX + 2, 1); ST[t].deep = calloc(MMAX + 2, 1); }
    big z; memset(&z, 0, sizeof z); double t0 = omp_get_wtime();
    COLLECT = 1; dfs(&ST[0], 0, 0, &z, 0); COLLECT = 0;
    fprintf(stderr, "frontier at depth %d: %ld nodes\n", D0, nFR);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nFR; i++){ int th = omp_get_thread_num(); stats *S = &ST[th]; memcpy(S->path, FR[i].path, FR[i].t); dfs(S, FR[i].t, FR[i].U, &FR[i].z, FR[i].w); }
    double dt = omp_get_wtime() - t0;
    stats *M = &ST[0];
    for (int th = 1; th < NT; th++){ stats *S = &ST[th];
        for (int i = 0; i <= MMAX; i++) { M->cnt_m[i] += S->cnt_m[i]; if (S->emin[i] < M->emin[i]) M->emin[i] = S->emin[i]; }
        for (int i = 0; i < 64; i++) { M->cnt_w[i] += S->cnt_w[i]; if (S->maxd_w[i] > M->maxd_w[i]) M->maxd_w[i] = S->maxd_w[i]; }
        M->capped += S->capped; M->ffnodes += S->ffnodes; M->fflow += S->fflow; M->ffbig += S->ffbig;
        if (S->deepm > M->deepm || (S->deepm == M->deepm && S->deepw < M->deepw)) { M->deepm = S->deepm; M->deepw = S->deepw; memcpy(M->deep, S->deep, S->deepm); } }
    unsigned long long tot = 0; for (int w = 0; w <= KMAX; w++) tot += M->cnt_w[w];
    printf("collatz329 KMAX %d MCAP %d D0 %d fastforward %s threads %d  capped %llu  ffnodes %llu (low walks %llu, big walks %llu)  wall %.1f s  rate %.1f M nodes/s\n",
           KMAX, MCAP, D0, NOFF ? "OFF" : "ON", omp_get_max_threads(), M->capped, M->ffnodes, M->fflow, M->ffbig, dt, tot / dt / 1e6);
    unsigned long long cum = 0; int emx = -1;
    for (int w = 0; w <= KMAX; w++){ cum += M->cnt_w[w]; if (M->maxd_w[w] > emx) emx = M->maxd_w[w]; printf("W %d %llu %llu %d\n", w, M->cnt_w[w], cum, emx); }
    for (int t = 0; t <= M->deepm; t++) printf("M %d %llu %d\n", t, M->cnt_m[t], M->emin[t]);
    printf("deepest m = %d weight %d word %.*s\n", M->deepm, M->deepw, M->deepm, M->deep);
    return 0; }
