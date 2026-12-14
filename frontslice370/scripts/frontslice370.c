/* Build 370: frontslice370.c, exact frontier slicer for the weight-capped relay trees of Build 319.
   Machines (as in the 327 scanner and 319's engines):
     B32 : y=3 mod 8 -> (9y+5)/8 ; y=7 mod 8 -> (9y+9)/8          b=3, p=9
     B32P: y=3 mod 8 -> (9y+5)/8 ; y=7 mod 8 -> (9y-7)/8 (ghost 7) b=3, p=9
     B52 : y=3 mod 8 -> (25y+5)/8; y=7 mod 8 -> (25y+1)/8          b=3, p=25
     B5  : y=3 mod 4 -> (5y+1)/4 ; y=1 mod 4 -> (5y+3)/4           b=2, p=5
   Node at depth d: integer state z_d (319's convention, root z_0 = 0), weight w.  Child for letter e: digit
     t = (target_e - z_d) mod 2^b, weight + S2(t), state (p (z_d + t p^d) + off_e) / 2^b.
   LOOKAHEAD TABLE (P0.1).  For fixed depth d and r >= 1, the minimum extra weight over all 2^r continuations of r steps,
     T_r[d](x), depends only on x = z_d mod 2^(b r):  u mod 2^(b(r-1)) = ((p (x + t (p^d mod 2^(br))) + off) mod 2^(br)) >> b.
     The table must be indexed by the depth d as well (p^d mod 2^(br) changes with d): a depth-blind table is NOT exact.
   SEARCH.  Is there a depth-m node of weight <= K?  DFS to depth m - L only; at every node prune if w + T_rem[d](z) > K
     with rem = min(L, m - d); at depth m - L the answer is exact: w + T_L[d](z) <= K.  The cheaper child is tried first,
     SAT stops at the first witness, which is rebuilt digit by digit from the tables and printed (octal / base-4 digits).
   Usage: frontslice370 MACH L MLO MHI K0 [D0]   finds s_min(m) for m = MLO..MHI starting each search at K = max(K0, s_min(m-1)).
          frontslice370 MACH L M K   (single test: prints SAT/UNSAT and node count)                                          */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#include <time.h>
