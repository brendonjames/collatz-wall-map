/* Build 344: twoshell344.c = Build 328's fastcone328.c + the TWO-SHELL register fast-forward.
   TWO-SHELL: a weight-(KMAX-1) node is handled entirely on z mod 2^128 (unsigned __int128, validity tracked): its b = 0 child stays
   at KMAX-1 (recursive shell), its one-bit children b in {1,2,4} go to KMAX and run the 128-bit orbit walk.  Exact fallback: the
   shell keeps its root (the big-integer node where it was entered) and the (letter, block) path; when validity runs low it
   replays the path in big integers and hands the node back to the general engine.  Build 328 header follows.
   Build 328: fastcone328.c -- Build 316's pure excursion cone of B_{3,2} with exact zero-cost fast-forwarding.
   Letters (B_{3,2}, p = 3):  H  z even      -> z/2          (1 bit, U += 0)
                              S  z = 1 mod 4 -> (3z + 1)/4   (2 bits, U += 1)
                              L  z = 3 mod 8 -> (9z + 5)/8   (3 bits, U += 2)
                              L' z = 7 mod 8 -> (9z + 9)/8   (3 bits, U += 2)
   Node = word W: canonical residue r_W in [0, 2^Kb) (Kb = consumed bits), exact state z = R^m(r_W), U, weight w = S2(r_W).
   Child by letter c reads one bit block b (width 1, 2, 3, 3): R^m(r_W + 2^Kb b) = z + 3^U b; w += popcount(b).
   PURE CONE (Build 316, = the 2^32 cone up to 75,234 bits): keep a node iff 3^U >= 2^Kb, tested EXACTLY with the integer table
   FL[U] = floor(U log2 3) = bitlength(3^U) - 1  (2^Kb <= 3^U  <=>  Kb <= FL[U]; no floating point, no ambiguity).
   Exhaust every node with w <= KMAX.
   FAST-FORWARD (exact): at w == KMAX only b = 0 is allowed; for each z exactly one letter has b = 0 (H if z even, S if z = 1 mod 4,
   L if z = 3 mod 8, L' if z = 7 mod 8), and the child's state is R_{3,2}(z): the integer z just walks its own orbit.  The engine runs
   that walk in a tight loop, counting every node while the cone holds, with no branching and no 3^U b products.
   LOW-WORD fast-forward: a weight-KMAX child is not even built as a big integer; its walk runs on z mod 2^64 with tracked validity
   (each step costs sh valid bits), falling back to the exact big walk if validity runs out before the cone breaks.
   Small-limb arithmetic: z < 2*3^U (+ tiny), so every operation runs on plen(3^(U+2)) + 1 limbs.
   Compile with -DGHOST for the positive-ghost lethal control.
   Usage: fastcone328 KMAX MCAP D0 [noff]     (noff = 1 disables the fast-forward, for the cross-check)  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#define NT 64
#define NL 8
#define MMAX 400
typedef struct { uint64_t l[NL]; } big;
static big PU[2 * MMAX + 8]; static int PLEN[2 * MMAX + 8], FL[2 * MMAX + 8];
static int KMAX, MCAP, D0, NOFF = 0;
#ifdef GHOST
static const int64_t CC[4] = {0, 1, 5, -7};   /* lethal control: L' = (9z - 7)/8 has the positive fixed point z = 7 */
#else
static const int64_t CC[4] = {0, 1, 5, 9};
#endif
static inline void mul_addc(big *d, const big *a, uint64_t m, int64_t add, int n);
typedef unsigned __int128 u128;
#ifndef SHELLV
#define SHELLV 128   /* entry validity of a shell (bits of z known); -DSHELLV=small forces the exact replay fallback, for the audit */
#endif
static u128 P128[2 * MMAX + 8];
typedef struct { unsigned long long cnt_m[MMAX + 2], cnt_w[256], capped, ffnodes, fflow, ffbig, shnodes, shroots, shfb, ffl128, ffl128fb; int bpath[MMAX + 2]; int emin[MMAX + 2], maxd_w[256]; int path[MMAX + 2], deep[MMAX + 2], deepw, deepm, maxlimb; } stats;
static stats ST[NT];
static inline void mul_add_n(big *d, const big *a, uint64_t m, uint64_t add, int n) {
    unsigned __int128 c = add;
    for (int i = 0; i < n; i++) { c += (unsigned __int128)a->l[i] * m; d->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow n=%d\n", n); exit(2); }
    for (int i = n; i < NL; i++) d->l[i] = 0;
}
static inline void add_n(big *a, const big *b, int n) {
    unsigned __int128 c = 0;
    for (int i = 0; i < n; i++) { c += (unsigned __int128)a->l[i] + b->l[i]; a->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow2\n"); exit(2); }
}
static inline void shr_n(big *a, int s, int n) {
    for (int i = 0; i < n - 1; i++) a->l[i] = (a->l[i] >> s) | (a->l[i + 1] << (64 - s));
    a->l[n - 1] >>= s;
}
static inline void mul_addc(big *d, const big *a, uint64_t m, int64_t add, int n) {
    if (add >= 0) { mul_add_n(d, a, m, (uint64_t)add, n); return; }
    mul_add_n(d, a, m, 0, n); uint64_t br = (uint64_t)(-add);
    for (int i = 0; i < n && br; i++) { uint64_t o = d->l[i]; d->l[i] = o - br; br = (o < br); }
    if (br) { fprintf(stderr, "negative\n"); exit(2); }
}
static inline void visit(stats *S, int m, int w) {
    S->cnt_m[m]++; S->cnt_w[w]++;
    if (w < S->emin[m]) S->emin[m] = w;
    if (m > S->maxd_w[w]) S->maxd_w[w] = m;
    if (m > S->deepm || (m == S->deepm && w < S->deepw)) { S->deepm = m; S->deepw = w; memcpy(S->deep, S->path, sizeof(int) * m); }
}
typedef struct { int m, U, w, Kb; big z; int path[64]; } fnode;
static fnode *FR; static long nFR = 0, capFR = 0; static int COLLECT = 0;
/* fast-forward: node (m, U, Kb, z) at weight w == KMAX, already visited; walk its own orbit */
static void ff(stats *S, int m, int U, int Kb, big z) {
    S->ffbig++;
    for (;;) {
        if (m >= MCAP) { S->capped++; return; }
        uint64_t z8 = z.l[0] & 7; int c, dU, sh;
        if (!(z8 & 1)) { c = 0; dU = 0; sh = 1; } else if ((z8 & 3) == 1) { c = 1; dU = 1; sh = 2; } else { c = (z8 == 3) ? 2 : 3; dU = 2; sh = 3; }
        int U2 = U + dU, K2 = Kb + sh;
        if (K2 > FL[U2]) return;                      /* cone breaks: the walk leaves E */
        int n = PLEN[U2 + 2] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        if (n > S->maxlimb) S->maxlimb = n;
        if (c == 0) shr_n(&z, 1, n);
        else { big u; mul_addc(&u, &z, c == 1 ? 3 : 9, CC[c], n); shr_n(&u, sh, n); z = u; }
        S->path[m] = c; m++; U = U2; Kb = K2;
        if (Kb > 75000) { fprintf(stderr, "K_bits > 75000\n"); exit(4); }
        visit(S, m, KMAX); S->ffnodes++;
    }
}
/* LOW-WORD fast-forward (exact): the walk from a weight-KMAX node only reads the low bits of z.  zl = z mod 2^v (v valid bits).
   Each step needs the 3 low bits and consumes sh bits of validity.  Dry run first; if validity would drop below 3 before the
   cone breaks, return 0 (nothing counted) and the caller falls back to the big-integer walk.  On success commit the counts. */
static int ffl(stats *S, int m, int U, int Kb, uint64_t zl, int v) {
    int lets[MMAX + 2]; int j = 0, mm = m, UU = U, KK = Kb;
    for (;;) {
        if (mm >= MCAP) return 0;                     /* let the big path handle the cap bookkeeping */
        if (v < 3) return 0;
        uint64_t z8 = zl & 7; int c, dU, sh;
        if (!(z8 & 1)) { c = 0; dU = 0; sh = 1; } else if ((z8 & 3) == 1) { c = 1; dU = 1; sh = 2; } else { c = (z8 == 3) ? 2 : 3; dU = 2; sh = 3; }
        int U2 = UU + dU, K2 = KK + sh;
        if (K2 > FL[U2]) break;
        if (c == 0) zl >>= 1; else zl = ((c == 1 ? 3 : 9) * zl + (uint64_t)CC[c]) >> sh;   /* exact mod 2^(v - sh) */
        v -= sh; lets[j++] = c; mm++; UU = U2; KK = K2;
        if (KK > 75000) { fprintf(stderr, "K_bits > 75000\n"); exit(4); }
    }
    for (int i = 0; i < j; i++) { S->path[m + i] = lets[i]; visit(S, m + i + 1, KMAX); }
    S->ffnodes += j; S->fflow++;
    return 1;
}

static void dfs(stats *S, int m, int U, int Kb, const big *z, int w);
typedef struct { big z; int m, U, Kb; } root_t;
/* exact replay: rebuild the big state at depth mt from the shell root using the recorded (letter, block) path */
static big replay(stats *S, const root_t *r, int mt) {
    big z = r->z; int U = r->U;
    for (int i = r->m; i < mt; i++) {
        int c = S->path[i]; uint64_t b = (uint64_t)S->bpath[i]; int dU = c == 0 ? 0 : (c == 1 ? 1 : 2), sh = c == 0 ? 1 : (c == 1 ? 2 : 3);
        int U2 = U + dU; int n = PLEN[U2 + 2] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        big t = z; if (b) { big pb; mul_add_n(&pb, &PU[U], b, 0, n); add_n(&t, &pb, n); }
        big u; if (c == 0) { u = t; shr_n(&u, 1, n); } else { mul_addc(&u, &t, c == 1 ? 3 : 9, CC[c], n); shr_n(&u, sh, n); }
        z = u; U = U2;
    }
    return z;
}
static inline u128 lo128(const big *z) { return (u128)z->l[0] | ((u128)z->l[1] << 64); }
/* 128-bit orbit walk from a weight-KMAX node (already visited); same contract as ffl */
static int ffl128(stats *S, int m, int U, int Kb, u128 zl, int v) {
    /* single pass: letters go straight into S->path (on abort the big-integer fallback rewrites them) */
    int j = 0, mm = m, UU = U, KK = Kb;
    for (;;) {
        if (mm >= MCAP) return 0;
        if (v < 3) return 0;
        int z8 = (int)(zl & 7), c, dU, sh;
        if (!(z8 & 1)) { c = 0; dU = 0; sh = 1; } else if ((z8 & 3) == 1) { c = 1; dU = 1; sh = 2; } else { c = (z8 == 3) ? 2 : 3; dU = 2; sh = 3; }
        int U2 = UU + dU, K2 = KK + sh;
        if (K2 > FL[U2]) break;
        if (c == 0) zl >>= 1; else zl = ((u128)(c == 1 ? 3 : 9) * zl + (u128)(__int128)CC[c]) >> sh;
        v -= sh; S->path[mm] = c; j++; mm++; UU = U2; KK = K2;
        if (KK > 75000) { fprintf(stderr, "K_bits > 75000\n"); exit(4); }
    }
    /* batched visit of the j walk nodes at depths m+1 .. m+j, all of weight KMAX: identical bookkeeping to j calls of visit() */
    if (j) {
        S->cnt_w[KMAX] += j;
        for (int i = 1; i <= j; i++) { S->cnt_m[m + i]++; if (KMAX < S->emin[m + i]) S->emin[m + i] = KMAX; }
        if (m + j > S->maxd_w[KMAX]) S->maxd_w[KMAX] = m + j;
        if (m + j > S->deepm || (m + j == S->deepm && KMAX < S->deepw)) { S->deepm = m + j; S->deepw = KMAX; memcpy(S->deep, S->path, sizeof(int) * (m + j)); }
    }
    S->ffnodes += j; S->ffl128++;
    return 1;
}
/* the weight-(KMAX-1) shell: node (m, U, Kb) with state known mod 2^v as zl, not yet visited */
static void shell(stats *S, const root_t *r, int m, int U, int Kb, u128 zl, int v) {
    if (v < 8) { big z = replay(S, r, m); S->shfb++; dfs(S, m, U, Kb, &z, KMAX - 1); return; }
    visit(S, m, KMAX - 1); S->shnodes++;
    if (m >= MCAP) { S->capped++; return; }
    int z8 = (int)(zl & 7), ipu = (U & 1) ? 3 : 1;
    for (int c = 0; c < 4; c++) {
        int b, dU, sh;
        if (c == 0) { b = z8 & 1; dU = 0; sh = 1; }
        else if (c == 1) { b = ((1 + 8 - z8) * ipu) & 3; dU = 1; sh = 2; }
        else { b = (((c == 2 ? 3 : 7) + 8 - z8) * ipu) & 7; dU = 2; sh = 3; }
        int pc = __builtin_popcount(b); if (pc > 1) continue;
        int U2 = U + dU, K2 = Kb + sh;
        if (K2 > FL[U2]) continue;
        if (K2 > 75000) { fprintf(stderr, "K_bits > 75000\n"); exit(4); }
        S->path[m] = c; S->bpath[m] = b;
        u128 tl = zl + (b ? (P128[U] << __builtin_ctz(b)) : 0);
        u128 ul = (c == 0) ? (tl >> 1) : (((u128)(c == 1 ? 3 : 9) * tl + (u128)(__int128)CC[c]) >> sh);
        int v2 = v - sh;
        if (pc == 0) { shell(S, r, m + 1, U2, K2, ul, v2); continue; }
        if (m + 1 < MCAP) {
            visit(S, m + 1, KMAX);
            if (ffl128(S, m + 1, U2, K2, ul, v2)) continue;
            big u = replay(S, r, m + 1); S->ffl128fb++; ff(S, m + 1, U2, K2, u); continue;
        }
        { big u = replay(S, r, m + 1); dfs(S, m + 1, U2, K2, &u, KMAX); }
    }
}
static void dfs(stats *S, int m, int U, int Kb, const big *z, int w) {
    if (COLLECT && m == D0) {
        if (nFR == capFR) { capFR = capFR ? 2 * capFR : 1024; FR = realloc(FR, capFR * sizeof(fnode)); }
        FR[nFR].m = m; FR[nFR].U = U; FR[nFR].w = w; FR[nFR].Kb = Kb; FR[nFR].z = *z; memcpy(FR[nFR].path, S->path, sizeof(int) * m); nFR++;
        return;
    }
    visit(S, m, w);
    if (!NOFF && w == KMAX && !COLLECT) { ff(S, m, U, Kb, *z); return; }
    if (m >= MCAP) { S->capped++; return; }
    uint64_t z8 = z->l[0] & 7, ipu = (U & 1) ? 3 : 1;     /* 3^U mod 8 is 1 or 3, its own inverse */
    for (int c = 0; c < 4; c++) {
        uint64_t b; int dU, sh;
        if (c == 0) { b = z8 & 1; dU = 0; sh = 1; }
        else if (c == 1) { b = ((1 + 8 - z8) * ipu) & 3; dU = 1; sh = 2; }
        else { b = (((c == 2 ? 3 : 7) + 8 - z8) * ipu) & 7; dU = 2; sh = 3; }
        int w2 = w + __builtin_popcountll(b);
        if (w2 > KMAX) continue;                         /* prefilter from z & 7 and 3^U mod 8 only */
        int U2 = U + dU, K2 = Kb + sh;
        if (K2 > FL[U2]) continue;                       /* exact pure-cone test */
        if (K2 > 75000) { fprintf(stderr, "K_bits > 75000\n"); exit(4); }
        if (!NOFF && w2 == KMAX && m + 1 < MCAP) {
            uint64_t tl = z->l[0] + PU[U].l[0] * b, ul; int v;    /* (z + 3^U b) mod 2^64, exact */
            if (c == 0) { ul = tl >> 1; v = 63; } else { ul = ((c == 1 ? 3 : 9) * tl + (uint64_t)CC[c]) >> sh; v = 64 - sh; }
            S->path[m] = c; visit(S, m + 1, KMAX);
            if (ffl(S, m + 1, U2, K2, ul, v)) continue;
            /* fallback: build the child exactly and walk with big integers (the child itself is already visited) */
            int n = PLEN[U2 + 2] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
            big t = *z; big pb; mul_add_n(&pb, &PU[U], b, 0, n); add_n(&t, &pb, n); big u;
            if (c == 0) { u = t; shr_n(&u, 1, n); } else { mul_addc(&u, &t, c == 1 ? 3 : 9, CC[c], n); shr_n(&u, sh, n); }
            ff(S, m + 1, U2, K2, u); continue;
        }
        int n = PLEN[U2 + 2] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        big t = *z;
        if (b) { big pb; if ((b & (b - 1)) == 0) { int s = __builtin_ctzll(b); pb = PU[U]; if (s) { /* shift left by s */
                      for (int i = n - 1; i > 0; i--) pb.l[i] = (pb.l[i] << s) | (pb.l[i - 1] >> (64 - s)); pb.l[0] <<= s; } }
                 else mul_add_n(&pb, &PU[U], b, 0, n);
                 add_n(&t, &pb, n); }
        big u;
        if (c == 0) { u = t; shr_n(&u, 1, n); }
        else { mul_addc(&u, &t, c == 1 ? 3 : 9, CC[c], n); if (u.l[0] & ((1u << sh) - 1)) { fprintf(stderr, "not divisible\n"); exit(3); } shr_n(&u, sh, n); }
        S->path[m] = c;
        if (!NOFF && !COLLECT && KMAX >= 1 && w2 == KMAX - 1 && m + 1 < MCAP) {
            root_t rt; rt.z = u; rt.m = m + 1; rt.U = U2; rt.Kb = K2; S->shroots++;
            shell(S, &rt, m + 1, U2, K2, lo128(&u), SHELLV); continue;
        }
        dfs(S, m + 1, U2, K2, &u, w2);
    }
}
int main(int argc, char **argv) {
    KMAX = atoi(argv[1]); MCAP = atoi(argv[2]); D0 = atoi(argv[3]); NOFF = argc > 4 ? atoi(argv[4]) : 0;
    memset(&PU[0], 0, sizeof(big)); PU[0].l[0] = 1; PLEN[0] = 1; FL[0] = 0;
    for (int i = 1; i < 2 * MMAX + 8; i++) {
        int n = PLEN[i - 1] + 1; if (n > NL) n = NL;
        unsigned __int128 c = 0; for (int j = 0; j < NL; j++) { c += (unsigned __int128)PU[i - 1].l[j] * 3; PU[i].l[j] = (uint64_t)c; c >>= 64; }
        if (c) { PLEN[i] = 99; FL[i] = FL[i - 1]; continue; }   /* beyond NL limbs: unusable (guarded by the limb check) */
        int L = NL; while (L > 1 && !PU[i].l[L - 1]) L--; PLEN[i] = L;
        FL[i] = 64 * (L - 1) + 63 - __builtin_clzll(PU[i].l[L - 1]);   /* bitlength - 1 = floor(i log2 3) */
        (void)n;
    }
    P128[0] = 1; for (int i = 1; i < 2 * MMAX + 8; i++) P128[i] = P128[i - 1] * 3;
    for (int t = 0; t < NT; t++) { memset(&ST[t], 0, sizeof(stats)); for (int i = 0; i <= MMAX; i++) ST[t].emin[i] = 1 << 30; for (int i = 0; i < 256; i++) ST[t].maxd_w[i] = -1; }
    big z; memset(&z, 0, sizeof z);
    double t0 = omp_get_wtime();
    COLLECT = 1; dfs(&ST[0], 0, 0, 0, &z, 0); COLLECT = 0;
    fprintf(stderr, "frontier at depth %d: %ld nodes\n", D0, nFR);
    /* resumable sharding: CHUNKS = n, CHUNK = i processes frontier nodes with index = i mod n; the pre-frontier nodes are counted in chunk 0 only */
    int NCH = getenv("CHUNKS") ? atoi(getenv("CHUNKS")) : 1, ICH = getenv("CHUNK") ? atoi(getenv("CHUNK")) : 0;
    if (ICH != 0) { memset(&ST[0], 0, sizeof(stats)); for (int i = 0; i <= MMAX; i++) ST[0].emin[i] = 1 << 30; for (int i = 0; i < 256; i++) ST[0].maxd_w[i] = -1; }
    /* straggler control: frontier nodes of this chunk with weight <= WH (the heavy subtrees) are expanded serially to depth D1
       (same COLLECT semantics as the first frontier) and their depth-D1 nodes join the parallel work list */
    int WH = getenv("WH") ? atoi(getenv("WH")) : -1, D1 = getenv("D1") ? atoi(getenv("D1")) : D0;
    fnode *FR1 = FR; long n1 = nFR; long *work = malloc(sizeof(long) * (nFR + 1)); long nw = 0; fnode *SUB = 0; long nSUB = 0;
    if (WH >= 0 && D1 > D0) {
        FR = 0; nFR = 0; capFR = 0; COLLECT = 1; int D0save = D0; D0 = D1;
        for (long i = 0; i < n1; i++) { if (i % NCH != ICH || FR1[i].w > WH) continue;
            memcpy(ST[0].path, FR1[i].path, sizeof(int) * FR1[i].m); dfs(&ST[0], FR1[i].m, FR1[i].U, FR1[i].Kb, &FR1[i].z, FR1[i].w); }
        COLLECT = 0; D0 = D0save; SUB = FR; nSUB = nFR; FR = FR1; nFR = n1;
    }
    for (long i = 0; i < n1; i++) if (i % NCH == ICH && !(WH >= 0 && D1 > D0 && FR1[i].w <= WH)) work[nw++] = i;
    fprintf(stderr, "chunk %d: %ld light frontier nodes, %ld heavy-split nodes at depth %d\n", ICH, nw, nSUB, D1);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long q = 0; q < nw + nSUB; q++) {
        fnode *F = q < nw ? &FR1[work[q]] : &SUB[q - nw];
        int t = omp_get_thread_num(); stats *S = &ST[t];
        memcpy(S->path, F->path, sizeof(int) * F->m);
        dfs(S, F->m, F->U, F->Kb, &F->z, F->w);
    }
    if (0)
    for (long i = 0; i < nFR; i++) {
        if (i % NCH != ICH) continue;
        int t = omp_get_thread_num(); stats *S = &ST[t];
        memcpy(S->path, FR[i].path, sizeof(int) * FR[i].m);
        dfs(S, FR[i].m, FR[i].U, FR[i].Kb, &FR[i].z, FR[i].w);
    }
    double dt = omp_get_wtime() - t0;
    static stats M; memset(&M, 0, sizeof M); for (int i = 0; i <= MMAX; i++) M.emin[i] = 1 << 30; for (int i = 0; i < 256; i++) M.maxd_w[i] = -1;
    for (int t = 0; t < NT; t++) {
        stats *S = &ST[t];
        for (int i = 0; i <= MMAX; i++) { M.cnt_m[i] += S->cnt_m[i]; if (S->emin[i] < M.emin[i]) M.emin[i] = S->emin[i]; }
        for (int i = 0; i < 256; i++) { M.cnt_w[i] += S->cnt_w[i]; if (S->maxd_w[i] > M.maxd_w[i]) M.maxd_w[i] = S->maxd_w[i]; }
        M.capped += S->capped; M.shnodes += S->shnodes; M.shroots += S->shroots; M.shfb += S->shfb; M.ffl128 += S->ffl128; M.ffl128fb += S->ffl128fb; M.ffnodes += S->ffnodes; M.fflow += S->fflow; M.ffbig += S->ffbig; if (S->maxlimb > M.maxlimb) M.maxlimb = S->maxlimb;
        if (S->deepm > M.deepm || (S->deepm == M.deepm && S->deepw < M.deepw)) { M.deepm = S->deepm; M.deepw = S->deepw; memcpy(M.deep, S->deep, sizeof(int) * S->deepm); }
    }
    unsigned long long tot = 0; for (int w = 0; w <= KMAX; w++) tot += M.cnt_w[w];
    printf("chunk %d of %d  frontier %ld\n", ICH, NCH, nFR);
    printf("twoshell344 shell nodes %llu roots %llu shell fallbacks %llu walks128 %llu walk128 fallbacks %llu\n", M.shnodes, M.shroots, M.shfb, M.ffl128, M.ffl128fb);
    printf("fastcone328 KMAX %d MCAP %d D0 %d fastforward %s threads %d  pure cone exact (FL table)  capped %llu  ffnodes %llu (low-word walks %llu, big walks %llu)  maxlimbs %d  wall %.1f s  rate %.1f M nodes/s\n",
           KMAX, MCAP, D0, NOFF ? "OFF" : "ON", omp_get_max_threads(), M.capped, M.ffnodes, M.fflow, M.ffbig, M.maxlimb, dt, tot / dt / 1e6);
    unsigned long long cum = 0; int emx = -1;
    printf("# K  nodes_w=K  nodes_<=K  Emax(K)\n");
    for (int w = 0; w <= KMAX; w++) { cum += M.cnt_w[w]; if (M.maxd_w[w] > emx) emx = M.maxd_w[w]; printf("W %d %llu %llu %d\n", w, M.cnt_w[w], cum, emx); }
    printf("# m  nodes  emin(m)\n");
    for (int m = 0; m <= M.deepm; m++) printf("M %d %llu %d\n", m, M.cnt_m[m], M.emin[m]);
    printf("deepest m = %d weight %d word ", M.deepm, M.deepw);
    for (int i = 0; i < M.deepm; i++) putchar("HSLl"[M.deep[i]]);
    printf("\n");
    return 0;
}
