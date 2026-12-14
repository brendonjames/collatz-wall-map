/* Build 408: walk128_408.c = walk128_374.c (copied) + an iterative weight-(KMAX-1) chain (env CHAIN=0 turns it off; CHAIN=2 adds the
   12-step jump on the chain's big integer).  Every chain node is visited exactly as the recursive dfs would visit it, and every
   costly child launches the same weight-KMAX walk; only the recursion, the per-node big copy and (CHAIN=2) the per-step big arithmetic go.
   Build 374 header: walk128_374.c = Build 345's jump engine + a JUMP4 tier (12 -> 4 -> 1) + 127-bit walk entry (low two limbs).
   JUMP4: T^4(16q + r) = 3^u4(r) q + T^4(r); guard REQ4[r] = max_{1<=s<=4}(s - FL[u_s]) (same superadditivity proof).
   Counters: jumps12, jumps4, singles, big fallbacks.  Env NOJ4=1 turns the tier off, V64=1 restores the 63-bit entry.
   Build 345 header: the 345 jump engine = Build 329's cone engine + the JUMP12 table walk + O(1) walk bookkeeping.
   JUMP12: for r = z mod 2^12 the next 12 parity steps are fixed: T^12(2^12 q + r) = 3^u12(r) q + T^12(r).  Slack guard (PROVED):
   REQ[r] = max_{1<=s<=12} (s - FL[u_s(r)]); FL is superadditive (floor(a)+floor(b) <= floor(a+b)), so FL[U] - t >= REQ[r] puts all
   12 steps inside the pure cone.  The walk runs on z mod 2^128 (validity tracked), jumps 12 steps when the guard holds and >= 13
   valid bits remain, else steps singly with the exact FL test.  Walk nodes are booked with a difference array (per-depth counts),
   and the walk's letters are regenerated only when it sets a new deepest record.
   Build 329 header follows.
   Build 329: exhaust the weight-capped pure excursion cone of the 3x+1 map T (x/2 on even, (3x+1)/2 on odd).
   Node = parity word W of length t: residue r_W < 2^t, state z = T^t(r_W) exact, U = number of odd steps, weight w = S2(r_W).
   T^t(r_W + 2^t b) = z + 3^U b, so the D child reads b = z mod 2 and the U child reads b = 1 - (z mod 2): one child is free, the other
   costs one bit, at every node.  Cone (pure, = the 2^38 floor cone for t < 301,994): keep a node iff 3^U >= 2^t, tested exactly with
   FL[U] = floor(U log2 3).  Exhaust every node with w <= KMAX.
   Fast-forward at w == KMAX: only the free child is allowed, and it is T applied to the integer z (the seed's own orbit).  The walk
   runs on z mod 2^64 with tracked validity (1 bit per step), falling back to exact multi-limb arithmetic when validity runs out.
   Usage: walk128_374 KMAX MCAP D0 [noff] [nojump]  */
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
typedef unsigned __int128 u128;
static uint64_t T12[4096]; static int U12[4096], REQ[4096]; static uint64_t T4[16]; static int U4[16], REQ4[16]; static int NOJ4 = 0, V64 = 0; static char L12[4096][12]; static u128 P3[64]; static int NOJUMP = 0; static uint16_t PAT12[4096]; static int FAST = 1;
typedef struct { unsigned long long cnt_w[64], scans, jumpsx, capped, ffnodes, fflow, ffbig, jumps, singles, jumps4, bigjumps, bigjumps4, bigsingles; long long *dif; unsigned long long *cnt_m; int *emin; int maxd_w[64]; char *path, *deep; int deepw, deepm; } stats;
static stats ST[NT];
static inline void mul3p1_shr(big *z, int n){ unsigned __int128 c = 1; for (int i = 0; i < n; i++){ c += (unsigned __int128)z->l[i] * 3; z->l[i] = (uint64_t)c; c >>= 64; }
    if (c) { fprintf(stderr, "overflow\n"); exit(2); } for (int i = 0; i < n - 1; i++) z->l[i] = (z->l[i] >> 1) | (z->l[i + 1] << 63); z->l[n - 1] >>= 1; }
