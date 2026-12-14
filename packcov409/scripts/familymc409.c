/* Build 409: familymc409.c -- the shared-digit family model.
 * A family = the set of post-cut pieces descended from one fresh cell.  Piece i: phase y_i in [0,1) (left end), length l_i,
 * relative integer offset o_i (mod M = q^K).  Absolute integer part = I_ref + o_i, with I_ref = D mod q the family's ONE digit.
 * One step (PROVED identity, see build409.md E1.1):  lambda (I + y) = [I_ref + floor(I_ref/q)] + [o + floor((D+o)/q)] + d/q + lambda y,
 *   d = (D + o) mod q.  The new reference digit D' is unknown -> drawn fresh uniform (the only randomness of the family).
 * A daughter [lo, hi] of the stretched piece [d/q + lambda y, d/q + lambda y + lambda l] gets
 *   o' = o + floor((D+o)/q) + floor(lo)  (mod M),   y' = lo - floor(lo),   l' = hi - lo.
 * floor((D+o)/q) mod q^K needs o mod q^(K+1): its top digit is unknown and is drawn fresh, ONE draw per parent piece (shared by
 * that parent's daughters, which really do share it).  So K is the number of steps a pair of pieces remembers its exact relative
 * offset.  K = 0 is the independent-digit model of Build 375 (every piece draws its own digit every step).
 * Measurements, pooled over all families and steps (each step: the q common shifts D are enumerated exactly):
 *   shared  = Var_D( sum_i S_i(D) ),  indep = sum_i Var_D( S_i(D) ),  width H = sum_i l_i   ->  sigma^2 = shared / H, etc.
 *   genealogy: at sampled steps of families with >= NMIN pieces, sum_{i<j} 2 Cov_D(S_i, S_j) binned by the age of the pair's last
 *   common ancestor (steps since the split that separated their lineages).
 *   survival: x P(T > x) for the family lifetime T.
 * usage: familymc409 p s a K NFAM TMAX seed [genealogy_every]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef unsigned __int128 u128;
static int P, Q, A, K; static double LAM, GL, GR; static u128 MOD, TOPQ;   /* MOD = q^K, TOPQ = q^(K-1) */
static uint64_t rs[2];
static inline uint64_t rnd(void){ uint64_t s1 = rs[0]; const uint64_t s0 = rs[1]; rs[0] = s0; s1 ^= s1 << 23; rs[1] = s1 ^ s0 ^ (s1 >> 17) ^ (s0 >> 26); return rs[1] + s0; }
static inline int rdig(void){ return (int)(rnd() % (uint64_t)Q); }
typedef struct { double y, l; u128 o; int node; } piece;
typedef struct { int parent, depth, born; } tnode;
static piece *pc, *nx; static long npc, cap;
static tnode *tn; static long ntn, tcap;
static int newnode(int parent, int born){ if (ntn == tcap){ tcap = tcap ? 2 * tcap : 4096; tn = realloc(tn, tcap * sizeof(tnode)); }
    tn[ntn].parent = parent; tn[ntn].depth = parent >= 0 ? tn[parent].depth + 1 : 0; tn[ntn].born = born; return (int)ntn++; }
/* surviving length of [u, u+L] */
static double surv(double u, double L){ double e = u + L, tot = 0; for (int k = -1; k <= 3; k++){ double lo = u > k + GR ? u : k + GR, hi = e < k + 1 + GL ? e : k + 1 + GL; if (hi > lo) tot += hi - lo; } return tot; }
/* daughters of [b, b+L] (b >= 0): closed survivors of [b, b+L] minus the open gaps (k + a/p, k + (a+1)/p) */
static int cut(double b, double L, double *lo, double *hi){
    int n = 0; double cur = b, e = b + L; int k = (int)floor(b) - 1;
    for (; k <= (int)floor(e) + 1; k++){ double g0 = k + GL, g1 = k + GR; if (g1 <= cur || g0 >= e) continue;
        if (g0 >= cur) { lo[n] = cur; hi[n] = g0; n++; } if (g1 > cur) cur = g1; }
    if (cur <= e) { lo[n] = cur; hi[n] = e; n++; }
    return n; }
