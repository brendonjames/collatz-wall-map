/* Build 420 E1: exact three-pair ghost sieve at clock E with three lens levels and a 2-adic lens at every level.
   Ghost (general form):  mult * 2^(a+9) - K  ==  sum_{r=1..3} 3^{x_r} (3^{c_r} - 1)     (mod every lens)
   Exponents x_r, c_r are residues mod E.  Lens moduli: odd primes p (need ord_p(3) | level clock and ord_p(2) | E)
   or powers of two 2^D (need 2^(D-2) | level clock).  For 2-power lenses with ALARGE=1 the left side is read as -K
   (a+9 >= D, true for the real ghost since a >= 1458).
   Levels (eA | eB, lcm(eB, EC) = E, g = gcd(eB, EC)):
     A: ordered triples of single pairs mod eA fitting the A lenses (pair x pair meet-in-the-middle with a hash).
     B: for each A-triple, the (eB/eA)^2 lifts of each pair; triples of lifts fitting B found by a small meet-in-the-middle.
     C: each B-survivor is reduced to its class mod g (pairs sorted); N_C = number of lifts mod EC fitting C (meet-in-the-
        middle over (EC/g)^2 lifted pairs), memoised per thread.
   A residue tuple mod E is exactly a B-lift and a C-lift that agree mod g, so survivors(a) = sum N_C is an exact count of
   ordered tuples (a fixed) mod E.  Every reported witness is rechecked with plain modular powers on every lens.
   usage: r5ghost420 E eA eB EC mult K ALARGE alist Amods Bmods Cmods [probe a,x1,c1,x2,c2,x3,c3]
          mods are comma lists; a 2-power is written as p2^D (e.g. p2^6).  '-' means empty. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 pw(u64 b, u64 e, u64 m) { u64 r = 1 % m; b %= m; while (e) { if (e & 1) r = (u128)r * b % m; b = (u128)b * b % m; e >>= 1; } return r; }
static u64 modstr(const char *s, u64 m) { int neg = (*s == '-'); if (neg) s++; u128 r = 0; for (; *s; s++) r = (r * 10 + (*s - '0')) % m; u64 v = (u64)r; return neg ? (m - v) % m : v; }
static int gcdi(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }
typedef struct { int n; u64 m[32]; int is2[32]; u64 M; u64 w[32]; } crt_t;
static int parse(const char *s0, u64 *out, int *is2) { char s[4096]; strcpy(s, s0); int n = 0; if (!strcmp(s, "-")) return 0;
    for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) { if (t[0] == 'p') { int D = atoi(t + 3); out[n] = 1ULL << D; is2[n++] = D; } else { out[n] = strtoull(t, 0, 10); is2[n++] = 0; } } return n; }
static u64 inv(u64 a, u64 m) { __int128 t = 0, nt = 1, r = m, nr = a % m; while (nr) { __int128 q = r / nr, tmp; tmp = t - q * nt; t = nt; nt = tmp; tmp = r - q * nr; r = nr; nr = tmp; } return (u64)(t < 0 ? t + m : t); }
static void crt_init(crt_t *C, u64 *ms, int *is2, int n) { C->n = n; C->M = 1; for (int l = 0; l < n; l++) { C->m[l] = ms[l]; C->is2[l] = is2[l]; C->M *= ms[l]; }
    for (int l = 0; l < n; l++) { u64 Mi = C->M / ms[l]; C->w[l] = (u64)((u128)Mi * inv(Mi % ms[l], ms[l]) % C->M); } }
static u64 crt_val(crt_t *C, u64 *r) { u128 v = 0; for (int l = 0; l < C->n; l++) v = (v + (u128)r[l] * C->w[l]) % C->M; return (u64)v; }
static u64 pairval(crt_t *C, long x, long c) { u64 r[32]; for (int l = 0; l < C->n; l++) { u64 m = C->m[l]; r[l] = (u128)pw(3, x, m) * ((pw(3, c, m) + m - 1) % m) % m; } return crt_val(C, r); }
static u64 mult; static const char *Ks; static int ALARGE;
static u64 lhs_mod(u64 m, int is2, long a) { if (is2 && ALARGE) return (m - modstr(Ks, m)) % m;
    u64 t = is2 ? ((a + 9 >= is2) ? 0 : ((u128)(mult % m) * (1ULL << (a + 9)) % m)) : (u128)(mult % m) * pw(2, a + 9, m) % m; return (t + m - modstr(Ks, m)) % m; }
static u64 lhs_crt(crt_t *C, long a) { u64 r[32]; for (int l = 0; l < C->n; l++) r[l] = lhs_mod(C->m[l], C->is2[l], a); return crt_val(C, r); }
static inline u64 subm(u64 a, u64 b, u64 M) { return a >= b ? a - b : a + M - b; }
static inline u64 addm(u64 a, u64 b, u64 M) { u64 s = a + b; return (s >= M || s < a) ? s - M : s; } /* M < 2^63 */
static int cmpu(const void *a, const void *b) { u64 x = *(u64 *)a, y = *(u64 *)b; return x < y ? -1 : x > y; }
static u64 mixh(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ULL; x ^= x >> 27; x *= 0x81dadef4bc2dd44dULL; x ^= x >> 33; return x; }
/* globals */
static int E, eA, eB, EC, g, liftB, liftC; static crt_t CA, CB, CC; static u64 *PA, *PB, *PC;
static u64 LAv, LBv, LCv;
/* A hash: value -> indices (CSR) */
static u64 *hkey; static uint32_t *hstart, *hcnt, *hidx; static u64 hmask;
static void buildA(void) { int N = eA * eA; hmask = 1; while (hmask < 4ULL * N) hmask <<= 1; hmask--; hkey = malloc(8 * (hmask + 1)); hstart = calloc(hmask + 1, 4); hcnt = calloc(hmask + 1, 4); hidx = malloc(4 * N);
    for (u64 i = 0; i <= hmask; i++) hkey[i] = ~0ULL;
    for (int i = 0; i < N; i++) { u64 v = PA[i], h = mixh(v) & hmask; while (hkey[h] != ~0ULL && hkey[h] != v) h = (h + 1) & hmask; hkey[h] = v; hcnt[h]++; }
    uint32_t s = 0; for (u64 h = 0; h <= hmask; h++) { hstart[h] = s; s += hcnt[h]; hcnt[h] = 0; }
    for (int i = 0; i < N; i++) { u64 v = PA[i], h = mixh(v) & hmask; while (hkey[h] != v) h = (h + 1) & hmask; hidx[hstart[h] + hcnt[h]++] = i; } }