static inline void shr1(big *z, int n){ for (int i = 0; i < n - 1; i++) z->l[i] = (z->l[i] >> 1) | (z->l[i + 1] << 63); z->l[n - 1] >>= 1; }
static inline void addp(big *z, const big *p, int n){ unsigned __int128 c = 0; for (int i = 0; i < n; i++){ c += (unsigned __int128)z->l[i] + p->l[i]; z->l[i] = (uint64_t)c; c >>= 64; } if (c) { fprintf(stderr, "overflow2\n"); exit(2); } }
static inline void visit(stats *S, int t, int w){
    S->cnt_m[t]++; S->cnt_w[w]++; if (w < S->emin[t]) S->emin[t] = w; if (t > S->maxd_w[w]) S->maxd_w[w] = t;
    if (t > S->deepm || (t == S->deepm && w < S->deepw)) { S->deepm = t; S->deepw = w; memcpy(S->deep, S->path, t); } }
static void ffbig(stats *S, int t, int U, big z){
    S->ffbig++; int t0 = t; big z0 = z;
    for (;;){
        if (t >= MCAP) { S->capped++; break; }
        int r = (int)(z.l[0] & 4095);
        if (!NOJUMP && t + 12 < MCAP && FL[U] - t >= REQ[r]){
            int u = U12[r], n = PLEN[U + u + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
            for (int i = 0; i < n - 1; i++) z.l[i] = (z.l[i] >> 12) | (z.l[i + 1] << 52); z.l[n - 1] >>= 12;
            unsigned __int128 c = T12[r]; uint64_t m = (uint64_t)P3[u];
            for (int i = 0; i < n; i++){ c += (unsigned __int128)z.l[i] * m; z.l[i] = (uint64_t)c; c >>= 64; }
            if (c) { fprintf(stderr, "overflow3\n"); exit(2); }
            t += 12; U += u; S->bigjumps++; continue; }
        int r4 = (int)(z.l[0] & 15);
        if (!NOJUMP && !NOJ4 && t + 4 < MCAP && FL[U] - t >= REQ4[r4]){
            int u = U4[r4], n = PLEN[U + u + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
            for (int i = 0; i < n - 1; i++) z.l[i] = (z.l[i] >> 4) | (z.l[i + 1] << 60); z.l[n - 1] >>= 4;
            unsigned __int128 c = T4[r4]; uint64_t m = (uint64_t)P3[u];
            for (int i = 0; i < n; i++){ c += (unsigned __int128)z.l[i] * m; z.l[i] = (uint64_t)c; c >>= 64; }
            if (c) { fprintf(stderr, "overflow4\n"); exit(2); }
            t += 4; U += u; S->bigjumps4++; continue; }
        int odd = z.l[0] & 1, U2 = U + odd;
        if (t + 1 > FL[U2]) break;
        int n = PLEN[U2 + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        if (odd) mul3p1_shr(&z, n); else shr1(&z, n);
        t++; U = U2; S->bigsingles++;
    }
    int j = t - t0;
    if (j){ S->dif[t0 + 1]++; S->dif[t + 1]--; S->cnt_w[KMAX] += j; if (t > S->maxd_w[KMAX]) S->maxd_w[KMAX] = t;
        if (t > S->deepm || (t == S->deepm && KMAX < S->deepw)) { int UU = U - 0; (void)UU; big y = z0; int Uy = 0; (void)Uy;
            for (int i = t0; i < t; i++){ int odd = y.l[0] & 1; S->path[i] = odd ? 'U' : 'D'; if (odd) mul3p1_shr(&y, NL - 1); else shr1(&y, NL); }
            S->deepm = t; S->deepw = KMAX; memcpy(S->deep, S->path, t); } }
    S->ffnodes += j; }
static int fflow(stats *S, int t, int U, u128 zl0, int v){   /* zl0 = z mod 2^v (v <= 127) */
    u128 zl = zl0; int tt = t, UU = U;
    for (;;){
        if (tt >= MCAP) return 0;
        if (!NOJUMP && v >= 13 && tt + 12 < MCAP){
            int r = (int)(zl & 4095);
            if (FL[UU] - tt >= REQ[r]) { zl = (zl >> 12) * P3[U12[r]] + T12[r]; v -= 12; tt += 12; UU += U12[r]; S->jumps++; continue; }
            if (FAST){   /* Build 408 exit scan: the next 12 parities are PAT12[r]; test each step exactly against FL, no arithmetic on zl */
                unsigned pat = PAT12[r]; int s, u = 0, dead = 0;
                for (s = 1; s <= 12; s++){ u += (pat >> (s - 1)) & 1; if (tt + s > FL[UU + u]) { dead = 1; break; } }
                if (dead) { tt += s - 1; S->scans++; break; }
                zl = (zl >> 12) * P3[U12[r]] + T12[r]; v -= 12; tt += 12; UU += U12[r]; S->jumpsx++; continue; } }
        if (!NOJUMP && !NOJ4 && v >= 5 && tt + 4 < MCAP){
            int r = (int)(zl & 15);
            if (FL[UU] - tt >= REQ4[r]) { zl = (zl >> 4) * P3[U4[r]] + T4[r]; v -= 4; tt += 4; UU += U4[r]; S->jumps4++; continue; } }
        if (v < 2) return 0;
        int odd = (int)(zl & 1), U2 = UU + odd;
        if (tt + 1 > FL[U2]) break;
        zl = odd ? (3 * zl + 1) >> 1 : zl >> 1; v--; tt++; UU = U2; S->singles++; }
    int j = tt - t;
    if (j){ S->dif[t + 1]++; S->dif[tt + 1]--; S->cnt_w[KMAX] += j; if (tt > S->maxd_w[KMAX]) S->maxd_w[KMAX] = tt;
        if (tt > S->deepm || (tt == S->deepm && KMAX < S->deepw)) { u128 y = zl0; for (int i = t; i < tt; i++){ int odd=(int)(y&1); S->path[i]=odd?'U':'D'; y = odd?(3*y+1)>>1:y>>1; }
            S->deepm = tt; S->deepw = KMAX; memcpy(S->deep, S->path, tt); } }
    S->ffnodes += j; S->fflow++; return 1; }
#define FZ 6
typedef struct { int t, U, w; uint64_t z[FZ]; char path[160]; } fnode;
static long gFR = 0; static int NCH = 1, ICH = 0, NOFILTER = 0;
static fnode *FR; static long nFR = 0, capFR = 0; static int COLLECT = 0;

static int CHAIN = 1;
/* weight KMAX-1 chain: node (t, U, z) has the free child = the actual T step of z (weight stays KMAX-1) and the costly child
   (weight KMAX, z + 3^U) which is a fast-forward walk.  Recursion order in dfs: c = 0 (D) first, then c = 1 (U); the free child is
   c = z mod 2.  The iterative loop keeps exactly that order for the costly child when it comes first (z odd: costly D, then free U);
   when the free child comes first (z even) the costly U-child walk is deferred and replayed in reverse order after the chain ends,
   which is the recursive order.  Deferred entries keep (t, U2, low 128 bits) and fall back to a recomputation of z for big walks. */
typedef struct { int t, U; u128 ul; } defer_t;
static void costly(stats *S, int t, int U, const big *z, int c, int n){
    int U2 = U + c; u128 y, ul; int v0;
    y = ((u128)z->l[1] << 64 | z->l[0]) + ((u128)PU[U].l[1] << 64 | PU[U].l[0]); ul = c ? (3 * y + 1) >> 1 : y >> 1; v0 = 127;
    S->path[t] = c ? 'U' : 'D'; visit(S, t + 1, KMAX);
    if (fflow(S, t + 1, U2, ul, v0)) return;
    big u; memcpy(u.l, z->l, n * 8); if (n < NL) memset(u.l + n, 0, (NL - n) * 8); addp(&u, &PU[U], n); if (c) mul3p1_shr(&u, n); else shr1(&u, n);
    ffbig(S, t + 1, U2, u); }
static void dfs(stats *S, int t, int U, const big *z, int w);
static void chain(stats *S, int t, int U, const big *z0, int w){
    big z = *z0; int t0 = t, U0 = U;
    /* deferred costly children (z even at that node): need z at that node for a possible big fallback, so store z when rare? store all
       (t, U) and recompute z by replaying the chain from z0 for the rare big fallback */
    static __thread int *dT = 0, *dU = 0; static __thread int cap = 0; int nd = 0;
    for (;;){
        visit(S, t, w);
        if (t >= MCAP) { S->capped++; break; }
        int zo = z.l[0] & 1;
        /* costly child c = 1 - zo (b = 1, weight KMAX); free child c = zo */
        int cc = 1 - zo, Uc = U + cc;
        int costly_ok = (t + 1 <= FL[Uc]) && (t + 1 < MCAP);
        if (costly_ok && cc == 0){ int n = PLEN[Uc + 1] + 1; costly(S, t, U, &z, 0, n); }
        else if (costly_ok){ if (nd == cap){ cap = cap ? 2 * cap : 1024; dT = realloc(dT, cap * sizeof(int)); dU = realloc(dU, cap * sizeof(int)); } dT[nd] = t; dU[nd] = U; nd++; }
        else if (t + 1 <= FL[Uc] && !(t + 1 < MCAP)) { /* costly child exists but MCAP stops the walk: recursive dfs would visit it via dfs (capped) */
            big u; int n = PLEN[Uc + 1] + 1; memcpy(u.l, z.l, n * 8); if (n < NL) u.l[n] = 0; addp(&u, &PU[U], n); if (cc) mul3p1_shr(&u, n); else shr1(&u, n);
            S->path[t] = cc ? 'U' : 'D'; dfs(S, t + 1, Uc, &u, KMAX); }
        int Uf = U + zo;
        if (t + 1 > FL[Uf]) break;
        int n = PLEN[Uf + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        if (n < NL) z.l[n] = 0;
        if (zo) mul3p1_shr(&z, n); else shr1(&z, n);
        S->path[t] = zo ? 'U' : 'D'; t++; U = Uf; }
    /* replay deferred costly U-children in reverse order (recursive order: they come after the whole deeper chain).
       z at each deferred node is recomputed by one forward replay of the free steps from z0; the chain's own letters are restored
       into S->path from a local copy before each launch (walks launched in between overwrite S->path beyond their own t). */
    if (nd){
        big *zs = malloc((size_t)nd * sizeof(big)); int k = 0; big y = *z0; int Uy = U0;
        char *cp = malloc(t - t0 + 1); memcpy(cp, S->path + t0, 0);
        for (int tt = t0; k < nd; tt++){
            if (tt == dT[k]) { zs[k] = y; k++; if (k == nd) break; }
            int o = y.l[0] & 1; cp[tt - t0] = o ? 'U' : 'D';
            int Uf = Uy + o, n = PLEN[Uf + 1] + 1; if (n < NL) y.l[n] = 0;
            if (o) mul3p1_shr(&y, n); else shr1(&y, n); Uy = Uf; }
        for (int i = nd - 1; i >= 0; i--){
            int ti = dT[i]; memcpy(S->path + t0, cp, ti - t0);
            int n = PLEN[dU[i] + 2] + 1; if (n > NL) n = NL;
            costly(S, ti, dU[i], &zs[i], 1, n); }
        free(zs); free(cp); }
}

/* CHAIN=2: the weight-(KMAX-1) chain on a 192-bit register window.  The chain's free steps are the plain T-orbit of z, so the
   window (z mod 2^192) is stepped in registers and the big integer lags behind, catching up by one exact 12-step table jump
   (T^12(2^12 q + r) = 3^u q + T^12(r), valid for every z, no cone guard needed) every 12 chain steps.  Every costly child walk
   starts from the window's low 128 bits (identical entry to costly()); only when a walk outruns its 127 valid bits is the exact
   big z at that node materialised (lagging big + < 12 exact steps, or a forward replay from the chain root for deferred ones). */
typedef struct { int t, U; u128 zl; } dfr2;
static inline int costly_lo(stats *S, int t, int U, u128 zl, int c){
    u128 y = zl + ((u128)PU[U].l[1] << 64 | PU[U].l[0]), ul = c ? (3 * y + 1) >> 1 : y >> 1;
    S->path[t] = c ? 'U' : 'D'; visit(S, t + 1, KMAX);
    return fflow(S, t + 1, U + c, ul, 127); }
static void costly_big(stats *S, int t, int U, const big *z, int c){   /* the fallback half of costly() */
    int n = PLEN[U + c + 1] + 1; if (n > NL) n = NL; big u; memcpy(u.l, z->l, n * 8); if (n < NL) memset(u.l + n, 0, (NL - n) * 8);
    addp(&u, &PU[U], n); if (c) mul3p1_shr(&u, n); else shr1(&u, n); S->path[t] = c ? 'U' : 'D'; ffbig(S, t + 1, U + c, u); }
static inline void big_steps(big *y, int *Uy, int k){ for (int i = 0; i < k; i++){ int o = y->l[0] & 1, Uf = *Uy + o, n = PLEN[Uf + 1] + 1; if (n > NL) n = NL;
    if (o) mul3p1_shr(y, n); else shr1(y, n); *Uy = Uf; } }
static void chain2(stats *S, int t, int U, const big *z0, int w){
    int t0 = t, U0 = U; big zb; int n0 = PLEN[U0 + 1] + 1; if (n0 > NL) n0 = NL;
    memcpy(zb.l, z0->l, n0 * 8); if (n0 < NL) memset(zb.l + n0, 0, (NL - n0) * 8);
    int tb = t, Ub = U; uint64_t a0 = zb.l[0], a1 = zb.l[1], a2 = zb.l[2];
    static __thread dfr2 *dd = 0; static __thread int cap = 0; int nd = 0;
    for (;;){
        visit(S, t, w);
        if (t >= MCAP) { S->capped++; break; }
        int zo = a0 & 1, cc = 1 - zo, Uc = U + cc;
        if (t + 1 <= FL[Uc]){
            if (t + 1 >= MCAP){ big y = zb; int Uy = Ub; big_steps(&y, &Uy, t - tb); int n = PLEN[Uc + 1] + 1; big u = y;
                addp(&u, &PU[U], n); if (cc) mul3p1_shr(&u, n); else shr1(&u, n); S->path[t] = cc ? 'U' : 'D'; dfs(S, t + 1, Uc, &u, KMAX); }
            else if (cc == 0){ if (!costly_lo(S, t, U, (u128)a1 << 64 | a0, 0)) { big y = zb; int Uy = Ub; big_steps(&y, &Uy, t - tb); costly_big(S, t, U, &y, 0); } }
            else { if (nd == cap){ cap = cap ? 2 * cap : 1024; dd = realloc(dd, cap * sizeof(dfr2)); } dd[nd].t = t; dd[nd].U = U; dd[nd].zl = (u128)a1 << 64 | a0; nd++; } }
        int Uf = U + zo;
        if (t + 1 > FL[Uf]) break;
        S->path[t] = zo ? 'U' : 'D';
        if (zo){ u128 c = (u128)a0 * 3 + 1; uint64_t b0 = (uint64_t)c; c >>= 64; c += (u128)a1 * 3; uint64_t b1 = (uint64_t)c; c >>= 64; c += (u128)a2 * 3; uint64_t b2 = (uint64_t)c;
            a0 = (b0 >> 1) | (b1 << 63); a1 = (b1 >> 1) | (b2 << 63); a2 = b2 >> 1; }
        else { a0 = (a0 >> 1) | (a1 << 63); a1 = (a1 >> 1) | (a2 << 63); a2 >>= 1; }
        t++; U = Uf;
        if (t - tb == 12){   /* exact catch-up of the lagging big integer */
            int r = (int)(zb.l[0] & 4095), u = U12[r], n = PLEN[Ub + u + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
            for (int i = 0; i < n - 1; i++) zb.l[i] = (zb.l[i] >> 12) | (zb.l[i + 1] << 52); zb.l[n - 1] >>= 12;
            u128 c = T12[r]; uint64_t m = (uint64_t)P3[u];
            for (int i = 0; i < n; i++){ c += (u128)zb.l[i] * m; zb.l[i] = (uint64_t)c; c >>= 64; }
            if (c) { fprintf(stderr, "overflow5\n"); exit(2); }
            tb = t; Ub += u; if (Ub != U) { fprintf(stderr, "chain2 desync\n"); exit(2); }
            a0 = zb.l[0]; a1 = zb.l[1]; a2 = zb.l[2]; S->jumpsx += 0; } }
    if (nd){
        int tend = t; char *cp = malloc(tend - t0 + 1); memcpy(cp, S->path + t0, tend - t0);
        for (int i = nd - 1; i >= 0; i--){
            memcpy(S->path + t0, cp, dd[i].t - t0);
            if (!costly_lo(S, dd[i].t, dd[i].U, dd[i].zl, 1)) { big y; memcpy(y.l, zb.l, 0); memcpy(y.l, z0->l, n0 * 8); if (n0 < NL) memset(y.l + n0, 0, (NL - n0) * 8);
                int Uy = U0; big_steps(&y, &Uy, dd[i].t - t0); costly_big(S, dd[i].t, dd[i].U, &y, 1); } }
        free(cp); }
}

static void dfs(stats *S, int t, int U, const big *z, int w){
    if (COLLECT && t == D0){
        long gi = gFR++; if (!NOFILTER && gi % NCH != ICH) return;
        for (int i = FZ; i < NL; i++) if (z->l[i]) { fprintf(stderr, "frontier limbs\n"); exit(2); }
        if (nFR == capFR) { capFR = capFR ? 2 * capFR : 1024; FR = realloc(FR, capFR * sizeof(fnode)); }
        FR[nFR].t = t; FR[nFR].U = U; FR[nFR].w = w; memcpy(FR[nFR].z, z->l, FZ * 8); memcpy(FR[nFR].path, S->path, t); nFR++; return; }
    if (CHAIN && !COLLECT && !NOFF && !V64 && w == KMAX - 1 && KMAX >= 1) { if (CHAIN == 2) chain2(S, t, U, z, w); else chain(S, t, U, z, w); return; }
    visit(S, t, w);
    if (t >= MCAP) { S->capped++; return; }
    int zo = z->l[0] & 1;
    for (int c = 0; c < 2; c++){                      /* c = 0: D, c = 1: U */
        int b = c == 0 ? zo : 1 - zo, w2 = w + b, U2 = U + c;
        if (w2 > KMAX) continue;
        if (t + 1 > FL[U2]) continue;
        int n = PLEN[U2 + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        if (!NOFF && !COLLECT && w2 == KMAX && t + 1 < MCAP){
            u128 y, ul; int v0;
            if (V64) { uint64_t y6 = z->l[0] + (b ? PU[U].l[0] : 0); y = y6; ul = c ? ((3 * y + 1) & (((u128)1 << 64) - 1)) >> 1 : y >> 1; v0 = 63; }
            else { y = ((u128)z->l[1] << 64 | z->l[0]) + (b ? ((u128)PU[U].l[1] << 64 | PU[U].l[0]) : 0); ul = c ? (3 * y + 1) >> 1 : y >> 1; v0 = 127; }
            S->path[t] = c ? 'U' : 'D'; visit(S, t + 1, KMAX);
            if (fflow(S, t + 1, U2, ul, v0)) continue;
            big u; memcpy(u.l, z->l, n * 8); if (n < NL) memset(u.l + n, 0, (NL - n) * 8); if (b) addp(&u, &PU[U], n); if (c) mul3p1_shr(&u, n); else shr1(&u, n);
            ffbig(S, t + 1, U2, u); continue; }
        big u; memcpy(u.l, z->l, n * 8); if (n < NL) u.l[n] = 0; if (b) addp(&u, &PU[U], n); if (c) mul3p1_shr(&u, n); else shr1(&u, n);
        S->path[t] = c ? 'U' : 'D';
        dfs(S, t + 1, U2, &u, w2);
    } }

/* task splitting: a node with weight <= WHT and depth < DT is visited here and each child becomes its own task,
   so one heavy subtree is shared by all threads. Requires WHT <= KMAX - 2 (children then go through dfs, which owns the walk logic).
   After spawning, the node never touches the thread's path buffer again, so task switches at spawn points are harmless. */
static int WHT = -1, DT = 0;
typedef struct { int t, U, w; big z; char path[]; } tdata;
static void dfs_t(int t, int U, const big *z, int w, const char *path){
    stats *S = &ST[omp_get_thread_num()];
    memcpy(S->path, path, t);
    if (!(w <= WHT && t < DT)) { dfs(S, t, U, z, w); return; }
    visit(S, t, w);
    if (t >= MCAP) { S->capped++; return; }
    int zo = z->l[0] & 1;
    for (int c = 0; c < 2; c++){
        int b = c == 0 ? zo : 1 - zo, w2 = w + b, U2 = U + c;
        if (w2 > KMAX) continue;
        if (t + 1 > FL[U2]) continue;
        int n = PLEN[U2 + 1] + 1; if (n > NL) { fprintf(stderr, "limbs\n"); exit(2); }
        tdata *d = malloc(sizeof(tdata) + t + 2); d->t = t + 1; d->U = U2; d->w = w2;
        memcpy(d->z.l, z->l, NL * 8); if (b) addp(&d->z, &PU[U], n); if (c) mul3p1_shr(&d->z, n); else shr1(&d->z, n);
        memcpy(d->path, path, t); d->path[t] = c ? 'U' : 'D';
        #pragma omp task firstprivate(d)
        { dfs_t(d->t, d->U, &d->z, d->w, d->path); free(d); }
    } }
int main(int argc, char **argv){
    KMAX = atoi(argv[1]); MCAP = atoi(argv[2]); D0 = atoi(argv[3]); NOFF = argc > 4 ? atoi(argv[4]) : 0; NOJUMP = argc > 5 ? atoi(argv[5]) : 0;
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
    P3[0] = 1; for (int i = 1; i < 64; i++) P3[i] = P3[i - 1] * 3;
    for (int r = 0; r < 4096; r++){ uint64_t y = r; int u = 0, req = 0;
        for (int s = 1; s <= 12; s++){ int odd = y & 1; L12[r][s - 1] = odd ? 'U' : 'D'; PAT12[r] |= (uint16_t)(odd << (s - 1)); y = odd ? (3 * y + 1) >> 1 : y >> 1; u += odd; if (s - FL[u] > req) req = s - FL[u]; }
        T12[r] = y; U12[r] = u; REQ[r] = req; }
    for (int r = 0; r < 16; r++){ uint64_t y = r; int u = 0, req = 0;
        for (int s = 1; s <= 4; s++){ int odd = y & 1; y = odd ? (3 * y + 1) >> 1 : y >> 1; u += odd; if (s - FL[u] > req) req = s - FL[u]; }
        T4[r] = y; U4[r] = u; REQ4[r] = req; }
    NOJ4 = getenv("NOJ4") ? atoi(getenv("NOJ4")) : 0; CHAIN = getenv("CHAIN") ? atoi(getenv("CHAIN")) : 1; V64 = getenv("V64") ? atoi(getenv("V64")) : 0; FAST = getenv("FAST") ? atoi(getenv("FAST")) : 1;
    for (int t = 0; t < NT; t++) ST[t].dif = calloc(MMAX + 4, sizeof(long long));
    big z; memset(&z, 0, sizeof z); double t0 = omp_get_wtime();
    NCH = getenv("CHUNKS") ? atoi(getenv("CHUNKS")) : 1; ICH = getenv("CHUNK") ? atoi(getenv("CHUNK")) : 0;
    COLLECT = 1; dfs(&ST[0], 0, 0, &z, 0); COLLECT = 0;
    fprintf(stderr, "frontier at depth %d: %ld nodes (this chunk %ld)\n", D0, gFR, nFR); double tc = omp_get_wtime() - t0;
    /* resumable sharding: CHUNKS = n, CHUNK = i runs frontier nodes with index = i mod n; pre-frontier nodes are counted in chunk 0 only */
    if (ICH != 0){ stats *S = &ST[0]; memset(S->cnt_w, 0, sizeof S->cnt_w); memset(S->cnt_m, 0, (MMAX + 2) * 8); for (int i = 0; i <= MMAX + 1; i++) S->emin[i] = 1 << 30;
        for (int i = 0; i < 64; i++) S->maxd_w[i] = -1; S->deepm = 0; S->deepw = 0; S->capped = 0; }
    /* straggler control: this chunk's frontier nodes with weight <= WH are expanded serially to depth D1 (same COLLECT semantics),
       and their depth-D1 nodes join the parallel work list in place of the heavy node */
    int WH = getenv("WH") ? atoi(getenv("WH")) : -1, D1 = getenv("D1") ? atoi(getenv("D1")) : D0; long nHeavy = 0, nSub = 0;
    if (WH >= 0 && D1 > D0){
        fnode *FR1 = FR; long n1 = nFR; FR = 0; nFR = 0; capFR = 0; COLLECT = 1; NOFILTER = 1; int D0s = D0; D0 = D1;
        fnode *keep = malloc((n1 + 1) * sizeof(fnode)); long nk = 0;
        for (long i = 0; i < n1; i++){
            if (FR1[i].w > WH) { keep[nk++] = FR1[i]; continue; }
            nHeavy++; big zz; memset(&zz, 0, sizeof zz); memcpy(zz.l, FR1[i].z, FZ * 8); memcpy(ST[0].path, FR1[i].path, FR1[i].t);
            dfs(&ST[0], FR1[i].t, FR1[i].U, &zz, FR1[i].w); }
        COLLECT = 0; NOFILTER = 0; D0 = D0s; nSub = nFR;
        if (nFR + nk > capFR) { capFR = nFR + nk + 1; FR = realloc(FR, capFR * sizeof(fnode)); }
        memcpy(FR + nFR, keep, nk * sizeof(fnode)); nFR += nk; free(keep); free(FR1); }
    long nW = 0; long *WK = malloc((nFR + 1) * sizeof(long)); for (long i = 0; i < nFR; i++) WK[nW++] = i;
    printf("heavy split: WH %d D1 %d: %ld heavy nodes -> %ld nodes at depth D1\n", WH, D1, nHeavy, nSub);
    printf("chunk %d of %d: %ld frontier nodes of %ld, prefix collect %.1f s\n", ICH, NCH, nW, gFR, tc);
    WHT = getenv("WHT") ? atoi(getenv("WHT")) : -1; DT = getenv("DT") ? atoi(getenv("DT")) : 0; if (WHT > KMAX - 2) WHT = KMAX - 2;
    #pragma omp parallel
    #pragma omp single
    for (long k = 0; k < nW; k++){ long i = WK[k];
        #pragma omp task firstprivate(i)
        { big zz; memset(&zz, 0, sizeof zz); memcpy(zz.l, FR[i].z, FZ * 8); dfs_t(FR[i].t, FR[i].U, &zz, FR[i].w, FR[i].path); } }
    double dt = omp_get_wtime() - t0;
    for (int th = 0; th < NT; th++){ stats *S = &ST[th]; long long run = 0;
        for (int i = 0; i <= MMAX; i++){ run += S->dif[i]; if (run) { S->cnt_m[i] += run; if (KMAX < S->emin[i]) S->emin[i] = KMAX; } } }
    stats *M = &ST[0];
    for (int th = 1; th < NT; th++){ stats *S = &ST[th];
        for (int i = 0; i <= MMAX; i++) { M->cnt_m[i] += S->cnt_m[i]; if (S->emin[i] < M->emin[i]) M->emin[i] = S->emin[i]; }
        for (int i = 0; i < 64; i++) { M->cnt_w[i] += S->cnt_w[i]; if (S->maxd_w[i] > M->maxd_w[i]) M->maxd_w[i] = S->maxd_w[i]; }
        M->capped += S->capped; M->jumps += S->jumps; M->singles += S->singles; M->jumps4 += S->jumps4; M->bigjumps += S->bigjumps; M->bigjumps4 += S->bigjumps4; M->bigsingles += S->bigsingles; M->ffnodes += S->ffnodes; M->fflow += S->fflow; M->ffbig += S->ffbig; M->scans += S->scans; M->jumpsx += S->jumpsx;
        if (S->deepm > M->deepm || (S->deepm == M->deepm && S->deepw < M->deepw)) { M->deepm = S->deepm; M->deepw = S->deepw; memcpy(M->deep, S->deep, S->deepm); } }
    unsigned long long tot = 0; for (int w = 0; w <= KMAX; w++) tot += M->cnt_w[w];
    printf("walk128_408 chain %d fast %d (exit scans %llu, exact-pass jumps %llu) low walks: jump12 %llu jump4 %llu single %llu | big walks: %llu (jump12 %llu jump4 %llu single %llu) | jump %s tier4 %s entry %d bits\n", CHAIN, FAST, M->scans, M->jumpsx, M->jumps, M->jumps4, M->singles, M->ffbig, M->bigjumps, M->bigjumps4, M->bigsingles, NOJUMP ? "OFF" : "ON", NOJ4 ? "OFF" : "ON", V64 ? 63 : 127);
    printf("cone KMAX %d MCAP %d D0 %d fastforward %s threads %d  capped %llu  ffnodes %llu (low walks %llu, big walks %llu)  wall %.1f s  rate %.1f M nodes/s\n",
           KMAX, MCAP, D0, NOFF ? "OFF" : "ON", omp_get_max_threads(), M->capped, M->ffnodes, M->fflow, M->ffbig, dt, tot / dt / 1e6);
    unsigned long long cum = 0; int emx = -1;
    for (int w = 0; w <= KMAX; w++){ cum += M->cnt_w[w]; if (M->maxd_w[w] > emx) emx = M->maxd_w[w]; printf("W %d %llu %llu %d\n", w, M->cnt_w[w], cum, emx); }
    for (int t = 0; t <= M->deepm; t++) printf("M %d %llu %d\n", t, M->cnt_m[t], M->emin[t]);
    printf("deepest m = %d weight %d word %.*s\n", M->deepm, M->deepw, M->deepm, M->deep);
    return 0; }
