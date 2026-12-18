/* Build 438 count438.c: k23_438.c plus the class-count table N[m][w] = # nodes (r, m) of weight w (r odd, topbit < m < T(r)).
   usage: count438 W 0 split  -> prints "N m w count" lines for every m, w <= W.  Derived from:
   Build 438 k23_438.c = Build 387 sparsehalf387.c (engine untouched) + a wall-clock deadline and task ordering.
   usage: k23_438 K closed split DEADLINE_SECONDS
   Tasks (weight-split roots) are ordered: roots extending 387/388's stem {0,2,4,5,24,37} first, then by a fixed
   pseudo-random shuffle (seed 438), so the completed set is a fair sample. A task not STARTED before the deadline is
   skipped and listed; a task started always runs to completion, so every printed count is exact for the union of the
   completed subtrees ("partial certificate"). Original header follows.
   Build 387: exhaust the odd weight-capped half-tube tree T_{<=K}^odd, exactly.
   Cells: k0 -> real interval [k0 + A/D, k0 + B/D), D = 2^(t+1), start [0,1/2) (half-open) or [0,1/2] (closed).
   Step (334's rules): eps = k mod 2; A' = max(3A - eps D, 0); B' = min(3B - eps D, D); k' = (3k + eps)/2;
   half-open dies when A' >= B'; closed dies when A' > B' and also spawns a point branch (k' = (3k-1)/2, A = B = D)
   when eps = 1 and A = 0.  T(k0) = the step at which the last branch dies ("cell depth"); legal digits = T - 1.
   TEMPLATE / FLIP LEMMA (334 P0.1): the branch set after a steps depends only on k0 mod 2^a, and adding 2^a to k0 adds
   3^a to every branch's k at step a.  So the odd integers of weight w+1 are p + 2^a (p of weight w, a > topbit(p)), and
   p + 2^a with a >= T(p) dies at T(p) exactly like p.  The integer DFS below therefore visits EVERY odd integer of weight
   <= K whose cell depth can exceed its parent's, and nothing else (finite by induction on K iff every such cell dies).
   Node of the residue tree: (r, m) with r odd, topbit(r) < m <= T(r) - 1  (r < 2^m, alive after m steps).
   Exact multi-limb unsigned integers (NL x 64 bits) with an explicit overflow guard. No floats anywhere in the pruning.
   usage: sparsehalf387 K closed [split_weight]   -> per-weight table, H_max, champions (bit lists), s_min^odd(m), coin stats */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define NL 12
#define HCAP 440
#ifndef NB
#define NB 1
#endif
#define KMAX 40
typedef struct { uint64_t l[NL]; } big;
typedef struct { big k, A, B; } br_t;
typedef struct { int n; br_t b[NB]; } st_t;
static int CLOSED, K;
static big P3[HCAP + 2];
static volatile int OVF = 0;
static __thread st_t *LV[KMAX + 3];                  /* per-thread, per-weight state buffers (no malloc in the hot path) */
static st_t *lv(int w) { if (!LV[w]) LV[w] = (st_t *)malloc(sizeof(st_t) * (HCAP + 2)); return LV[w]; }

static inline void bzero_(big *x) { memset(x, 0, sizeof(big)); }
/* every operation works on the low nl limbs only; nl is chosen from t so that all values provably fit
   (k_t < 2 * 3^t and A, B <= 2^(t+1)), and the headroom guard below checks it anyway */
