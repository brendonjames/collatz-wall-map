/* Build 587: copied verbatim from halfk24close_505/scripts/k24close505.c (read-only).
   Build 505: 464's k23fast464.c (the engine 493 ran as k24slice493.c) with three changes, all in main() / task bookkeeping:
   (1) the 4th argument is a RUN-ONLY list: if given, only the tasks named on its "SKIPPED" lines run; every other task is
       left undone (and printed as NOTRUN), so a slice can be resumed exactly where an earlier run stopped;
   (2) no deadline: the 3rd argument is ignored if it is <= 0 (pass 0); every listed task runs to the end;
   (3) every task is accumulated into its own private accumulator first, and one TASK line is printed per task:
       TASK <bits> | ints_K-1 ints_K nodes_K H_K champ_K, before being merged into the per-thread total.
   The mathematics, the exact five-limb state, the interval fast paths and their exact fallbacks are unchanged.
   Original header follows.
   Build 464: exact half-open odd half-tube tree to weight K, rewritten as a fixed-width exact engine.
   Same mathematics as 387's sparsehalf387.c / 438's k23_438.c (half-open, NB = 1, bottom pinned at A = 0):
     state at step t: k_t (integer) and the cell top B_t with D_t = 2^(t+1);  eps = k mod 2;
     eps = 1: dies iff 3B <= D, else B' = 3B - D;   eps = 0: B' = min(3B, D);   k' = (3k + eps)/2.
   Representation (exact, no rounding anywhere):
     X_t = B_t * 2^(299 - t) = (B_t / D_t) * 2^300, five 64-bit limbs. Then X' = (3X - eps 2^300)/2 or min(3X, 2^300)/2,
       which is an exact integer while t <= 298 (X carries a factor 2^(299 - t)).  The run aborts if t reaches 298.
     k_t mod 2^320 (five limbs). The root k0 < 2^300 is exact; each step (3k + eps)/2 loses one top bit, so k_t is exact
       mod 2^(320 - t); only the parity (bit 0) is ever read, so everything is exact for t < 319.
   Children: the odd integers of weight w+1 above r are r + 2^a, topbit(r) < a <= T(r) - 1; at step a the child's state is
     r's state with k += 3^a (TEMPLATE / FLIP LEMMA, 334 P0.1). P3[a] = 3^a mod 2^320.
   Leaves (weight K) are walked in registers without storing states.
   usage: k23fast464 K SPLIT DEADLINE_SECONDS [skipfile]
     tasks = integers of weight SPLIT (the 387/438 split); tasks listed in skipfile (438's SKIPPED lines) run first.
   prints per-weight ints, nodes (= sum of (T - 1 - topbit)), H, least champion bits, T histogram, and completed/skipped tasks. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define L5 5
#define HC 300
#define KMAX 40
typedef struct { uint64_t l[L5]; } w5;
static w5 P3[HC + 2];
static int K, SPLIT;
static volatile int ABORT = 0;
static inline void mul3add(w5 *a, uint64_t e) { unsigned __int128 c = e; for (int i = 0; i < L5; i++) { c += (unsigned __int128)a->l[i] * 3; a->l[i] = (uint64_t)c; c >>= 64; } }
static inline void shr1(w5 *a) { for (int i = 0; i < L5 - 1; i++) a->l[i] = (a->l[i] >> 1) | (a->l[i + 1] << 63); a->l[L5 - 1] >>= 1; }
static inline void add(w5 *a, const w5 *b) { unsigned __int128 c = 0; for (int i = 0; i < L5; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; } }
#define TOPBIT (1ULL << 44)   /* 2^300 = limb 4, bit 44 */
/* X3 <= 2^300 ? */
static inline int le_one(const w5 *x) { if (x->l[4] < TOPBIT) return 1; if (x->l[4] > TOPBIT) return 0; return (x->l[0] | x->l[1] | x->l[2] | x->l[3]) == 0; }
/* one step; returns 0 if the branch dies */
static inline int step(w5 *k, w5 *X) {
    int eps = (int)(k->l[0] & 1);
    w5 x3 = *X; mul3add(&x3, 0);
    if (eps) { if (le_one(&x3)) return 0; x3.l[4] -= TOPBIT; }
    else if (!le_one(&x3)) { memset(&x3, 0, sizeof(w5)); x3.l[4] = TOPBIT; }
    shr1(&x3); *X = x3;
    mul3add(k, (uint64_t)eps); shr1(k);
    return 1;
}
/* Leaf fast walk (certified). k: only bit 0 is read; k mod 2^64 is exact for 63 steps.
   X: kept as an integer interval [lo, hi] in units of 2^192 (the top two limbs); the true X lies in it.
   Death (eps = 1 and 3X <= 2^300) is decided only when the whole interval agrees; otherwise return -1 (exact fallback). */
