/* Build 471 birthsieve471.c = Build 437's birthsieve437.c (legal-birth prune, LAZY, EMPTYCUT) + Build 386's MIRROR switch.
   usage: birthsieve471 K0 K1 THR MODE LAZY EMPTYCUT MIR
   MIR 1: walk positive m, score the cell of k0 = -1 - m (the upper tube): interval parity eps = 1 - (m mod 2), m' = (3m + (m mod 2))/2.
   Legal-birth rules under the mirror (PROVED in build471.md, the bit-complement of 385's rules):
     m = 2 mod 3: parent (2m - 1)/3 is odd, its mirror letter is 0, so T(parent) = T(m) + 1 exactly  -> pruned (shadow).
     m = 0 mod 3: parent 2m/3 is even, its mirror letter is 1, so T(parent) = T(m) + 1 iff Phi0(T - 1) < 3/4 on the MIRROR letters -> glued.
   MIR 0 is exactly Build 437.  Original header follows. */
/* Build 437 birthsieve437.c: the 380 residue-tree engine (unchanged stepping) plus the legal-birth prune of Build 385.
   usage: birthsieve437 K0 K1 THR MODE [LAZY]     (half-open cell only; K1 inclusive)
     LAZY 1: the Phi test is only run when the death step could matter (T >= THR or T >= the thread's running Tmax);
     results (Tmax, champion, CAND) are identical, only the glued counter becomes partial.
     EMPTYCUT 1 (argv[6]): also in MODE 0, skip classes with zero members in [K0, K1) once 2^(t+2) > K1 - K0 (MODE >= 1 always
     does this).  Pure bookkeeping, no change to any count; it is the fair baseline for thin slices.
     MODE 0 = plain engine (reference), 1 = range-legal, 2 = record-legal.
   Pruned integer x (only ever a class with exactly ONE member in range, before it is stepped):
     tau0 = 0 (x = 0 mod 3): parent p = 2x/3 has T(p) = T(x) + 1 exactly (PROVED 385), so x is never the least champion
       of any range containing p, and never a record.  MODE 1 prunes iff p >= K0; MODE 2 prunes always.
   Glued integer x (tau0 = 1, x = 2 mod 3, parent p = (2x-1)/3): stepped as usual; at death T, if Phi0(T-1) < 3/4 then
     T(p) = T(x) + 1 (PROVED 385) and x is dropped from Tmax/champion/CAND (MODE 1 iff p >= K0, MODE 2 always).
   Phi0(m) = sum_{s<m} eps_s (2/3)^s is evaluated in long double on the first min(m,100) letters with an explicit
   tail bound 3 (2/3)^100 and a 1e-12 guard band; anything inside the band is printed as 'PHITIE x' and counted (never seen).
   Bulk classes (>= 2 members) are counted exactly as in 380.  Extra output: pruned0, glued, phi-ties, singles stepped. */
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
static long long K0, K1; static int CLOSED, CNT_R; static int THR; static int MODE; static int LAZY; static long long NSPAN; static int EMPTYCUT; static int MIR;
static unsigned long long PR0[64], GLU[64], TIES[64], SINGLES[64];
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