static int NLT[HCAP + 2];
static inline int bisz(const big *x, int nl) { for (int i = 0; i < nl; i++) if (x->l[i]) return 0; return 1; }
static inline int bcmp_(const big *a, const big *b, int nl) { for (int i = nl - 1; i >= 0; i--) { if (a->l[i] != b->l[i]) return a->l[i] < b->l[i] ? -1 : 1; } return 0; }
static inline void badd(big *a, const big *b, int nl) { unsigned __int128 c = 0; for (int i = 0; i < nl; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; } if (c) OVF = 1; }
static inline void bmul3add(big *a, uint64_t e, int nl) { unsigned __int128 c = e; for (int i = 0; i < nl; i++) { c += (unsigned __int128)a->l[i] * 3; a->l[i] = (uint64_t)c; c >>= 64; } if (c) OVF = 1; }
static inline void bshr1(big *a, int nl) { for (int i = 0; i < nl - 1; i++) a->l[i] = (a->l[i] >> 1) | (a->l[i + 1] << 63); a->l[nl - 1] >>= 1; }
static inline void bpow2(big *a, int e) { bzero_(a); if (e / 64 >= NL) { OVF = 1; return; } a->l[e / 64] = 1ULL << (e % 64); }
static inline void bsub(big *a, const big *b, int nl) { unsigned __int128 br = 0; for (int i = 0; i < nl; i++) { unsigned __int128 x = (unsigned __int128)a->l[i] - b->l[i] - br; a->l[i] = (uint64_t)x; br = (x >> 64) & 1; } }
static inline int top_ok(const big *a, int nl) { return (a->l[nl - 1] >> 60) == 0; }   /* headroom for x3 within nl limbs */

/* one exact step at step t (D = 2^(t+1)); in -> out; returns number of live branches */
static int step(const st_t *in, st_t *out, int t, int nlmin) {
    big D; bpow2(&D, t + 1); int m = 0; const int nl = NLT[t] > nlmin ? NLT[t] : nlmin;
    for (int b = 0; b < in->n; b++) {
        const br_t *x = &in->b[b]; int eps = (int)(x->k.l[0] & 1);
        if (!top_ok(&x->k, nl) || !top_ok(&x->A, nl) || !top_ok(&x->B, nl)) { OVF = 1; out->n = 0; return 0; }
        if (CLOSED && eps == 1 && bisz(&x->A, nl)) {             /* point branch: delta = 1/2 in cell (3k-1)/2 */
            if (m >= NB) { OVF = 1; out->n = 0; return 0; }
            br_t *y = &out->b[m++]; y->k = x->k; bmul3add(&y->k, 0, nl); /* 3k */
            big one; bzero_(&one); one.l[0] = 1; bsub(&y->k, &one, nl); bshr1(&y->k, nl); y->A = D; y->B = D;
        }
        big A2 = x->A, B2 = x->B; bmul3add(&A2, 0, nl); bmul3add(&B2, 0, nl);
        int dead = 0;
        if (eps) {
            if (bcmp_(&A2, &D, nl) >= 0) bsub(&A2, &D, nl); else bzero_(&A2);
            if (bcmp_(&B2, &D, nl) >= 0) bsub(&B2, &D, nl); else { bzero_(&B2); dead = 1; }   /* 3B - D < 0: below the cut */
        }
        if (bcmp_(&B2, &D, nl) > 0) B2 = D;
        int c = bcmp_(&A2, &B2, nl);
        if (CLOSED ? (c > 0) : (c >= 0)) dead = 1;
        if (!dead) {
            if (m >= NB) { OVF = 1; out->n = 0; return 0; }
            br_t *y = &out->b[m++]; y->k = x->k; bmul3add(&y->k, (uint64_t)eps, nl); bshr1(&y->k, nl); y->A = A2; y->B = B2;
        }
    }
    out->n = m; return m;
}

typedef struct {
    unsigned long long ints[KMAX + 2], nodes[KMAX + 2];
    int H[KMAX + 2]; int champ[KMAX + 2][KMAX + 2];      /* bit list of the least champion (compare as integers) */
    int smin[HCAP + 2]; int sarg[HCAP + 2][KMAX + 2];
    unsigned long long fz[KMAX + 2], ft[KMAX + 2], fa[KMAX + 2], pt[KMAX + 2], pa[KMAX + 2];
    unsigned long long hist[KMAX + 2][HCAP + 2];          /* per weight: # integers by cell depth T */
    int maxT;
    unsigned long long nmw[HCAP + 2][KMAX + 2];
} acc_t;
static acc_t ACC[64];