static unsigned long long FALLBACK = 0;
static inline int leaf_fast(const w5 *k5, const w5 *X5, int t0) {
    typedef unsigned __int128 u128;
    const u128 ONE = (u128)1 << 108;
    uint64_t kk = k5->l[0];
    u128 lo = ((u128)X5->l[4] << 64) | X5->l[3];
    u128 hi = lo + ((X5->l[0] | X5->l[1] | X5->l[2]) != 0);
    for (int j = 0; j < 60; j++) {
        int eps = (int)(kk & 1);
        u128 l3 = 3 * lo, h3 = 3 * hi;
        if (eps) {
            if (h3 <= ONE) return t0 + j + 1;           /* certainly dies on this step */
            if (l3 <= ONE) return -1;                   /* undecided */
            lo = (l3 - ONE) >> 1; hi = (h3 - ONE + 1) >> 1;
        } else {
            if (l3 >= ONE) { lo = hi = ONE >> 1; }
            else { lo = l3 >> 1; hi = (h3 >= ONE ? ONE : h3 + 1) >> 1; }
        }
        kk = 3 * kk + (uint64_t)eps; kk >>= 1;
    }
    return -1;
}
struct acc_s;
/* Fast certified walk of a weight-(K-1) integer and all its weight-K children.
   Same interval/precision rules as leaf_fast; any undecided death or precision exhaustion -> return 0 (caller runs exact). */