#define NL 10
#define DMAX 196
typedef struct { uint64_t l[NL]; } big;
static int B, P, MASKB, TGT[2]; static long OFF[2];
static big PW[DMAX + 2];
static uint64_t PWM[DMAX + 2];       /* p^d mod 2^64 */
static int L; static uint64_t MASKL;
static uint8_t *TL[DMAX + 2];        /* T_L[d], indexed by z mod 2^(bL) */
static int nlimb(int m) { int bits = (int)(m * (P == 25 ? 4.65 : (P == 9 ? 3.17 : 2.33))) + 10; int n = bits / 64 + 2; return n > NL ? NL : n; }
static void mul_small(big *d, const big *a, uint64_t m, int n) {
    unsigned __int128 c = 0;
    for (int i = 0; i < n; i++) { c += (unsigned __int128)a->l[i] * m; d->l[i] = (uint64_t)c; c >>= 64; }
    for (int i = n; i < NL; i++) d->l[i] = 0;
    if (c) { fprintf(stderr, "overflow\n"); exit(2); }
}
/* child state: (p (z + t p^d) + off) >> b, exact; only the low n limbs are live (z < 2^(64 n - 8) at this depth) */
static inline void child(big *u, const big *z, int d, int t, long off, int n) {
    unsigned __int128 c = (off >= 0) ? (uint64_t)off : 0; uint64_t carry_t = 0; int i;
    uint64_t v[NL + 1];
    for (i = 0; i < n; i++) {
        unsigned __int128 s = (unsigned __int128)PW[d].l[i] * (uint64_t)t + z->l[i] + carry_t;
        carry_t = (uint64_t)(s >> 64);
        c += (unsigned __int128)(uint64_t)s * (uint64_t)P; v[i] = (uint64_t)c; c >>= 64;
    }
    /* the carries of the t-sum and of the p-multiply must both be zero at the top */
    if (carry_t || c) { fprintf(stderr, "ovf child d %d n %d\n", d, n); exit(2); }
    if (off < 0) { uint64_t br = (uint64_t)(-off); for (i = 0; i < n && br; i++) { uint64_t o = v[i]; v[i] = o - br; br = (o < br); } if (br) { fprintf(stderr, "negative state\n"); exit(2); } }
    if (v[0] & MASKB) { fprintf(stderr, "not divisible\n"); exit(3); }
    for (i = 0; i < n - 1; i++) u->l[i] = (v[i] >> B) | (v[i + 1] << (64 - B));
    u->l[n - 1] = v[n - 1] >> B; for (i = n; i < NL; i++) u->l[i] = 0;
}
/* exact table chain: T_r[d] for r = 1..L built from T_(r-1)[d+1] */
static uint8_t *build_T(int d, int LL) {
    uint8_t *prev = NULL, *cur = NULL;
    for (int r = 1; r <= LL; r++) {
        int dd = d + LL - r;                 /* T_r at depth dd */
        uint64_t N = 1ULL << (B * r), mask = N - 1, pdm = PWM[dd] & mask;
        cur = malloc(N);
        #pragma omp parallel for schedule(static)
        for (long x = 0; x < (long)N; x++) {
            int best = 255;
            for (int e = 0; e < 2; e++) {
                uint64_t t = (uint64_t)((TGT[e] - x) & MASKB);
                uint64_t s = ((uint64_t)x + t * pdm) & mask;
                uint64_t v = ((uint64_t)P * s + (uint64_t)OFF[e]) & mask;
                int c = __builtin_popcountll(t) + (r > 1 ? prev[v >> B] : 0);
                if (c < best) best = c;
            }
            cur[x] = (uint8_t)best;
        }
        free(prev); prev = cur;
    }
    return cur;
}
static void build_TL(int d) { if (!TL[d]) TL[d] = build_T(d, L); }
static int L2 = 0, L2CUT = 0; static uint8_t *T2[DMAX + 2]; static uint64_t MASK2;
static int LF; static uint8_t *TF; static int TFd = -1; static uint64_t MASKF;
/* exact small tables for the witness rebuild (r < L at given depth): recompute T_r[d](x) by recursion on residues */
static int Tr_exact(int d, int r, uint64_t x) {     /* x = z mod 2^(b r) */
    if (r == 0) return 0;
    uint64_t mask = (r * B >= 64) ? ~0ULL : ((1ULL << (B * r)) - 1), pdm = PWM[d] & mask;
    int best = 255;
    for (int e = 0; e < 2; e++) {
        uint64_t t = (uint64_t)((TGT[e] - (long)x) & MASKB), s = (x + t * pdm) & mask, v = ((uint64_t)P * s + (uint64_t)OFF[e]) & mask;
        int c = __builtin_popcountll(t) + Tr_exact(d + 1, r - 1, v >> B); if (c < best) best = c;
    }
    return best;
}
static int K, MT; static volatile int FOUND; static unsigned long long NODES[64 * 8];   /* one cache line per thread: index tid * 8 */
static int WPATH[DMAX + 2];
static int wdig[DMAX + 2];
static void dfs(int d, const big *z, int w, int *path, int tid) {
    if (FOUND) return;
    NODES[tid * 8]++;
    int rem = MT - d;
    if (rem <= LF) {   /* exact by the final table (rem == LF) or by small recursion (rem < LF, only when MT < LF) */
        int need = (rem == LF) ? TF[z->l[0] & MASKF] : Tr_exact(d, rem, rem ? (z->l[0] & ((1ULL << (B * rem)) - 1)) : 0);
        if (w + need <= K) {
            #pragma omp critical
            { if (!FOUND) { FOUND = 1; memcpy(WPATH, path, sizeof(int) * d);
                /* rebuild the last rem digits greedily from exact residue costs */
                big zz = *z; int ww = w;
                for (int j = d; j < MT; j++) {
                    int r = MT - j; uint64_t mask = (1ULL << (B * r)) - 1; int target = Tr_exact(j, r, zz.l[0] & mask), done = 0;
                    for (int e = 0; e < 2 && !done; e++) {
                        int t = (int)((TGT[e] - (long)(zz.l[0] & MASKB)) & MASKB); big u; child(&u, &zz, j, t, OFF[e], nlimb(j + 1));
                        int c = __builtin_popcount(t) + Tr_exact(j + 1, r - 1, r > 1 ? (u.l[0] & ((1ULL << (B * (r - 1))) - 1)) : 0);
                        if (c == target) { WPATH[j] = t; ww += __builtin_popcount(t); zz = u; done = 1; }
                    }
                    if (!done) { fprintf(stderr, "rebuild failed\n"); exit(4); }
                }
                wdig[0] = ww; } }
        }
        return;
    }
    if (w + TL[d][z->l[0] & MASKL] > K) return;     /* admissible prune */
    if (L2 && rem > L2 && K - w < L2CUT && w + T2[d][z->l[0] & MASK2] > K) return;   /* second-tier deeper prune near the budget */
    int ord[2], tt[2], cc[2];
    for (int e = 0; e < 2; e++) { tt[e] = (int)((TGT[e] - (long)(z->l[0] & MASKB)) & MASKB); cc[e] = __builtin_popcount(tt[e]); }
    ord[0] = cc[0] <= cc[1] ? 0 : 1; ord[1] = 1 - ord[0];
    int n = nlimb(d + 1);
    for (int k = 0; k < 2; k++) {
        int e = ord[k]; if (w + cc[e] > K) continue;
        big u; child(&u, z, d, tt[e], OFF[e], n);
        path[d] = tt[e];
        dfs(d + 1, &u, w + cc[e], path, tid);
        if (FOUND) return;
    }
}
typedef struct { int d, w; big z; int path[40]; } fr_t;
static fr_t *FR; static long nFR, capFR;
static void collect(int d, const big *z, int w, int *path, int D0) {
    if (d == D0 || MT - d <= LF) {
        if (nFR == capFR) { capFR = capFR ? 2 * capFR : 4096; FR = realloc(FR, capFR * sizeof(fr_t)); }
        fr_t *f = &FR[nFR++]; f->d = d; f->w = w; f->z = *z; memcpy(f->path, path, sizeof(int) * d); return;
    }
    NODES[0]++;
    if (w + TL[d][z->l[0] & MASKL] > K) return;
    int n = nlimb(d + 1);
    for (int e = 0; e < 2; e++) {
        int t = (int)((TGT[e] - (long)(z->l[0] & MASKB)) & MASKB), c = __builtin_popcount(t);
        if (w + c > K) continue;
        big u; child(&u, z, d, t, OFF[e], n); path[d] = t; collect(d + 1, &u, w + c, path, D0);
    }
}
static int solve(int m, int k, int D0, unsigned long long *nodes) {
    MT = m; K = k; FOUND = 0; memset(NODES, 0, sizeof NODES); nFR = 0;
    for (int d = 0; d + L <= m; d++) build_TL(d);
    if (L2) for (int d = 0; d + L2 <= m; d++) if (!T2[d]) T2[d] = build_T(d, L2);
    if (m >= LF && TFd != m - LF) { free(TF); TF = build_T(m - LF, LF); TFd = m - LF; }
    big z; memset(&z, 0, sizeof z); int path[DMAX + 2];
    if (m <= LF) { dfs(0, &z, 0, path, 0); *nodes = NODES[0]; return FOUND; }
    collect(0, &z, 0, path, D0 < m - LF ? D0 : m - LF);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nFR; i++) {
        if (FOUND) continue;
        int tid = omp_get_thread_num() & 63; int p2[DMAX + 2]; memcpy(p2, FR[i].path, sizeof(int) * FR[i].d);
        dfs(FR[i].d, &FR[i].z, FR[i].w, p2, tid);
    }
    unsigned long long s = 0; for (int i = 0; i < 64 * 8; i++) s += NODES[i]; *nodes = s;
    return FOUND;
}
int main(int argc, char **argv) {
    const char *mach = argv[1]; L = atoi(argv[2]); LF = getenv("LF") ? atoi(getenv("LF")) : L; if (LF < L) LF = L; if (getenv("L2")) { L2 = atoi(getenv("L2")); L2CUT = getenv("L2CUT") ? atoi(getenv("L2CUT")) : 99; }
    if (!strcmp(mach, "B32"))  { B = 3; P = 9;  TGT[0] = 3; TGT[1] = 7; OFF[0] = 5; OFF[1] = 9; }
    else if (!strcmp(mach, "B32P")) { B = 3; P = 9; TGT[0] = 3; TGT[1] = 7; OFF[0] = 5; OFF[1] = -7; }
    else if (!strcmp(mach, "B52"))  { B = 3; P = 25; TGT[0] = 3; TGT[1] = 7; OFF[0] = 5; OFF[1] = 1; }
    else if (!strcmp(mach, "B5"))   { B = 2; P = 5; TGT[0] = 3; TGT[1] = 1; OFF[0] = 1; OFF[1] = 3; }
    else { fprintf(stderr, "machine?\n"); return 1; }
    MASKB = (1 << B) - 1; MASKL = (1ULL << (B * L)) - 1; MASKF = (1ULL << (B * LF)) - 1; MASK2 = L2 ? (1ULL << (B * L2)) - 1 : 0;
    memset(&PW[0], 0, sizeof(big)); PW[0].l[0] = 1; PWM[0] = 1;
    for (int i = 1; i <= DMAX + 1; i++) { if (PW[i - 1].l[NL - 1] >> 50) { memset(&PW[i], 0, sizeof(big)); PWM[i] = 0; continue; } mul_small(&PW[i], &PW[i - 1], P, NL); PWM[i] = PW[i].l[0]; }
    if (argc == 5) {
        int m = atoi(argv[3]), k = atoi(argv[4]); unsigned long long nn; double t0 = omp_get_wtime();
        int s = solve(m, k, 16, &nn);
        printf("%s L %d LF %d m %d K %d %s nodes %llu wall %.3f\n", mach, L, LF, m, k, s ? "SAT" : "UNSAT", nn, omp_get_wtime() - t0);
        if (s) { printf("witness w %d digits", wdig[0]); for (int j = 0; j < m; j++) printf(" %d", WPATH[j]); printf("\n"); }
        return 0;
    }
    int mlo = atoi(argv[3]), mhi = atoi(argv[4]), k = atoi(argv[5]), D0 = argc > 6 ? atoi(argv[6]) : 16;
    for (int m = mlo; m <= mhi; m++) {
        for (;; k++) {
            unsigned long long nn; double t0 = omp_get_wtime();
            int s = solve(m, k, D0, &nn);
            printf("m %d K %d %s nodes %llu wall %.3f\n", m, k, s ? "SAT" : "UNSAT", nn, omp_get_wtime() - t0); fflush(stdout);
            if (s) {
                printf("smin %d %d witness", m, k); for (int j = 0; j < m; j++) printf(" %d", WPATH[j]); printf("\n"); fflush(stdout);
                break;
            }
        }
    }
    return 0;
}