/* compare two integers given as increasing bit lists of length w1, w2: returns <0 if x < y */
static int bits_cmp(const int *x, int wx, const int *y, int wy) {
    int i = wx - 1, j = wy - 1;
    while (i >= 0 && j >= 0) { if (x[i] != y[j]) return x[i] < y[j] ? -1 : 1; i--; j--; }
    if (i >= 0) return 1;
    if (j >= 0) return -1;
    return 0;
}

/* task: an integer given by bits (weight w); replay from step 0, then dfs; plus paid stats at the root level handled in dfs2 */
static void dfs2(acc_t *S, st_t *states, int s0, int *bits, int w, int nlmin);
static void run_task(acc_t *S, int *bits, int w) {
    st_t *states = lv(w);
    states[0].n = 1; bzero_(&states[0].b[0].k); bzero_(&states[0].b[0].A); bzero_(&states[0].b[0].B); states[0].b[0].B.l[0] = 1;
    for (int i = 0; i < w; i++) { big p; bpow2(&p, bits[i]); badd(&states[0].b[0].k, &p, NL); }
    dfs2(S, states, 0, bits, w, (bits[w - 1] + 8) / 64 + 2);   /* the replayed root k0 = r needs its own limbs until 3^t catches up */
}
/* dfs with paid statistics folded in */
static void dfs2(acc_t *S, st_t *states, int s0, int *bits, int w, int nlmin) {
    int t = s0;
    while (states[t].n > 0) {
        if (t >= HCAP) { OVF = 1; return; }
        step(&states[t], &states[t + 1], t, nlmin); t++;
        if (OVF) return;
    }
    int T = t, tb = bits[w - 1];
    S->ints[w]++;
    if (T - 1 - tb > 0) S->nodes[w] += (unsigned long long)(T - 1 - tb);
    if (T > S->maxT) S->maxT = T;
    S->hist[w][T]++;
    if (T > S->H[w] || (T == S->H[w] && bits_cmp(bits, w, S->champ[w], w) < 0)) { S->H[w] = T; memcpy(S->champ[w], bits, sizeof(int) * w); }
    for (int m = tb + 1; m <= T - 1; m++) {
        S->nmw[m][w]++;
        if (w < S->smin[m] || (w == S->smin[m] && bits_cmp(bits, w, S->sarg[m], w) < 0)) { S->smin[m] = w; memcpy(S->sarg[m], bits, sizeof(int) * w); }
        S->ft[w]++; if (m + 1 <= T - 1) S->fa[w]++;
        if ((states[m].b[0].k.l[0] & 1) == 0) S->fz[w]++;
    }
    if (w >= K) return;
    st_t *child = lv(w + 1);
    for (int a = tb + 1; a <= T - 1; a++) {
        child[a].n = states[a].n; memcpy(child[a].b, states[a].b, sizeof(br_t) * states[a].n);
        for (int b = 0; b < child[a].n; b++) badd(&child[a].b[b].k, &P3[a], NL);
        bits[w] = a;
        /* paid child (r + 2^a) of node (r, a): alive after a + 1 steps? (a >= tb + 1, a <= T - 1: node (r, a) exists) */
        { st_t o; step(&child[a], &o, a, 1); S->pt[w]++; if (o.n > 0) S->pa[w]++; }
        dfs2(S, child, a, bits, w + 1, 1);
        if (OVF) return;
    }
}