static inline int walk_iv(uint64_t kk, unsigned __int128 lo, unsigned __int128 hi, int budget, int *len,
                          uint64_t *ks, unsigned __int128 *los, unsigned __int128 *his) {
    typedef unsigned __int128 u128;
    const u128 ONE = (u128)1 << 108;
    for (int j = 0; j < budget; j++) {
        if (ks) { ks[j] = kk; los[j] = lo; his[j] = hi; }
        int eps = (int)(kk & 1);
        u128 l3 = 3 * lo, h3 = 3 * hi;
        if (eps) {
            if (h3 <= ONE) { *len = j; return 1; }
            if (l3 <= ONE) return 0;
            lo = (l3 - ONE) >> 1; hi = (h3 - ONE + 1) >> 1;
        } else {
            if (l3 >= ONE) { lo = hi = ONE >> 1; }
            else { lo = l3 >> 1; hi = (h3 >= ONE ? ONE : h3 + 1) >> 1; }
        }
        kk = 3 * kk + (uint64_t)eps; kk >>= 1;
    }
    return 0;
}
static __thread unsigned long long FAST2 = 0, SLOW2 = 0; static unsigned long long SLOW2_ALL = 0;
static void record(struct acc_s *S, int *bits, int w, int T);
static int fast_two(struct acc_s *S, int *bits, int w, int s0, const w5 *k5, const w5 *X5) {
    typedef unsigned __int128 u128;
    uint64_t ks[64]; u128 los[64], his[64]; int len, Tc[64];
    uint64_t kk = k5->l[0];
    u128 lo = ((u128)X5->l[4] << 64) | X5->l[3];
    u128 hi = lo + ((X5->l[0] | X5->l[1] | X5->l[2]) != 0);
    if (!walk_iv(kk, lo, hi, 62, &len, ks, los, his)) return 0;
    int T = s0 + len + 1, tb = bits[w - 1];
    for (int a = tb + 1; a <= T - 1; a++) {
        int j = a - s0, cl;                               /* parent's state at step a is index j; precision used so far: j bits */
        if (!walk_iv(ks[j] + P3[a].l[0], los[j], his[j], 62 - j, &cl, 0, 0, 0)) return 0;
        Tc[a - tb - 1] = a + cl + 1;
    }
    record(S, bits, w, T);
    for (int a = tb + 1; a <= T - 1; a++) { bits[w] = a; record(S, bits, w + 1, Tc[a - tb - 1]); }
    return 1;
}
typedef struct acc_s {
    unsigned long long ints[KMAX + 2], nodes[KMAX + 2];
    int H[KMAX + 2]; int champ[KMAX + 2][KMAX + 2];
    unsigned long long hist[KMAX + 2][HC + 2];
} acc_t;
static acc_t ACC[64];
static int bits_cmp(const int *x, int wx, const int *y, int wy) {
    int i = wx - 1, j = wy - 1;
    while (i >= 0 && j >= 0) { if (x[i] != y[j]) return x[i] < y[j] ? -1 : 1; i--; j--; }
    return (i >= 0) - (j >= 0);
}
static void record(struct acc_s *S, int *bits, int w, int T) {
    int tb = bits[w - 1];
    S->ints[w]++; if (T - 1 - tb > 0) S->nodes[w] += (unsigned long long)(T - 1 - tb);
    S->hist[w][T]++;
    if (T > S->H[w] || (T == S->H[w] && bits_cmp(bits, w, S->champ[w], w) < 0)) { S->H[w] = T; memcpy(S->champ[w], bits, sizeof(int) * w); }
}
static __thread w5 (*KS)[HC + 2], (*XS)[HC + 2];      /* per-thread per-weight state arrays */
static void ensure(void) { if (!KS) { KS = malloc(sizeof(w5) * (HC + 2) * (KMAX + 2)); XS = malloc(sizeof(w5) * (HC + 2) * (KMAX + 2)); } }
/* integer of weight w whose state at step s0 is in KS[w][s0], XS[w][s0] */
static void dfs(acc_t *S, int *bits, int w, int s0) {
    int t = s0;
    if (w == K - 1) { if (fast_two(S, bits, w, s0, &KS[w][t], &XS[w][t])) { FAST2++; return; } SLOW2++; __atomic_fetch_add(&SLOW2_ALL, 1, __ATOMIC_RELAXED); }
    if (w == K) {                                         /* leaf: certified fast walk, exact fallback */
        int T = leaf_fast(&KS[w][t], &XS[w][t], t);
        if (T < 0) {                                       /* undecided: exact five-limb walk */
            w5 k = KS[w][t], X = XS[w][t];
            while (step(&k, &X)) { t++; if (t >= HC - 2) { ABORT = 1; return; } }
            T = t + 1; __atomic_fetch_add(&FALLBACK, 1, __ATOMIC_RELAXED);
        }
        record(S, bits, w, T);                            /* T = the step at which it dies, as in 387 */
        return;
    }
    while (1) {
        KS[w][t + 1] = KS[w][t]; XS[w][t + 1] = XS[w][t];
        if (!step(&KS[w][t + 1], &XS[w][t + 1])) break;
        t++; if (t >= HC - 2) { ABORT = 1; return; }
    }
    int T = t + 1, tb = bits[w - 1];
    record(S, bits, w, T);
    for (int a = tb + 1; a <= T - 1; a++) {
        KS[w + 1][a] = KS[w][a]; XS[w + 1][a] = XS[w][a]; add(&KS[w + 1][a], &P3[a]);
        bits[w] = a;
        dfs(S, bits, w + 1, a);
        if (ABORT) return;
    }
}
typedef struct { int w; int bits[KMAX + 2]; int pri; } task_t;
static task_t *TASKS; static long NT, CAPT;
static char (*SKIPS)[256]; static int NSK; static int RUNONLY = 0;
static void push_task(int *bits, int w) {
    if (NT == CAPT) { CAPT = CAPT ? 2 * CAPT : 1024; TASKS = realloc(TASKS, sizeof(task_t) * CAPT); }
    TASKS[NT].w = w; memcpy(TASKS[NT].bits, bits, sizeof(int) * w);
    char buf[256]; int p = 0; for (int i = 0; i < w; i++) p += snprintf(buf + p, sizeof(buf) - p, " %d", bits[i]);
    TASKS[NT].pri = 0; for (int i = 0; i < NSK; i++) if (!strcmp(buf, SKIPS[i])) { TASKS[NT].pri = 1; break; }
    NT++;
}
/* serial collection down to weight SPLIT: same as dfs but stops at SPLIT and records the upper weights in ACC[63] */
static void collect(int *bits, int w, int s0) {
    if (w == SPLIT) { push_task(bits, w); return; }
    int t = s0;
    while (1) { KS[w][t + 1] = KS[w][t]; XS[w][t + 1] = XS[w][t]; if (!step(&KS[w][t + 1], &XS[w][t + 1])) break; t++; }
    int T = t + 1, tb = bits[w - 1];
    record(&ACC[63], bits, w, T);
    if (w >= K) return;
    for (int a = tb + 1; a <= T - 1; a++) { KS[w + 1][a] = KS[w][a]; XS[w + 1][a] = XS[w][a]; add(&KS[w + 1][a], &P3[a]); bits[w] = a; collect(bits, w + 1, a); }
}
static int tcmp(const void *a, const void *b) { const task_t *x = a, *y = b; return y->pri - x->pri; }
static void root_state(int *bits, int w, w5 *k, w5 *X) {
    memset(k, 0, sizeof(w5)); for (int i = 0; i < w; i++) k->l[bits[i] / 64] |= 1ULL << (bits[i] % 64);
    memset(X, 0, sizeof(w5)); X->l[4] = 1ULL << 43;        /* t = 0: B/D = 1/2 -> X = 2^299 */
}
int main(int argc, char **argv) {
    K = atoi(argv[1]); SPLIT = atoi(argv[2]); double DL = atof(argv[3]); double W0 = omp_get_wtime();
    if (argc > 4) { FILE *f = fopen(argv[4], "r"); char line[512]; SKIPS = malloc(256 * 8000);
        while (f && fgets(line, sizeof line, f)) if (!strncmp(line, "SKIPPED", 7)) { line[strcspn(line, "\n")] = 0; strncpy(SKIPS[NSK++], line + 7, 255); }
        if (f) fclose(f); RUNONLY = 1; }
    memset(&P3[0], 0, sizeof(w5)); P3[0].l[0] = 1; for (int i = 1; i <= HC + 1; i++) { P3[i] = P3[i - 1]; mul3add(&P3[i], 0); }
    for (int i = 0; i < 64; i++) memset(&ACC[i], 0, sizeof(acc_t));
    ensure();
    int bits[KMAX + 2]; bits[0] = 0;
    root_state(bits, 1, &KS[1][0], &XS[1][0]);
    collect(bits, 1, 0);
    qsort(TASKS, NT, sizeof(task_t), tcmp);
    char *DONE = calloc(NT, 1);
    char **TLINE = calloc(NT, sizeof(char *));
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < NT; i++) {
        if ((DL > 0 && omp_get_wtime() - W0 > DL) || ABORT) continue;
        if (RUNONLY && !TASKS[i].pri) continue;
        DONE[i] = 1; ensure();
        int bb[KMAX + 2]; int w = TASKS[i].w; memcpy(bb, TASKS[i].bits, sizeof(int) * w);
        /* replay the root from step 0 (its k is exact mod 2^320 and only bit 0 is read) */
        root_state(bb, w, &KS[w][0], &XS[w][0]);
        acc_t *loc = calloc(1, sizeof(acc_t));
        dfs(loc, bb, w, 0);
        acc_t *A = &ACC[omp_get_thread_num()];
        for (int ww = 0; ww <= KMAX; ww++) { A->ints[ww] += loc->ints[ww]; A->nodes[ww] += loc->nodes[ww];
            for (int h = 0; h <= HC; h++) A->hist[ww][h] += loc->hist[ww][h];
            if (loc->ints[ww] && (loc->H[ww] > A->H[ww] || (loc->H[ww] == A->H[ww] && bits_cmp(loc->champ[ww], ww, A->champ[ww], ww) < 0))) { A->H[ww] = loc->H[ww]; memcpy(A->champ[ww], loc->champ[ww], sizeof(int) * ww); } }
        char *buf = malloc(2048); int p = snprintf(buf, 2048, "TASK");
        for (int j = 0; j < w; j++) p += snprintf(buf + p, 2048 - p, " %d", TASKS[i].bits[j]);
        p += snprintf(buf + p, 2048 - p, " | %llu %llu %llu %d", loc->ints[K - 1], loc->ints[K], loc->nodes[K], loc->H[K]);
        for (int j = 0; j < K; j++) p += snprintf(buf + p, 2048 - p, " %d", loc->champ[K][j]);
        TLINE[i] = buf; free(loc);
    }
    if (ABORT) { printf("ABORT: depth cap reached\n"); return 2; }
    acc_t *T = &ACC[62]; memset(T, 0, sizeof(acc_t));
    for (int i = 0; i < 64; i++) { if (i == 62) continue; acc_t *a = &ACC[i];
        for (int w = 0; w <= KMAX; w++) { T->ints[w] += a->ints[w]; T->nodes[w] += a->nodes[w];
            for (int h = 0; h <= HC; h++) T->hist[w][h] += a->hist[w][h];
            if (a->ints[w] && (a->H[w] > T->H[w] || (a->H[w] == T->H[w] && bits_cmp(a->champ[w], w, T->champ[w], w) < 0))) { T->H[w] = a->H[w]; memcpy(T->champ[w], a->champ[w], sizeof(int) * w); } } }
    long nd = 0, np = 0, npd = 0; for (long i = 0; i < NT; i++) { nd += DONE[i]; np += TASKS[i].pri; npd += TASKS[i].pri && DONE[i]; }
    printf("leaf fallbacks %llu (fast two-level subtrees: exact fallbacks of two-level subtrees %llu)\n", FALLBACK, SLOW2_ALL);
    printf("K %d split %d tasks %ld completed %ld listed %ld listed_completed %ld deadline %.0f wall %.1f\n", K, SPLIT, NT, nd, np, npd, DL, omp_get_wtime() - W0);
    for (long i = 0; i < NT; i++) if (TLINE[i]) printf("%s\n", TLINE[i]);
    for (long i = 0; i < NT; i++) if (!DONE[i]) { printf(RUNONLY && !TASKS[i].pri ? "NOTRUN" : "SKIPPED"); for (int j = 0; j < TASKS[i].w; j++) printf(" %d", TASKS[i].bits[j]); printf("\n"); }
    for (long i = 0; i < NT; i++) if (DONE[i] && !TASKS[i].pri) { printf("DONE"); for (int j = 0; j < TASKS[i].w; j++) printf(" %d", TASKS[i].bits[j]); printf("\n"); }
    for (int w = 1; w <= K; w++) { printf("w %d ints %llu nodes %llu Hcell %d champ_bits", w, T->ints[w], T->nodes[w], T->H[w]); for (int i = 0; i < w; i++) printf(" %d", T->champ[w][i]); printf("\n"); }
    for (int w = 1; w <= K; w++) { int mx = 0; for (int h = 0; h <= HC; h++) if (T->hist[w][h]) mx = h; printf("hist w %d:", w); for (int h = 0; h <= mx; h++) printf(" %llu", T->hist[w][h]); printf("\n"); }
    return 0;
}