static int parent_ok(long long x, int tau) { if (MODE == 2) return 1; long long p = (2 * x - tau) / 3; return p >= K0; }
static int prune0(long long x) { if (!MODE) return 0; if (MIR) return (x % 3 == 2) && x >= 2 && parent_ok(x, 1); return (x % 3 == 0) && x >= 3 && parent_ok(x, 0); }
static int TMX[64];
static int glued(long long x, int T) {            /* 1 if tau0 = 1, parent counted, and Phi0(T-1) < 3/4 */
    if (LAZY && T < THR && T < TMX[omp_get_thread_num()]) return 0;   /* LAZY: irrelevant to Tmax, champion and CAND */
    if (!MODE) return 0;
    if (MIR) { if (x % 3 != 0 || !parent_ok(x, 0)) return 0; }
    else if (x % 3 != 2 || !parent_ok(x, 1)) return 0;
    int m = T - 1, mm = m < 100 ? m : 100; u128 k = (u128)x; long double phi = 0, w = 1;
    for (int s = 0; s < mm; s++) { int par = (int)(k & 1); int e = MIR ? 1 - par : par; if (e) phi += w; w = w * 2 / 3; k = (3 * k + par) / 2; }
    long double tail = (m > 100) ? 3 * w : 0;    /* w = (2/3)^100 here */
    if (phi + tail < 0.75L - 1e-12L) return 1;
    if (phi >= 0.75L + 1e-12L) return 0;
    #pragma omp critical
    fprintf(stderr, "PHITIE %lld %d\n", x, T);
    TIES[omp_get_thread_num()]++; return 0;
}
/* one exact step of a branch list at step t (D = 2^(t+1)); returns new count; children appended into out */
static int step(const br_t *in, int n, br_t *out, int t, int *ovf) {
    u128 D = (u128)1 << (t + 1); int m = 0;
    for (int b = 0; b < n; b++) {
        u128 k = in[b].k, A = in[b].A, B = in[b].B; int par = (int)(k & 1); int eps = MIR ? 1 - par : par;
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
        if (!dead) { if (m >= NBMAX) { *ovf = 1; return m; } out[m].k = (3 * k + par) / 2; out[m].A = A2; out[m].B = B2; m++; }
    }
    return m;
}
static void single(acc_t *S, long long k0, br_t *br, int n, int t) {    /* step one actual integer until every branch dies */
    br_t buf[NBMAX]; SINGLES[omp_get_thread_num()]++;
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
    if (glued(k0, t)) { GLU[omp_get_thread_num()]++; return; }
    S->hist[t]++;
    if (t >= THR) {
        #pragma omp critical
        printf("CAND %lld %d\n", k0, t);
    }
    if (t > S->tmax || (t == S->tmax && k0 < S->champ)) { S->tmax = t; S->champ = k0; TMX[omp_get_thread_num()] = t; }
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
        if ((MODE || EMPTYCUT) && (((long long)2) << (t + 1 < 61 ? t + 1 : 61)) > NSPAN) { long long mm1 = members(Rc, t + 1); if (mm1 == 0) continue;
            if (mm1 == 1) { long long x1 = (t + 1 >= 62) ? (long long)Rc : least_member(Rc, t + 1); if (prune0(x1)) { PR0[omp_get_thread_num()]++; continue; } } }
        br_t in[NBMAX], out[NBMAX];
        for (int b = 0; b < n; b++) { in[b] = br[b]; if (c) in[b].k += P3[t]; }
        int ovf = 0; int m = step(in, n, out, t, &ovf);
        if (ovf) { S->over++; continue; }
        if (m == 0) {
            long long mem = members(Rc, t + 1);
            int gl = (mem == 1) && glued(least_member(Rc, t + 1), t + 1); if (t + 1 >= THR && mem > 0 && !gl) emit_members(Rc, t + 1, mem);
            if (gl) { GLU[omp_get_thread_num()]++; continue; }
            if (mem > 0) { S->hist[t + 1] += mem; if (t + 1 > S->tmax || (t + 1 == S->tmax && least_member(Rc, t + 1) < S->champ)) { S->tmax = t + 1; S->champ = least_member(Rc, t + 1); TMX[omp_get_thread_num()] = t + 1; } }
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
        if ((MODE || EMPTYCUT) && (((long long)2) << (t + 1 < 61 ? t + 1 : 61)) > NSPAN) { long long mm1 = members(Rc, t + 1); if (mm1 == 0) continue;
            if (mm1 == 1) { long long x1 = (t + 1 >= 62) ? (long long)Rc : least_member(Rc, t + 1); if (prune0(x1)) { PR0[omp_get_thread_num()]++; continue; } } }
        br_t in[NBMAX], out[NBMAX];
        for (int b = 0; b < n; b++) { in[b] = br[b]; if (c) in[b].k += P3[t]; }
        int ovf = 0; int m = step(in, n, out, t, &ovf);
        if (m == 0) { long long mem = members(Rc, t + 1); int gl = (mem == 1) && glued(least_member(Rc, t + 1), t + 1); if (t + 1 >= THR && mem > 0 && !gl) emit_members(Rc, t + 1, mem);  if (gl) { GLU[omp_get_thread_num()]++; continue; }
            if (mem > 0) { S->hist[t + 1] += mem; if (t + 1 > S->tmax || (t + 1 == S->tmax && least_member(Rc, t + 1) < S->champ)) { S->tmax = t + 1; S->champ = least_member(Rc, t + 1); TMX[omp_get_thread_num()] = t + 1; } } continue; }
        collect(S, Rc, t + 1, out, m);
    }
}
int main(int argc, char **argv) {
    K0 = atoll(argv[1]); K1 = atoll(argv[2]) + 1; CLOSED = 0; CNT_R = 0; THR = atoi(argv[3]); MODE = atoi(argv[4]); LAZY = argc > 5 ? atoi(argv[5]) : 0; EMPTYCUT = argc > 6 ? atoi(argv[6]) : 0; MIR = argc > 7 ? atoi(argv[7]) : 0; NSPAN = K1 - K0; double w0 = omp_get_wtime();   /* inclusive K1 like znumber321 */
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
    printf("mir %d range %lld %lld closed %d Tmax %d overflow %llu nodes %llu\nhist", MIR, K0, K1 - 1, CLOSED, T.tmax, T.over, T.nodes);
    for (int i = 0; i <= T.tmax; i++) printf(" %llu", T.hist[i]); printf("\nchampion %lld\n", T.champ);
    unsigned long long p0 = 0, g = 0, ti = 0, si = 0; for (int i = 0; i < 64; i++) { p0 += PR0[i]; g += GLU[i]; ti += TIES[i]; si += SINGLES[i]; }
    printf("mode %d pruned0 %llu glued %llu phiTies %llu singles %llu wall %.3f\n", MODE, p0, g, ti, si, omp_get_wtime() - w0);
    return 0;
}