/* enumerate task roots: all integers of weight exactly SPLIT reachable (with their parents' cutoffs), serially counted below */
typedef struct { int w; int bits[KMAX + 2]; int pri; unsigned long long key; } task_t;
static double DEADLINE; static char *DONE;
static task_t *TASKS; static long NT, CAPT; static int SPLIT;
static void collect(acc_t *S, st_t *states, int s0, int *bits, int w) {
    const int nlmin = 1;
    if (w == SPLIT) { if (NT == CAPT) { CAPT = CAPT ? 2 * CAPT : 1024; TASKS = realloc(TASKS, sizeof(task_t) * CAPT); } TASKS[NT].w = w; memcpy(TASKS[NT].bits, bits, sizeof(int) * w);
        { static const int stem[6] = {0, 2, 4, 5, 24, 37}; int pre = 0; while (pre < 6 && pre < w && bits[pre] == stem[pre]) pre++; TASKS[NT].pri = (pre == 6 || pre == w) ? 1 : 0; }
        { unsigned long long h = 438; for (int i = 0; i < w; i++) { h ^= (unsigned long long)bits[i] + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2); } TASKS[NT].key = h * 0xff51afd7ed558ccdULL; }
        NT++; return; }
    int t = s0;
    while (states[t].n > 0) { step(&states[t], &states[t + 1], t, nlmin); t++; }
    int T = t, tb = bits[w - 1];
    S->ints[w]++;
    if (T - 1 - tb > 0) S->nodes[w] += (unsigned long long)(T - 1 - tb);
    if (T > S->maxT) S->maxT = T;
    S->hist[w][T]++;
    if (T > S->H[w] || (T == S->H[w] && bits_cmp(bits, w, S->champ[w], w) < 0)) { S->H[w] = T; memcpy(S->champ[w], bits, sizeof(int) * w); }
    for (int m = tb + 1; m <= T - 1; m++) {
        S->nmw[m][w]++;
        if (w < S->smin[m] || (w == S->smin[m] && bits_cmp(bits, w, S->sarg[m], w) < 0)) { S->smin[m] = w; memcpy(S->sarg[m], bits, sizeof(int) * w); }
        S->ft[w]++; if (m + 1 <= T - 1) S->fa[w]++;
        if ((states[m].b[0].k.l[0] & 1) == 0) S->fz[w]++;
    }
    if (w >= K) return;
    st_t *child = lv(w + 1);
    for (int a = tb + 1; a <= T - 1; a++) {
        child[a].n = states[a].n; memcpy(child[a].b, states[a].b, sizeof(br_t) * states[a].n);
        for (int b = 0; b < child[a].n; b++) badd(&child[a].b[b].k, &P3[a], NL);
        bits[w] = a;
        { st_t o; step(&child[a], &o, a, 1); S->pt[w]++; if (o.n > 0) S->pa[w]++; }
        collect(S, child, a, bits, w + 1);
    }
}

