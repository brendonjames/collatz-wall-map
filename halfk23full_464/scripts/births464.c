/* Build 464 P0: census of birth states. Exact engine as k23fast464.c (five-limb X = (B/D) 2^300, k mod 2^320).
   Every node (r, m) of the exact weight tree (r odd of weight w, topbit(r) < m <= T(r) - 1) has a paid child r + 2^m.
   Its letter at step m is the parity of k_m + 3^m; if it survives that step it is BORN with cell top x = B'/D' (438's x').
   We tabulate, for each weight w + 1 <= K0 + 1, every distinct birth state x (exactly, as X = x 2^300) with its multiplicity.
   usage: births464 K0  -> lines "B w count X(hex, 5 limbs high..low)"  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define L5 5
#define HC 300
#define KMAX 40
typedef struct { uint64_t l[L5]; } w5;
static w5 P3[HC + 2];
static int K0;
static inline void mul3add(w5 *a, uint64_t e) { unsigned __int128 c = e; for (int i = 0; i < L5; i++) { c += (unsigned __int128)a->l[i] * 3; a->l[i] = (uint64_t)c; c >>= 64; } }
static inline void shr1(w5 *a) { for (int i = 0; i < L5 - 1; i++) a->l[i] = (a->l[i] >> 1) | (a->l[i + 1] << 63); a->l[L5 - 1] >>= 1; }
static inline void add(w5 *a, const w5 *b) { unsigned __int128 c = 0; for (int i = 0; i < L5; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; } }
#define TOPBIT (1ULL << 44)
static inline int le_one(const w5 *x) { if (x->l[4] < TOPBIT) return 1; if (x->l[4] > TOPBIT) return 0; return (x->l[0] | x->l[1] | x->l[2] | x->l[3]) == 0; }
static inline int step(w5 *k, w5 *X) {
    int eps = (int)(k->l[0] & 1); w5 x3 = *X; mul3add(&x3, 0);
    if (eps) { if (le_one(&x3)) return 0; x3.l[4] -= TOPBIT; }
    else if (!le_one(&x3)) { memset(&x3, 0, sizeof(w5)); x3.l[4] = TOPBIT; }
    shr1(&x3); *X = x3; mul3add(k, (uint64_t)eps); shr1(k); return 1;
}
/* hash table of (w, X) -> count */
#define HS (1 << 22)
typedef struct { int w; w5 X; unsigned long long c; int used; } ent;
static ent *TAB;
static void put(int w, const w5 *X) {
    uint64_t h = (uint64_t)w * 0x9e3779b97f4a7c15ULL; for (int i = 0; i < L5; i++) h = (h ^ X->l[i]) * 0xff51afd7ed558ccdULL;
    size_t i = h & (HS - 1);
    while (TAB[i].used && !(TAB[i].w == w && !memcmp(&TAB[i].X, X, sizeof(w5)))) i = (i + 1) & (HS - 1);
    if (!TAB[i].used) { TAB[i].used = 1; TAB[i].w = w; TAB[i].X = *X; }
    TAB[i].c++;
}
static w5 KS[KMAX + 2][HC + 2], XS[KMAX + 2][HC + 2];
static unsigned long long NODES[KMAX + 2];
static void dfs(int w, int tb, int s0) {
    int t = s0;
    while (1) { KS[w][t + 1] = KS[w][t]; XS[w][t + 1] = XS[w][t]; if (!step(&KS[w][t + 1], &XS[w][t + 1])) break; t++; if (t >= HC - 2) { fprintf(stderr, "cap\n"); exit(2); } }
    int T = t + 1;
    for (int m = tb + 1; m <= T - 1; m++) {
        NODES[w]++;
        w5 k = KS[w][m], X = XS[w][m]; add(&k, &P3[m]);
        w5 kc = k, Xc = X;
        if (!step(&kc, &Xc)) continue;                    /* born dead */
        put(w + 1, &Xc);
        if (w < K0) { KS[w + 1][m] = k; XS[w + 1][m] = X; dfs(w + 1, m, m); }
    }
}
int main(int argc, char **argv) {
    K0 = atoi(argv[1]); TAB = calloc(HS, sizeof(ent));
    memset(&P3[0], 0, sizeof(w5)); P3[0].l[0] = 1; for (int i = 1; i <= HC + 1; i++) { P3[i] = P3[i - 1]; mul3add(&P3[i], 0); }
    memset(&KS[1][0], 0, sizeof(w5)); KS[1][0].l[0] = 1; memset(&XS[1][0], 0, sizeof(w5)); XS[1][0].l[4] = 1ULL << 43;
    dfs(1, 0, 0);
    for (int w = 1; w <= K0; w++) printf("N %d %llu\n", w, NODES[w]);
    for (size_t i = 0; i < HS; i++) if (TAB[i].used) printf("B %d %llu %016llx%016llx%016llx%016llx%016llx\n", TAB[i].w, TAB[i].c,
        (unsigned long long)TAB[i].X.l[4], (unsigned long long)TAB[i].X.l[3], (unsigned long long)TAB[i].X.l[2], (unsigned long long)TAB[i].X.l[1], (unsigned long long)TAB[i].X.l[0]);
    return 0;
}