static inline long hfind(u64 v) { u64 h = mixh(v) & hmask; while (hkey[h] != ~0ULL) { if (hkey[h] == v) return h; h = (h + 1) & hmask; } return -1; }
/* per-thread memo */
#define MBITS 22
typedef struct { u64 *k, *v; u64 used; } memo_t;
static u64 NCcount(const int *X, const int *Cc, int want_witness, int *wit) {
    int LC = liftC * liftC; u64 v1[4096], v2[4096], v3[4096]; int id3[4096]; u64 *vv[3] = {v1, v2, v3};
    for (int s = 0; s < 3; s++) { int k = 0; for (int i = 0; i < liftC; i++) for (int j = 0; j < liftC; j++) vv[s][k++] = PC[(long)(X[s] + g * i) * EC + (Cc[s] + g * j)]; }
    /* sort v3 with index */
    u64 tmp[4096]; for (int k = 0; k < LC; k++) tmp[k] = v3[k]; qsort(tmp, LC, 8, cmpu);
    u64 cnt = 0;
    for (int k1 = 0; k1 < LC; k1++) { u64 b = subm(LCv, v1[k1], CC.M); for (int k = 0; k < LC; k++) { u64 t = subm(b, v2[k], CC.M);
        int lo = 0, hi = LC; while (lo < hi) { int md = (lo + hi) >> 1; if (tmp[md] < t) lo = md + 1; else hi = md; }
        while (lo < LC && tmp[lo] == t) { cnt++; lo++;
            if (want_witness && !wit[0]) { for (int k3 = 0; k3 < LC; k3++) if (v3[k3] == t) { wit[0] = 1; wit[1] = X[0] + g * (k1 / liftC); wit[2] = Cc[0] + g * (k1 % liftC);
                wit[3] = X[1] + g * (k / liftC); wit[4] = Cc[1] + g * (k % liftC); wit[5] = X[2] + g * (k3 / liftC); wit[6] = Cc[2] + g * (k3 % liftC); break; } } } } }
    (void)id3; return cnt; }