static int tcmp(const void *a, const void *b) { const task_t *x = a, *y = b; if (x->pri != y->pri) return y->pri - x->pri; return x->key < y->key ? -1 : x->key > y->key; }
int main(int argc, char **argv) {
    K = atoi(argv[1]); CLOSED = atoi(argv[2]); SPLIT = argc > 3 ? atoi(argv[3]) : 4; DEADLINE = argc > 4 ? atof(argv[4]) : 1e30; double W0 = omp_get_wtime();
    if (SPLIT > K) SPLIT = K + 1;   /* no split: everything serial */
    bzero_(&P3[0]); P3[0].l[0] = 1;
    for (int i = 1; i <= HCAP + 1; i++) { P3[i] = P3[i - 1]; bmul3add(&P3[i], 0, NL); }
    for (int t = 0; t <= HCAP + 1; t++) { int bitsneed = (int)(1.585 * t) + 8; if (t + 8 > bitsneed) bitsneed = t + 8; NLT[t] = bitsneed / 64 + 1; if (NLT[t] > NL) NLT[t] = NL; }
    if (OVF) { fprintf(stderr, "P3 overflow\n"); return 1; }
    for (int i = 0; i < 64; i++) { memset(&ACC[i], 0, sizeof(acc_t)); for (int m = 0; m <= HCAP + 1; m++) ACC[i].smin[m] = 1 << 20; }
    int bits[KMAX + 2]; bits[0] = 0;
    st_t *states = (st_t *)malloc(sizeof(st_t) * (HCAP + 2));
    states[0].n = 1; bzero_(&states[0].b[0].k); states[0].b[0].k.l[0] = 1; bzero_(&states[0].b[0].A); bzero_(&states[0].b[0].B); states[0].b[0].B.l[0] = 1;
    collect(&ACC[0], states, 0, bits, 1);
    qsort(TASKS, NT, sizeof(task_t), tcmp); DONE = calloc(NT, 1);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < NT; i++) { if (omp_get_wtime() - W0 > DEADLINE) continue; DONE[i] = 1; int bb[KMAX + 2]; memcpy(bb, TASKS[i].bits, sizeof(int) * TASKS[i].w); run_task(&ACC[omp_get_thread_num()], bb, TASKS[i].w); }
    if (OVF) { printf("OVERFLOW: raise NL/HCAP/NB\n"); return 2; }
    acc_t *T = &ACC[63]; memset(T, 0, sizeof(acc_t)); for (int m = 0; m <= HCAP + 1; m++) T->smin[m] = 1 << 20;
    for (int i = 0; i < 63; i++) {
        acc_t *a = &ACC[i];
        for (int w = 0; w <= KMAX; w++) {
            T->ints[w] += a->ints[w]; T->nodes[w] += a->nodes[w]; T->fz[w] += a->fz[w]; T->ft[w] += a->ft[w]; T->fa[w] += a->fa[w]; T->pt[w] += a->pt[w]; T->pa[w] += a->pa[w];
            for (int h = 0; h <= HCAP; h++) { T->hist[w][h] += a->hist[w][h]; T->nmw[h][w] += a->nmw[h][w]; }
            if (a->ints[w] && (a->H[w] > T->H[w] || (a->H[w] == T->H[w] && bits_cmp(a->champ[w], w, T->champ[w], w) < 0))) { T->H[w] = a->H[w]; memcpy(T->champ[w], a->champ[w], sizeof(int) * w); }
        }
        if (a->maxT > T->maxT) T->maxT = a->maxT;
        for (int m = 0; m <= HCAP; m++) if (a->smin[m] < T->smin[m] || (a->smin[m] == T->smin[m] && a->smin[m] < (1 << 20) && bits_cmp(a->sarg[m], a->smin[m], T->sarg[m], T->smin[m]) < 0)) { T->smin[m] = a->smin[m]; memcpy(T->sarg[m], a->sarg[m], sizeof(int) * a->smin[m]); }
    }
    { long nd = 0, nstem = 0, nstemd = 0; for (long i = 0; i < NT; i++) { nd += DONE[i]; nstem += TASKS[i].pri; nstemd += TASKS[i].pri && DONE[i]; }
      printf("K %d closed %d split %d tasks %ld completed %ld stem_tasks %ld stem_completed %ld deadline %.0f wall %.1f\n", K, CLOSED, SPLIT, NT, nd, nstem, nstemd, DEADLINE, omp_get_wtime() - W0);
      for (long i = 0; i < NT; i++) if (!DONE[i]) { printf("SKIPPED"); for (int j = 0; j < TASKS[i].w; j++) printf(" %d", TASKS[i].bits[j]); printf("\n"); } }
    for (int w = 1; w <= K; w++) {
        printf("w %d ints %llu nodes %llu Hcell %d champ_bits", w, T->ints[w], T->nodes[w], T->H[w]);
        for (int i = 0; i < w; i++) printf(" %d", T->champ[w][i]);
        printf(" | free_zero %llu free_total %llu free_alive %llu paid_total %llu paid_alive %llu\n", T->fz[w], T->ft[w], T->fa[w], T->pt[w], T->pa[w]);
    }
    for (int w = 1; w <= K; w++) { printf("hist w %d:", w); for (int h = 0; h <= T->maxT; h++) printf(" %llu", T->hist[w][h]); printf("\n"); }
    for (int m = 1; m <= T->maxT; m++) for (int w = 1; w <= K; w++) if (T->nmw[m][w]) printf("N %d %d %llu\n", m, w, T->nmw[m][w]);
    printf("smin");
    for (int m = 1; m < T->maxT; m++) printf(" %d", T->smin[m] < (1 << 20) ? T->smin[m] : -1);
    printf("\n");
    for (int m = 1; m < T->maxT; m++) if (m == 1 || T->smin[m] != T->smin[m - 1]) { printf("sarg m %d s %d bits", m, T->smin[m]); for (int i = 0; i < T->smin[m]; i++) printf(" %d", T->sarg[m][i]); printf("\n"); }
    return 0;
}
