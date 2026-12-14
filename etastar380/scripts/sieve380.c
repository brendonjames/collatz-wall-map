/* Build 380 (from Build 334's sievedz334.c, unchanged engine): NEW = candidate output. Every cell whose depth T_cell >= THR is printed
   as 'CAND k0 T_cell' (dying classes with several members are enumerated); since T*(k0) <= T_cell(k0) - 2 (PROVED, build380.md),
   no cell with T_cell < THR can have T* > THR - 2.  usage: sieve380 K0 K1 closed THR
   Build 334 header follows.
   Build 334: residue-sieved sweep of the 3/2 half tube {(3/2)^t xi} in [0,1/2) (half-open) or [0,1/2] (closed).
   Same reduction and exact interval arithmetic as Build 321's znumber321.c (one piece per cell, offset [A/D, B/D), D = 2^(t+1),
   eps = k_t mod 2, A' = max(3A - eps D, 0), B' = min(3B - eps D, D), k' = (3k + eps)/2; closed: extra point branch when
   eps = 1 and A = 0).  NEW: instead of stepping each k0, walk the tree of residue classes R mod 2^t.
   TEMPLATE LEMMA (PROVED in build334.md): for k0 = 2^t Q + R, every branch has k_t = 3^t Q + k_t(R), and the parity word,
   the intervals and the point births up to step t depend only on R.  The two children R, R + 2^t of a class have k_t differing
   by 3^t (odd), so they take opposite parities: the classes alive at depth t are in bijection with the admissible parity words.
   Once 2^t >= K1 a class has at most one member in [K0, K1) and is stepped as that single integer.
   A class whose branches all die at step T gives T to every member in range (counted, never enumerated).
   usage: sievedz334 K0 K1 closed [counts_r]   -> histogram, Tmax, champion (least k0 with Tmax), S(r) if counts_r > 0 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define TCAP 124
#define NBMAX 64
typedef struct { u128 k, A, B; } br_t;          /* D = 2^(t+1) is implicit */
static long long K0, K1; static int CLOSED, CNT_R; static int THR;
static int TOPD;
typedef struct { unsigned long long hist[TCAP + 2]; int tmax; long long champ; unsigned long long over; unsigned long long S[64]; unsigned long long nodes; } acc_t;
static acc_t ACC[64];
static u128 P3[64];
static long long members(u128 R, int t) {           /* # n = R mod 2^t in [K0, K1) */
    if (t >= 62) { return (R >= (u128)K0 && R < (u128)K1) ? 1 : 0; }
    long long M = 1LL << t, r = (long long)R;
    long long hi = (K1 - 1 - r) >= 0 ? (K1 - 1 - r) / M + 1 : 0;
    long long lo = (K0 - 1 - r) >= 0 ? (K0 - 1 - r) / M + 1 : 0;
    return hi - lo;
}
static long long least_member(u128 R, int t) {
    long long M = 1LL << t, r = (long long)R; if (r >= K0) return r;
    long long q = (K0 - r + M - 1) / M; return r + q * M;
}
static void emit_members(u128 Rc, int d, long long mem) {      /* print every member of a class that died at depth d >= THR */
    if (mem > 100000) { fprintf(stderr, "TOO MANY MEMBERS\n"); exit(5); }
    long long M = 1LL << (d < 62 ? d : 62); long long x = least_member(Rc, d);
    for (long long j = 0; j < mem; j++, x += M) {
        #pragma omp critical
        printf("CAND %lld %d\n", x, d);
    }
}
/* one exact step of a branch list at step t (D = 2^(t+1)); returns new count; children appended into out */
static int step(const br_t *in, int n, br_t *out, int t, int *ovf) {
    u128 D = (u128)1 << (t + 1); int m = 0;
    for (int b = 0; b < n; b++) {
        u128 k = in[b].k, A = in[b].A, B = in[b].B; int eps = (int)(k & 1);
        if (k > (((u128)0 - 1) / 3) - 2) { *ovf = 1; return m; }   /* 3k + 1 must fit: explicit overflow guard */
        if (CLOSED && eps == 1 && A == 0) {        /* point: delta = 1/2 in cell (3k-1)/2 at step t+1 */
            if (m >= NBMAX) { *ovf = 1; return m; }
            out[m].k = (3 * k - 1) / 2; out[m].A = D; out[m].B = D; m++;
        }
        u128 A2 = 3 * A, B2 = 3 * B, eD = eps ? D : 0;
        A2 = A2 > eD ? A2 - eD : 0;
        B2 = B2 > eD ? B2 - eD : 0; if (B2 > D) B2 = D;
        int dead = CLOSED ? (A2 > B2) : (A2 >= B2);
        if (eps == 1 && 3 * B < D) dead = 1;       /* 3B - D < 0: the whole piece is below the cut (unsigned guard) */
        if (!dead) { if (m >= NBMAX) { *ovf = 1; return m; } out[m].k = (3 * k + eps) / 2; out[m].A = A2; out[m].B = B2; m++; }
    }
    return m;
}
static void single(acc_t *S, long long k0, br_t *br, int n, int t) {    /* step one actual integer until every branch dies */
    br_t buf[NBMAX];
    while (n > 0) {
        if (t >= TCAP) { S->over++;
            #pragma omp critical
            fprintf(stderr, "OVF %lld\n", k0);
            return; }
        int ovf = 0; int m = step(br, n, buf, t, &ovf);
        if (ovf) { S->over++;
            #pragma omp critical
            fprintf(stderr, "OVF %lld\n", k0);
            return; }
        t++; memcpy(br, buf, sizeof(br_t) * m); n = m;
    }
    S->hist[t]++;
    if (t >= THR) {
        #pragma omp critical
        printf("CAND %lld %d\n", k0, t);
    }
    if (t > S->tmax || (t == S->tmax && k0 < S->champ)) { S->tmax = t; S->champ = k0; }
}
static void dfs(acc_t *S, u128 R, int t, br_t *br, int n) {
    S->nodes++;
    if (t < 64) S->S[t]++;
    if (t >= 63 || ((u128)1 << t) >= (u128)K1) {                     /* at most one member */
        if (R >= (u128)K0 && R < (u128)K1) { br_t b2[NBMAX]; memcpy(b2, br, sizeof(br_t) * n); single(S, (long long)R, b2, n, t); }
        return;
    }
    for (int c = 0; c < 2; c++) {
        u128 Rc = R + (c ? ((u128)1 << t) : 0);
        if (Rc >= (u128)K1 && ((u128)1 << (t + 1)) >= (u128)K1) continue;   /* no members */
        br_t in[NBMAX], out[NBMAX];
        for (int b = 0; b < n; b++) { in[b] = br[b]; if (c) in[b].k += P3[t]; }
        int ovf = 0; int m = step(in, n, out, t, &ovf);
        if (ovf) { S->over++; continue; }
        if (m == 0) {
            long long mem = members(Rc, t + 1);
            if (t + 1 >= THR && mem > 0) emit_members(Rc, t + 1, mem);
            if (mem > 0) { S->hist[t + 1] += mem; if (t + 1 > S->tmax || (t + 1 == S->tmax && least_member(Rc, t + 1) < S->champ)) { S->tmax = t + 1; S->champ = least_member(Rc, t + 1); } }
            continue;
        }
        dfs(S, Rc, t + 1, out, m);
    }
}
typedef struct { u128 R; int t, n; br_t br[NBMAX]; } fr_t;
static fr_t *FR; static long nfr, cap;
static void collect(acc_t *S, u128 R, int t, br_t *br, int n) {
    if (t == TOPD || ((u128)1 << t) >= (u128)K1) { if (nfr == cap) { cap = cap ? 2 * cap : 4096; FR = realloc(FR, cap * sizeof(fr_t)); } FR[nfr].R = R; FR[nfr].t = t; FR[nfr].n = n; memcpy(FR[nfr].br, br, sizeof(br_t) * n); nfr++; return; }
    S->nodes++; if (t < 64) S->S[t]++;
    for (int c = 0; c < 2; c++) {
        u128 Rc = R + (c ? ((u128)1 << t) : 0);
        if (Rc >= (u128)K1 && ((u128)1 << (t + 1)) >= (u128)K1) continue;
        br_t in[NBMAX], out[NBMAX];
        for (int b = 0; b < n; b++) { in[b] = br[b]; if (c) in[b].k += P3[t]; }
        int ovf = 0; int m = step(in, n, out, t, &ovf);
        if (m == 0) { long long mem = members(Rc, t + 1); if (t + 1 >= THR && mem > 0) emit_members(Rc, t + 1, mem);  if (mem > 0) { S->hist[t + 1] += mem; if (t + 1 > S->tmax || (t + 1 == S->tmax && least_member(Rc, t + 1) < S->champ)) { S->tmax = t + 1; S->champ = least_member(Rc, t + 1); } } continue; }
        collect(S, Rc, t + 1, out, m);
    }
}
int main(int argc, char **argv) {
    K0 = atoll(argv[1]); K1 = atoll(argv[2]) + 1; CLOSED = atoi(argv[3]); CNT_R = 0; THR = atoi(argv[4]);   /* inclusive K1 like znumber321 */
    P3[0] = 1; for (int i = 1; i < 64; i++) P3[i] = P3[i - 1] * 3;
    TOPD = 14;
    for (int i = 0; i < 64; i++) { memset(&ACC[i], 0, sizeof(acc_t)); ACC[i].champ = -1; }
    br_t root[1]; root[0].k = 0; root[0].A = 0; root[0].B = 1;         /* k_0(R) = R with R = 0 mod 1: template constant 0, D = 2 */
    collect(&ACC[0], 0, 0, root, 1);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nfr; i++) dfs(&ACC[omp_get_thread_num()], FR[i].R, FR[i].t, FR[i].br, FR[i].n);
    acc_t T; memset(&T, 0, sizeof T); T.champ = -1;
    for (int i = 0; i < 64; i++) { acc_t *a = &ACC[i]; for (int j = 0; j <= TCAP + 1; j++) T.hist[j] += a->hist[j]; T.over += a->over; T.nodes += a->nodes;
        for (int j = 0; j < 64; j++) T.S[j] += a->S[j];
        if (a->tmax > T.tmax || (a->tmax == T.tmax && a->champ >= 0 && (T.champ < 0 || a->champ < T.champ))) { T.tmax = a->tmax; T.champ = a->champ; } }
    printf("range %lld %lld closed %d Tmax %d overflow %llu nodes %llu\nhist", K0, K1 - 1, CLOSED, T.tmax, T.over, T.nodes);
    for (int i = 0; i <= T.tmax; i++) printf(" %llu", T.hist[i]); printf("\nchampion %lld\n", T.champ);
    return 0;
}