static u64 memo_get(memo_t *M, const int *X, const int *Cc) {
    int pc[3]; for (int s = 0; s < 3; s++) pc[s] = X[s] * g + Cc[s];
    for (int s = 0; s < 2; s++) for (int s2 = 0; s2 < 2 - s; s2++) if (pc[s2] > pc[s2 + 1]) { int z = pc[s2]; pc[s2] = pc[s2 + 1]; pc[s2 + 1] = z; }
    u64 G2 = (u64)g * g; u64 key = ((pc[0] * G2 + pc[1]) * G2 + pc[2]) + 1; u64 mask = (1ULL << MBITS) - 1;
    u64 i = mixh(key) & mask; while (M->k[i] && M->k[i] != key) i = (i + 1) & mask;
    if (M->k[i]) return M->v[i];
    if (M->used * 2 > mask) { memset(M->k, 0, 8 * (mask + 1)); M->used = 0; i = mixh(key) & mask; }
    int Xs[3], Cs[3]; for (int s = 0; s < 3; s++) { Xs[s] = pc[s] / g; Cs[s] = pc[s] % g; }
    u64 c = NCcount(Xs, Cs, 0, 0); M->k[i] = key; M->v[i] = c; M->used++; return c; }
static int fullcheck(long a, const long *x, const long *c, crt_t **L, int nL) { /* plain pow recheck on every lens */
    for (int q = 0; q < nL; q++) for (int l = 0; l < L[q]->n; l++) { u64 m = L[q]->m[l]; u64 s = 0;
        for (int r = 0; r < 3; r++) s = (s + (u128)pw(3, x[r], m) * ((pw(3, c[r], m) + m - 1) % m)) % m;
        if (s != lhs_mod(m, L[q]->is2[l], a)) return 0; } return 1; }
