/* Build 588: rationaltube360/scripts/sievedz360.c (read-only) plus ONE switch, env TUBE_NEG=1, for the NEGATIVE half tube:
   xi = -(K + u), u in [0,1), K in [K0, K1].  frac(-y) in [0,1/2)  <=>  frac(y) in {0} u (1/2, 1).  Mirror the window, a' = 1 - b, b' = 1 - a:
   the mirrored piece is again half-open [a', b') and obeys the SAME update with the carry bit flipped in the WINDOW rule only
   (window uses e_w = 1 - eps), while the integer part k' = (3k + eps)/2 keeps the true eps.  Derivation in build588.md.
   Nothing else changed; TUBE_NEG unset reproduces sievedz360 exactly.  Half-open mode only (closed = 0).
/* Build 360: sievedz360.c = Build 334's sievedz334.c with k, A, B in an exact three-limb u192 (explicit overflow guard
   k <= (2^192 - 1)/3 - 2), TCAP 190 (D = 2^(t+1) <= 2^191), unsigned 64-bit range ends (to 1.8e19), optional fresh-birth skip.
   ORIGINAL HEADER: Build 334: residue-sieved sweep of the 3/2 half tube {(3/2)^t xi} in [0,1/2) (half-open) or [0,1/2] (closed).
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
typedef struct { uint64_t l[3]; } u192;
static inline u192 U(uint64_t x) { u192 r = {{x, 0, 0}}; return r; }
static inline int ucmp(u192 a, u192 b) { for (int i = 2; i >= 0; i--) { if (a.l[i] != b.l[i]) return a.l[i] < b.l[i] ? -1 : 1; } return 0; }
static inline u192 uadd(u192 a, u192 b) { u192 r; u128 c = 0; for (int i = 0; i < 3; i++) { c += (u128)a.l[i] + b.l[i]; r.l[i] = (uint64_t)c; c >>= 64; } return r; }
static inline u192 usub(u192 a, u192 b) { u192 r; uint64_t br = 0; for (int i = 0; i < 3; i++) { u128 x = (u128)a.l[i] - b.l[i] - br; r.l[i] = (uint64_t)x; br = (x >> 64) ? 1 : 0; } return r; }
static inline u192 umul3add(u192 a, uint64_t add) { u192 r; u128 c = add; for (int i = 0; i < 3; i++) { c += (u128)a.l[i] * 3; r.l[i] = (uint64_t)c; c >>= 64; } return r; }
static inline u192 ushr1(u192 a) { u192 r; r.l[0] = (a.l[0] >> 1) | (a.l[1] << 63); r.l[1] = (a.l[1] >> 1) | (a.l[2] << 63); r.l[2] = a.l[2] >> 1; return r; }
static inline u192 upow2(int e) { u192 r = {{0, 0, 0}}; r.l[e / 64] = 1ULL << (e % 64); return r; }
static u192 KLIM;   /* (2^192 - 1)/3 - 2 */
#define TCAP 190
#define NBMAX 64
typedef struct { u192 k, A, B; } br_t;          /* D = 2^(t+1) is implicit */
static int NEG = 0;
static unsigned long long K0, K1; static int CLOSED, CNT_R, FRESH = 0;
static int TOPD;
typedef struct { unsigned long long hist[TCAP + 2]; int tmax; unsigned long long champ; unsigned long long over; unsigned long long S[64]; unsigned long long nodes; } acc_t;
static acc_t ACC[64];
static u192 P3[64];
static long long members(u128 R, int t) {           /* # n = R mod 2^t in [K0, K1) (and fresh, if FRESH) */
    if (t >= 64) { return (R >= (u128)K0 && R < (u128)K1) ? 1 : 0; }
    u128 M = (u128)1 << t, r = R;
    u128 hi = ((u128)K1 > r) ? ((u128)K1 - 1 - r) / M + 1 : 0;
    u128 lo = ((u128)K0 > r) ? ((u128)K0 - 1 - r) / M + 1 : 0;
    return (long long)(hi - lo);
}
static unsigned long long least_member(u128 R, int t) {
    if (t >= 64) return (unsigned long long)R;
    u128 M = (u128)1 << t, r = R; if (r >= (u128)K0) return (unsigned long long)r;
    u128 q = ((u128)K0 - r + M - 1) / M; return (unsigned long long)(r + q * M);
}
/* one exact step of a branch list at step t (D = 2^(t+1)); returns new count; children appended into out */
static int step(const br_t *in, int n, br_t *out, int t, int *ovf) {
    if (t + 1 > 191) { *ovf = 1; return 0; }
    u192 D = upow2(t + 1); int m = 0; u192 Z = U(0);
    for (int b = 0; b < n; b++) {
        u192 k = in[b].k, A = in[b].A, B = in[b].B; int eps = (int)(k.l[0] & 1);
        if (ucmp(k, KLIM) > 0) { *ovf = 1; return m; }   /* 3k + 1 must fit: explicit overflow guard */
        if (CLOSED && eps == 1 && ucmp(A, Z) == 0) {        /* point: delta = 1/2 in cell (3k-1)/2 at step t+1 */
            if (m >= NBMAX) { *ovf = 1; return m; }
            out[m].k = ushr1(umul3add(k, 0)); /* (3k - 1)/2 = floor(3k/2) for odd k */ out[m].A = D; out[m].B = D; m++;
        }
        int ew = NEG ? 1 - eps : eps;
        u192 A3 = umul3add(A, 0), B3 = umul3add(B, 0), eD = ew ? D : Z;
        u192 A2 = ucmp(A3, eD) > 0 ? usub(A3, eD) : Z;
        u192 B2 = ucmp(B3, eD) > 0 ? usub(B3, eD) : Z; if (ucmp(B2, D) > 0) B2 = D;
        int c = ucmp(A2, B2);
        int dead = CLOSED ? (c > 0) : (c >= 0);
        if (ew == 1 && ucmp(B3, D) < 0) dead = 1;       /* 3B - D < 0: the whole piece is below the cut */
        if (!dead) { if (m >= NBMAX) { *ovf = 1; return m; } out[m].k = ushr1(umul3add(k, eps)); out[m].A = A2; out[m].B = B2; m++; }
    }
    return m;
}
static inline int fresh(unsigned long long k0) { return k0 % 3 != 0; }   /* cell [k0, k0 + 1/2) lies wholly in the image of [m, m + 1/2) iff k0 = 3m/2 with m even, i.e. 3 | k0 */
static void single(acc_t *S, unsigned long long k0, br_t *br, int n, int t) {    /* step one actual integer until every branch dies */
    br_t buf[NBMAX];
    while (n > 0) {
        if (t >= TCAP) { S->over++;
            #pragma omp critical
            fprintf(stderr, "OVF %llu\n", k0);
            return; }
        int ovf = 0; int m = step(br, n, buf, t, &ovf);
        if (ovf) { S->over++;
            #pragma omp critical
            fprintf(stderr, "OVF %llu\n", k0);
            return; }
        t++; memcpy(br, buf, sizeof(br_t) * m); n = m;
    }
    S->hist[t]++;
    if (t > S->tmax || (t == S->tmax && k0 < S->champ)) { S->tmax = t; S->champ = k0; }
}
static void dfs(acc_t *S, u128 R, int t, br_t *br, int n) {
    S->nodes++;
    if (t < 64) S->S[t]++;
    if (t >= 63 || ((u128)1 << t) >= (u128)K1) {                     /* at most one member */
        if (R >= (u128)K0 && R < (u128)K1 && (!FRESH || fresh((unsigned long long)R))) { br_t b2[NBMAX]; memcpy(b2, br, sizeof(br_t) * n); single(S, (unsigned long long)R, b2, n, t); }
        return;
    }
    for (int c = 0; c < 2; c++) {
        u128 Rc = R + (c ? ((u128)1 << t) : 0);
        if (Rc >= (u128)K1 && ((u128)1 << (t + 1)) >= (u128)K1) continue;   /* no members */
        br_t in[NBMAX], out[NBMAX];
        for (int b = 0; b < n; b++) { in[b] = br[b]; if (c) in[b].k = uadd(in[b].k, P3[t]); }
        int ovf = 0; int m = step(in, n, out, t, &ovf);
        if (ovf) { S->over++; continue; }
        if (m == 0) {
            long long mem = members(Rc, t + 1);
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
        for (int b = 0; b < n; b++) { in[b] = br[b]; if (c) in[b].k = uadd(in[b].k, P3[t]); }
        int ovf = 0; int m = step(in, n, out, t, &ovf);
        if (m == 0) { long long mem = members(Rc, t + 1); if (mem > 0) { S->hist[t + 1] += mem; if (t + 1 > S->tmax || (t + 1 == S->tmax && least_member(Rc, t + 1) < S->champ)) { S->tmax = t + 1; S->champ = least_member(Rc, t + 1); } } continue; }
        collect(S, Rc, t + 1, out, m);
    }
}
int main(int argc, char **argv) {
    K0 = strtoull(argv[1], 0, 10); K1 = strtoull(argv[2], 0, 10) + 1; CLOSED = atoi(argv[3]); CNT_R = argc > 4 ? atoi(argv[4]) : 0;   /* inclusive K1 like znumber321 */
    FRESH = argc > 5 ? atoi(argv[5]) : 0; NEG = getenv("TUBE_NEG") ? atoi(getenv("TUBE_NEG")) : 0; if (NEG && CLOSED) { fprintf(stderr, "negative tube: half-open only\n"); return 1; }
    P3[0] = U(1); for (int i = 1; i < 64; i++) P3[i] = umul3add(P3[i - 1], 0);
    { u192 all = {{~0ULL, ~0ULL, ~0ULL}}; u192 q = {{0, 0, 0}}; /* q = all / 3 by long division */
      u128 rem = 0; for (int i = 2; i >= 0; i--) { u128 cur = (rem << 64) | all.l[i]; q.l[i] = (uint64_t)(cur / 3); rem = cur % 3; }
      KLIM = usub(q, U(2)); }
    TOPD = 14;
    for (int i = 0; i < 64; i++) { memset(&ACC[i], 0, sizeof(acc_t)); ACC[i].champ = -1; }
    br_t root[1]; root[0].k = U(0); root[0].A = U(0); root[0].B = U(1);         /* k_0(R) = R with R = 0 mod 1: template constant 0, D = 2 */
    collect(&ACC[0], 0, 0, root, 1);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nfr; i++) dfs(&ACC[omp_get_thread_num()], FR[i].R, FR[i].t, FR[i].br, FR[i].n);
    acc_t T; memset(&T, 0, sizeof T); T.champ = -1;
    for (int i = 0; i < 64; i++) { acc_t *a = &ACC[i]; for (int j = 0; j <= TCAP + 1; j++) T.hist[j] += a->hist[j]; T.over += a->over; T.nodes += a->nodes;
        for (int j = 0; j < 64; j++) T.S[j] += a->S[j];
        if (a->tmax > T.tmax || (a->tmax == T.tmax && a->champ >= 0 && (T.champ < 0 || a->champ < T.champ))) { T.tmax = a->tmax; T.champ = a->champ; } }
    printf("%srange %llu %llu closed %d fresh %d Tmax %d overflow %llu nodes %llu\nhist", NEG ? "NEG " : "", K0, K1 - 1, CLOSED, FRESH, T.tmax, T.over, T.nodes);
    for (int i = 0; i <= T.tmax; i++) printf(" %llu", T.hist[i]); printf("\nchampion %llu\n", T.champ);
    return 0;
}