#define NB 10
static const int BIN_EDGE[NB] = {1, 2, 3, 4, 6, 8, 16, 32, 64, 1 << 30};   /* LCA age bins: 1, 2, 3, 4, 5-6, 7-8, 9-16, 17-32, 33-64, >64 */
static int binof(int age){ for (int b = 0; b < NB; b++) if (age <= BIN_EDGE[b]) return b; return NB - 1; }
int main(int argc, char **argv){
    P = atoi(argv[1]); int s = atoi(argv[2]); A = atoi(argv[3]); K = atoi(argv[4]); long NFAM = atol(argv[5]); int TMAX = atoi(argv[6]);
    uint64_t seed = strtoull(argv[7], 0, 10); int GEV = argc > 8 ? atoi(argv[8]) : 0; int NMIN = 40;
    Q = 1 << s; LAM = (double)P / Q; GL = (double)A / P; GR = (double)(A + 1) / P;
    rs[0] = seed * 0x9E3779B97F4A7C15ULL + 1; rs[1] = seed ^ 0xD1B54A32D192ED03ULL; for (int i = 0; i < 20; i++) rnd();
    MOD = 1; for (int i = 0; i < K; i++) MOD *= Q; TOPQ = K >= 1 ? MOD / Q : 1;
    double VS = 0, VI = 0, W = 0, RE = 0; long steps_meas = 0;
    double gcov[NB] = {0}, gvar = 0, gshared = 0; long gpairs[NB] = {0}, gsnaps = 0;
    long *alive = calloc(TMAX + 2, sizeof(long)); long nsurv_end = 0;
    double *Sd = malloc(sizeof(double) * Q), *SdAll = 0; long sdcap = 0;
    for (long f = 0; f < NFAM; f++){
        npc = 0; ntn = 0;
        if (cap < 16){ cap = 1 << 16; pc = malloc(cap * sizeof(piece)); nx = malloc(cap * sizeof(piece)); }
        /* fresh cell: x0 in [xi/q, (xi+1)/q], phase j/q, then the t = 0 cut */
        { int j = rdig(); double lo[8], hi[8]; int n = cut((double)j / Q, 1.0 / Q, lo, hi); int root = newnode(-1, 0);
          for (int i = 0; i < n; i++){ pc[npc].y = lo[i] - floor(lo[i]); pc[npc].l = hi[i] - lo[i]; pc[npc].o = (u128)(rdig()) % (MOD ? MOD : 1); if (K == 0) pc[npc].o = 0;
              pc[npc].node = n > 1 ? newnode(root, 0) : root; npc++; } }
        int t;
        for (t = 0; t < TMAX && npc > 0; t++){
            alive[t]++;
            int D = rdig();
            /* measure the one-step shared/independent variance at this state (enumerate the q digits) */
            { double H = 0, vi = 0; for (int dd = 0; dd < Q; dd++) Sd[dd] = 0;
              int do_gen = GEV > 0 && npc >= NMIN && (t % GEV) == 0;
              if (do_gen && sdcap < npc * Q){ sdcap = npc * Q * 2; SdAll = realloc(SdAll, sdcap * sizeof(double)); }
              for (long i = 0; i < npc; i++){ double m = 0, m2 = 0; int oq = K == 0 ? rdig() : (int)(pc[i].o % Q);
                  for (int dd = 0; dd < Q; dd++){ int d = (dd + oq) % Q; double b = LAM * pc[i].y + (double)d / Q; double u = b - floor(b);
                      double sv = surv(u, LAM * pc[i].l); Sd[dd] += sv; m += sv; m2 += sv * sv; if (do_gen) SdAll[i * Q + dd] = sv; }
                  m /= Q; vi += m2 / Q - m * m; H += pc[i].l; }
              double ms = 0, vs = 0; for (int dd = 0; dd < Q; dd++) ms += Sd[dd]; ms /= Q; for (int dd = 0; dd < Q; dd++) vs += (Sd[dd] - ms) * (Sd[dd] - ms); vs /= Q;
              VS += vs; VI += vi; W += H; RE += (Sd[D] - H) * (Sd[D] - H); steps_meas++;
              if (do_gen){ gsnaps++; gvar += vi; gshared += vs;
                  for (long i = 0; i < npc; i++){ double mi = 0; for (int dd = 0; dd < Q; dd++) mi += SdAll[i * Q + dd]; mi /= Q;
                      for (long j = i + 1; j < npc; j++){ double mj = 0, c = 0; for (int dd = 0; dd < Q; dd++) mj += SdAll[j * Q + dd]; mj /= Q;
                          for (int dd = 0; dd < Q; dd++) c += (SdAll[i * Q + dd] - mi) * (SdAll[j * Q + dd] - mj); c /= Q;
                          int a = pc[i].node, b = pc[j].node; while (tn[a].depth > tn[b].depth) a = tn[a].parent; while (tn[b].depth > tn[a].depth) b = tn[b].parent;
                          int lastb = -1; while (a != b){ lastb = tn[a].born > tn[b].born ? tn[a].born : tn[b].born; a = tn[a].parent; b = tn[b].parent; }
                          /* a, b are now the two children of the common ancestor on the two lineages: siblings, born together at the split */
                          int age = t - lastb; if (age < 1) age = 1;
                          int bb = binof(age); gcov[bb] += 2 * c; gpairs[bb]++; } } } }
            /* step with the shared digit D */
            long nn = 0;
            for (long i = 0; i < npc; i++){
                u128 o = pc[i].o; int d = K == 0 ? rdig() : (int)((o + D) % Q);
                double b = LAM * pc[i].y + (double)d / Q; double lo[8], hi[8]; int n = cut(b, LAM * pc[i].l, lo, hi);
                u128 tq = 0;
                if (K >= 1){ u128 t1 = (o + D) / Q; if (K >= 2) t1 %= TOPQ; else t1 = 0; tq = t1 + (u128)rdig() * TOPQ; }   /* top digit fresh, shared by the daughters */
                int par = pc[i].node;
                for (int k = 0; k < n; k++){
                    if (nn == cap){ cap *= 2; pc = realloc(pc, cap * sizeof(piece)); nx = realloc(nx, cap * sizeof(piece)); }
                    double fl = floor(lo[k]); nx[nn].y = lo[k] - fl; nx[nn].l = hi[k] - lo[k];
                    nx[nn].o = K >= 1 ? (o + tq + (u128)(long)fl) % MOD : 0;
                    nx[nn].node = n > 1 ? newnode(par, t + 1) : par; nn++; }
            }
            piece *tmp = pc; pc = nx; nx = tmp; npc = nn;
        }
        if (npc > 0) nsurv_end++;
        if (f % 20000 == 0) fprintf(stderr, "family %ld\n", f);
    }
    printf("familymc409 p %d q %d a %d K %d families %ld TMAX %d seed %llu\n", P, Q, A, K, NFAM, TMAX, (unsigned long long)seed);
    printf("SIGMA shared %.6f indep %.6f realized %.6f ratio shared/indep %.4f  C_shared %.2f C_indep %.2f C_realized %.2f  (steps %ld, width %.1f)\n",
           VS / W, VI / W, RE / W, VS / VI, 2.0 / P / (VS / W), 2.0 / P / (VI / W), 2.0 / P / (RE / W), steps_meas, W);
    printf("SURV x P(T>x):"); int xs[] = {10, 30, 100, 300, 1000, 3000, 10000, 30000};
    for (int i = 0; i < 8; i++) if (xs[i] <= TMAX) printf("  %d:%.2f+-%.2f", xs[i], xs[i] * (double)alive[xs[i]] / NFAM, xs[i] * sqrt((double)alive[xs[i]]) / NFAM);
    printf("\n");
    if (gsnaps){ printf("GENEALOGY snapshots %ld  (pair covariance 2 sum Cov / sum Var, binned by steps since the pair's lineages split)\n", gsnaps);
        const char *nm[NB] = {"1", "2", "3", "4", "5-6", "7-8", "9-16", "17-32", "33-64", ">64"}; double tot = 0;
        for (int b = 0; b < NB; b++){ tot += gcov[b]; printf("  split age %-6s pairs %12ld  share of indep variance %+.4f  cumulative %+.4f\n", nm[b], gpairs[b], gcov[b] / gvar, tot / gvar); }
        printf("  check: (indep + all pairs)/indep = %.4f, shared/indep at these snapshots = %.4f\n", 1 + tot / gvar, gshared / gvar); }
    return 0; }