int main(int argc, char **argv) {
    if (argc < 12) { fprintf(stderr, "usage\n"); return 1; }
    E = atoi(argv[1]); eA = atoi(argv[2]); eB = atoi(argv[3]); EC = atoi(argv[4]); mult = strtoull(argv[5], 0, 10); Ks = argv[6]; ALARGE = atoi(argv[7]);
    static long al[65536]; int na = 0; { char *b = strdup(argv[8]); for (char *t = strtok(b, ","); t; t = strtok(NULL, ",")) al[na++] = atol(t); }
    u64 mA[32], mB[32], mC[32]; int sA[32], sB[32], sC[32]; int nA = parse(argv[9], mA, sA), nB = parse(argv[10], mB, sB), nC = parse(argv[11], mC, sC);
    long probe[7] = {-1}; if (argc > 12) sscanf(argv[12], "%ld,%ld,%ld,%ld,%ld,%ld,%ld", &probe[0], &probe[1], &probe[2], &probe[3], &probe[4], &probe[5], &probe[6]);
    g = gcdi(eB, EC); liftB = eB / eA; liftC = EC / g;
    if (eB % eA || (long)eB / g * EC != E || liftC * liftC > 4096 || liftB * liftB > 4096) { fprintf(stderr, "clock mismatch\n"); return 2; }
    u64 *ms[3] = {mA, mB, mC}; int *ss[3] = {sA, sB, sC}; int ns[3] = {nA, nB, nC}, ck[3] = {eA, eB, EC};
    for (int q = 0; q < 3; q++) for (int l = 0; l < ns[q]; l++) { u64 m = ms[q][l];
        if (ss[q][l]) { if (ck[q] % (1 << (ss[q][l] - 2))) { fprintf(stderr, "bad 2-power lens 2^%d at clock %d\n", ss[q][l], ck[q]); return 2; } }
        else if (pw(3, ck[q], m) != 1 || pw(2, E, m) != 1) { fprintf(stderr, "bad lens %llu at level %d\n", m, q); return 2; } }
    crt_init(&CA, mA, sA, nA); crt_init(&CB, mB, sB, nB); crt_init(&CC, mC, sC, nC);
    for (int q = 0; q < 3; q++) { u128 MM = 1; for (int l = 0; l < ns[q]; l++) MM *= ms[q][l]; if (MM >> 62) { fprintf(stderr, "level %d product too large\n", q); return 2; } }
    int NPA = eA * eA; PA = malloc(8 * NPA); for (int x = 0; x < eA; x++) for (int c = 0; c < eA; c++) PA[x * eA + c] = pairval(&CA, x, c);
    long NPB = (long)eB * eB; PB = malloc(8 * NPB); for (int x = 0; x < eB; x++) for (int c = 0; c < eB; c++) PB[(long)x * eB + c] = pairval(&CB, x, c);
    long NPC = (long)EC * EC; PC = malloc(8 * NPC);
    #pragma omp parallel for schedule(dynamic, 16)
    for (int x = 0; x < EC; x++) for (int c = 0; c < EC; c++) PC[(long)x * EC + c] = pairval(&CC, x, c);
    buildA();
    int nth = omp_get_max_threads(); memo_t *MM = calloc(nth, sizeof(memo_t)); for (int t = 0; t < nth; t++) { MM[t].k = calloc(1ULL << MBITS, 8); MM[t].v = calloc(1ULL << MBITS, 8); }
    printf("# E=%d eA=%d eB=%d EC=%d g=%d liftB=%d liftC=%d threads=%d; A %d mods (M=%llu), B %d mods (M=%llu), C %d mods (M=%llu); mult=%llu K=%s ALARGE=%d\n",
        E, eA, eB, EC, g, liftB, liftC, nth, nA, CA.M, nB, CB.M, nC, CC.M, mult, Ks, ALARGE); fflush(stdout);
    crt_t *Ls[3] = {&CA, &CB, &CC};
    double t0 = omp_get_wtime(); u128 grand = 0; int nalive = 0; static long alive[65536]; int probe_hit = 0, nwit = 0;
    for (int ia = 0; ia < na; ia++) {
        long a = al[ia]; double ta = omp_get_wtime(); LAv = lhs_crt(&CA, a); LBv = lhs_crt(&CB, a); LCv = lhs_crt(&CC, a);
        for (int t = 0; t < nth; t++) { memset(MM[t].k, 0, 8ULL << MBITS); MM[t].used = 0; }
        u128 tot = 0; u64 ntau = 0, nBok = 0; int wit[7] = {0}; long wx[3], wc[3]; int wset = 0;
        #pragma omp parallel reduction(+:ntau, nBok)
        { int tid = omp_get_thread_num(); u128 ltot = 0;
          #pragma omp for schedule(dynamic, 8)
          for (int i1 = 0; i1 < NPA; i1++) { u64 b1 = subm(LAv, PA[i1], CA.M);
            for (int i2 = 0; i2 < NPA; i2++) { u64 t = subm(b1, PA[i2], CA.M); long h = hfind(t); if (h < 0) continue;
              for (uint32_t q = hstart[h]; q < hstart[h] + hcnt[h]; q++) { int i3 = hidx[q]; ntau++;
                int ii[3] = {i1, i2, i3}; int xs[3][4096], cs[3][4096]; u64 wb[3][4096]; int LB1 = liftB * liftB;
                for (int s = 0; s < 3; s++) { int x = ii[s] / eA, c = ii[s] % eA, k = 0; for (int i = 0; i < liftB; i++) for (int j = 0; j < liftB; j++) { xs[s][k] = x + eA * i; cs[s][k] = c + eA * j; wb[s][k] = PB[(long)xs[s][k] * eB + cs[s][k]]; k++; } }
                for (int k1 = 0; k1 < LB1; k1++) { u64 bb = subm(LBv, wb[0][k1], CB.M); for (int k2 = 0; k2 < LB1; k2++) { u64 tt = subm(bb, wb[1][k2], CB.M);
                  for (int k3 = 0; k3 < LB1; k3++) { if (wb[2][k3] != tt) continue; nBok++;
                    int X[3] = {xs[0][k1] % g, xs[1][k2] % g, xs[2][k3] % g}, Cc[3] = {cs[0][k1] % g, cs[1][k2] % g, cs[2][k3] % g};
                    u64 nc = memo_get(&MM[tid], X, Cc); ltot += nc;
                    if (nc) {
                      /* witness: find an actual C lift of THIS ordered B-lift */
                      #pragma omp critical
                      { if (!wset) { int Xb[3] = {xs[0][k1], xs[1][k2], xs[2][k3]}, Cb[3] = {cs[0][k1], cs[1][k2], cs[2][k3]};
                          /* combine B residues (mod eB) with C lifts (mod EC) agreeing mod g: search directly */
                          for (int s = 0; s < 3 && !wset; s++) ; int w2[7] = {0}; int Xg[3] = {X[0], X[1], X[2]}, Cg[3] = {Cc[0], Cc[1], Cc[2]}; NCcount(Xg, Cg, 1, w2);
                          if (w2[0]) { for (int s = 0; s < 3; s++) { /* CRT x: x = Xb mod eB, x = w2 mod EC */
                                long xb = Xb[s], xc = w2[1 + 2 * s], cb = Cb[s], cc = w2[2 + 2 * s]; long xx = -1, cc2 = -1;
                                for (long t2 = xc; t2 < E; t2 += EC) { if (t2 % eB == xb) xx = t2; if ((cc + (t2 - xc)) % eB == cb) ; }
                                for (long t2 = cc; t2 < E; t2 += EC) if (t2 % eB == cb) cc2 = t2; wx[s] = xx; wc[s] = cc2; }
                            wset = 1; } } }
                    if (probe[0] == a && nc) { int ok = 1; int XX[3] = {xs[0][k1], xs[1][k2], xs[2][k3]}, CCc[3] = {cs[0][k1], cs[1][k2], cs[2][k3]};
                      for (int s = 0; s < 3; s++) if (probe[1 + 2 * s] % eB != XX[s] || probe[2 + 2 * s] % eB != CCc[s]) ok = 0;
                      if (ok) { probe_hit = 1; } } } } } } } }
          #pragma omp critical
          tot += ltot; }
        grand += tot; if (tot) alive[nalive++] = a;
        printf("  a=%ld: A-triples %llu, B-ok lifts %llu; survivors %.6e%s", a, ntau, nBok, (double)tot, tot ? "" : " (KILLED)");
        if (wset) { int ok = fullcheck(a, wx, wc, Ls, 3); printf("; witness x=(%ld,%ld,%ld) c=(%ld,%ld,%ld) plain-pow recheck %s", wx[0], wx[1], wx[2], wc[0], wc[1], wc[2], ok ? "PASS" : "FAIL"); nwit += ok; }
        printf("  [%.1fs]\n", omp_get_wtime() - ta); fflush(stdout); (void)wit;
    }
    printf("E=%d: a-residues %d, survivors %.6e (low64 %llu), alive a %d", E, na, (double)grand, (u64)grand, nalive);
    if (probe[0] >= 0) printf("; probe %s", probe_hit ? "FOUND" : "absent");
    printf("; total %.1fs\n", omp_get_wtime() - t0);
    if (nalive) { printf("  alive a:"); for (int i = 0; i < nalive && i < 200; i++) printf(" %ld", alive[i]); printf("\n"); }
    return 0;
}
