/* Build 363 E2: the three-pair ghost with ALL lens families, including the order-640 primes (641, 7681, 15361).
   Ghost:  mult * 2^(a+9) - K = sum_{r=1..3} 3^{x_r} (3^{c_r} - 1)
   Levels:
     A: primes with 3^eA = 1; ordered triples tau of single pairs mod eA (pair x pair meet-in-the-middle).
     B: primes with 3^eB = 1, eA | eB; every one of the (eB/eA)^6 lifts of tau is tested directly (sum of three pair values).
     C: moduli with 3^EC = 1 (incl. the 2-adic lens): they share the exponents mod g = gcd(eB, EC) with level B.  For each
        B-surviving lift, its class key (all six exponents mod g, pairs sorted) gets N_C = number of lifts mod EC that fit C
        (meet-in-the-middle over the (EC/g)^2 lifted pairs), memoised in a hash map.
   lcm(eB, EC) = E.  survivors(a) = sum_tau sum_{B-ok lifts} N_C(key) is an exact count of tuples mod E.
   usage: r5full363 E eA eB EC k2 alarge mult K alist Aprimes Bprimes Cprimes [probe a,x1,c1,x2,c2,x3,c3] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 pw(u64 b, u64 e, u64 m) { u64 r = 1 % m; b %= m; while (e) { if (e & 1) r = (u128)r * b % m; b = (u128)b * b % m; e >>= 1; } return r; }
static u64 modstr(const char *s, u64 m) { int neg = (*s == '-'); if (neg) s++; u128 r = 0; for (; *s; s++) r = (r * 10 + (*s - '0')) % m; u64 v = (u64)r; return neg ? (m - v) % m : v; }
static int gcdi(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }
static int parse(const char *s0, u64 *out) { char s[4096]; strcpy(s, s0); int n = 0; if (!strcmp(s, "-")) return 0; for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) out[n++] = strtoull(t, 0, 10); return n; }
static u64 inv(u64 a, u64 m) { long long t = 0, nt = 1; long long r = m, nr = a % m; while (nr) { long long q = r / nr, tmp; tmp = t - q * nt; t = nt; nt = tmp; tmp = r - q * nr; r = nr; nr = tmp; } return (u64)(t < 0 ? t + (long long)m : t); }
typedef struct { int n; u64 m[32]; u64 M; u64 w[32]; } crt_t;
static void crt_init(crt_t *C, u64 *ms, int n) { C->n = n; C->M = 1; for (int l = 0; l < n; l++) { C->m[l] = ms[l]; C->M *= ms[l]; }
    for (int l = 0; l < n; l++) { u64 Mi = C->M / ms[l]; C->w[l] = (u64)((u128)Mi * inv(Mi % ms[l], ms[l]) % C->M); } }
static u64 crt_val(crt_t *C, u64 *r) { u128 v = 0; for (int l = 0; l < C->n; l++) v = (v + (u128)r[l] * C->w[l]) % C->M; return (u64)v; }
static u64 pairval(crt_t *C, int x, int c) { u64 r[32]; for (int l = 0; l < C->n; l++) { u64 m = C->m[l]; r[l] = pw(3, x, m) * ((pw(3, c, m) + m - 1) % m) % m; } return crt_val(C, r); }
static u64 addm(u64 a, u64 b, u64 M) { u128 s = (u128)a + b; return (u64)(s % M); }
typedef struct { u64 v; uint32_t i; } vi;
static int cmpvi(const void *a, const void *b) { u64 x = ((vi *)a)->v, y = ((vi *)b)->v; return x < y ? -1 : x > y; }
static int cmpu(const void *a, const void *b) { u64 x = *(u64 *)a, y = *(u64 *)b; return x < y ? -1 : x > y; }
static long lob(vi *A, long n, u64 v) { long lo = 0, hi = n; while (lo < hi) { long md = (lo + hi) >> 1; if (A[md].v < v) lo = md + 1; else hi = md; } return lo; }
static long lobu(u64 *A, long n, u64 v) { long lo = 0, hi = n; while (lo < hi) { long md = (lo + hi) >> 1; if (A[md] < v) lo = md + 1; else hi = md; } return lo; }
/* memo hash map key -> count */
static u64 *mk, *mv; static u64 mmask, mused;
static u64 mixh(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ULL; x ^= x >> 27; x *= 0x81dadef4bc2dd44dULL; x ^= x >> 33; return x; }
static int E, eA, eB, EC, g, liftC, nC; static crt_t CC; static u64 *PC; static u64 LCv;
static u64 NCcount(int *X, int *Cc) { /* X, Cc: exponents mod g (pair classes) */
    int LC = liftC * liftC; static u64 v1[65536], v2[65536], v3[65536]; u64 *vv[3] = {v1, v2, v3};
    for (int s = 0; s < 3; s++) { int k = 0; for (int i = 0; i < liftC; i++) for (int j = 0; j < liftC; j++) vv[s][k++] = PC[(long)(X[s] + g * i) * EC + (Cc[s] + g * j)]; }
    qsort(v3, LC, 8, cmpu); u64 cnt = 0;
    for (int k1 = 0; k1 < LC; k1++) { u64 b = (LCv + CC.M - v1[k1]) % CC.M; for (int k = 0; k < LC; k++) { u64 t = b >= v2[k] ? b - v2[k] : b + CC.M - v2[k]; long p = lobu(v3, LC, t); while (p < LC && v3[p] == t) { cnt++; p++; } } }
    return cnt; }
static u64 memo(int *X, int *Cc) {
    int pc[3]; for (int s = 0; s < 3; s++) pc[s] = X[s] * g + Cc[s];
    for (int s = 0; s < 2; s++) for (int s2 = 0; s2 < 2 - s; s2++) if (pc[s2] > pc[s2 + 1]) { int z = pc[s2]; pc[s2] = pc[s2 + 1]; pc[s2 + 1] = z; }
    u64 key = (((u64)pc[0] * g * g + pc[1]) * g * g + pc[2]) + 1;
    u64 i = mixh(key) & mmask; while (mk[i] && mk[i] != key) i = (i + 1) & mmask;
    if (mk[i]) return mv[i];
    int Xs[3], Cs[3]; for (int s = 0; s < 3; s++) { Xs[s] = pc[s] / g; Cs[s] = pc[s] % g; }
    u64 c = NCcount(Xs, Cs); mk[i] = key; mv[i] = c; mused++;
    if (mused * 2 > mmask) { fprintf(stderr, "memo full\n"); exit(3); }
    return c; }
int main(int argc, char **argv) {
    if (argc < 13) { fprintf(stderr, "usage\n"); return 1; }
    E = atoi(argv[1]); eA = atoi(argv[2]); eB = atoi(argv[3]); EC = atoi(argv[4]); int k2 = atoi(argv[5]), alarge = atoi(argv[6]);
    u64 mult = strtoull(argv[7], 0, 10); const char *Ks = argv[8];
    static int al[65536]; int na = 0; { char *b = strdup(argv[9]); for (char *t = strtok(b, ","); t; t = strtok(NULL, ",")) al[na++] = atoi(t); }
    u64 mA[32], mB[32], mC[32]; int nA = parse(argv[10], mA), nB = parse(argv[11], mB); nC = parse(argv[12], mC); int npC = nC; if (k2 > 0) mC[nC++] = 1ULL << k2;
    int probe[7] = {-1}; if (argc > 13) sscanf(argv[13], "%d,%d,%d,%d,%d,%d,%d", &probe[0], &probe[1], &probe[2], &probe[3], &probe[4], &probe[5], &probe[6]);
    g = gcdi(eB, EC); int liftB = eB / eA; liftC = EC / g;
    if (eB % eA || (long)eB * EC / g != E || liftC * liftC > 65536) { fprintf(stderr, "clock mismatch\n"); return 2; }
    for (int l = 0; l < nA; l++) if (pw(3, eA, mA[l]) != 1 || pw(2, E, mA[l]) != 1) { fprintf(stderr, "bad A %llu\n", mA[l]); return 2; }
    for (int l = 0; l < nB; l++) if (pw(3, eB, mB[l]) != 1 || pw(2, E, mB[l]) != 1) { fprintf(stderr, "bad B %llu\n", mB[l]); return 2; }
    for (int l = 0; l < nC; l++) if (pw(3, EC, mC[l]) != 1 || (l < npC && pw(2, E, mC[l]) != 1)) { fprintf(stderr, "bad C %llu\n", mC[l]); return 2; }
    crt_t CA, CB; crt_init(&CA, mA, nA); crt_init(&CB, mB, nB); crt_init(&CC, mC, nC);
    { u128 MM = 1; for (int l = 0; l < nC; l++) MM *= mC[l]; if (MM >> 62) { fprintf(stderr, "C product too large\n"); return 2; } }
    int NPA = eA * eA; u64 *PA = malloc(8 * NPA); for (int x = 0; x < eA; x++) for (int c = 0; c < eA; c++) PA[x * eA + c] = pairval(&CA, x, c);
    long NPB = (long)eB * eB; u64 *PB = malloc(8 * NPB); for (int x = 0; x < eB; x++) for (int c = 0; c < eB; c++) PB[(long)x * eB + c] = pairval(&CB, x, c);
    long NPC = (long)EC * EC; PC = malloc(8 * NPC); for (int x = 0; x < EC; x++) for (int c = 0; c < EC; c++) PC[(long)x * EC + c] = pairval(&CC, x, c);
    vi *HA = malloc(sizeof(vi) * NPA); for (int i = 0; i < NPA; i++) { HA[i].v = PA[i]; HA[i].i = i; } qsort(HA, NPA, sizeof(vi), cmpvi);
    mmask = (1ULL << 26) - 1; mk = calloc(mmask + 1, 8); mv = calloc(mmask + 1, 8);
    printf("# E=%d eA=%d eB=%d EC=%d g=%d liftB=%d liftC=%d; A %d primes (product %llu), B %d primes (product %llu), C %d moduli%s (product %llu)\n",
        E, eA, eB, EC, g, liftB, liftC, nA, CA.M, nB, CB.M, nC, k2 ? " incl 2-adic" : "", CC.M); fflush(stdout);
    double t0 = omp_get_wtime(); u128 grand = 0; int nalive = 0; static int alive[65536]; int probe_hit = 0; int shown = 0;
    u64 cap = 1 << 20; u64 *tau = malloc(8 * cap); int LB1 = liftB * liftB;
    for (int ia = 0; ia < na; ia++) {
        int a = al[ia]; double ta = omp_get_wtime(); u64 r[32];
        for (int l = 0; l < nA; l++) { u64 m = mA[l]; r[l] = ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m; } u64 LAv = crt_val(&CA, r);
        for (int l = 0; l < nB; l++) { u64 m = mB[l]; r[l] = ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m; } u64 LBv = crt_val(&CB, r);
        for (int l = 0; l < nC; l++) { u64 m = mC[l]; r[l] = (l >= npC && alarge) ? (m - modstr(Ks, m)) % m : ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m; } LCv = crt_val(&CC, r);
        /* the memo depends on LCv: reset when it changes */
        static u64 lastLC = ~0ULL; if (LCv != lastLC) { memset(mk, 0, 8 * (mmask + 1)); mused = 0; lastLC = LCv; }
        u64 ntau = 0;
        for (int i1 = 0; i1 < NPA; i1++) for (int i2 = 0; i2 < NPA; i2++) {
            u64 t = (u64)(((u128)LAv + 2 * (u128)CA.M - PA[i1] - PA[i2]) % CA.M); long p = lob(HA, NPA, t);
            for (; p < NPA && HA[p].v == t; p++) { if (ntau == cap) { cap *= 2; tau = realloc(tau, 8 * cap); } tau[ntau++] = ((u64)i1 << 42) | ((u64)i2 << 21) | HA[p].i; } }
        u128 tot = 0; u64 nBok = 0;
        for (u64 q = 0; q < ntau; q++) {
            int i_[3] = {(int)(tau[q] >> 42), (int)((tau[q] >> 21) & 0x1fffff), (int)(tau[q] & 0x1fffff)};
            int xs[3][4096], cs[3][4096]; u64 wb[3][4096];
            for (int s = 0; s < 3; s++) { int x = i_[s] / eA, c = i_[s] % eA, k = 0; for (int i = 0; i < liftB; i++) for (int j = 0; j < liftB; j++) { xs[s][k] = x + eA * i; cs[s][k] = c + eA * j; wb[s][k] = PB[(long)xs[s][k] * eB + cs[s][k]]; k++; } }
            for (int k1 = 0; k1 < LB1; k1++) for (int k2_ = 0; k2_ < LB1; k2_++) { u64 s12 = addm(wb[0][k1], wb[1][k2_], CB.M);
                for (int k3 = 0; k3 < LB1; k3++) { if (addm(s12, wb[2][k3], CB.M) != LBv) continue;
                    nBok++; int X[3] = {xs[0][k1] % g, xs[1][k2_] % g, xs[2][k3] % g}, Cc[3] = {cs[0][k1] % g, cs[1][k2_] % g, cs[2][k3] % g};
                    u64 nc = memo(X, Cc); tot += nc;
                    if (nc && shown < 5) { printf("    B-and-C-alive lift a=%d (x,c mod %d)=(%d,%d)(%d,%d)(%d,%d): N_C=%llu\n", a, eB, xs[0][k1], cs[0][k1], xs[1][k2_], cs[1][k2_], xs[2][k3], cs[2][k3], nc); shown++; }
                    if (probe[0] == a && nc) { int ok = 1; int XX[3] = {xs[0][k1], xs[1][k2_], xs[2][k3]}, CCc[3] = {cs[0][k1], cs[1][k2_], cs[2][k3]};
                        for (int s = 0; s < 3; s++) if (probe[1 + 2 * s] % eB != XX[s] || probe[2 + 2 * s] % eB != CCc[s]) ok = 0; if (ok) probe_hit = 1; } } } }
        grand += tot; if (tot) alive[nalive++] = a;
        printf("  a=%d: A-triples %llu, B-ok lifts %llu, C memo size %llu; survivors %.6e%s  [%.1fs]\n", a, ntau, nBok, mused, (double)tot, tot ? "" : " (KILLED)", omp_get_wtime() - ta); fflush(stdout);
    }
    printf("E=%d: a-residues %d, survivors %.6e (u128 low64 %llu), alive a %d", E, na, (double)grand, (u64)grand, nalive);
    if (probe[0] >= 0) printf("; probe %s", probe_hit ? "FOUND (B-and-C alive at its own residues)" : "absent");
    printf("; total %.1fs\n", omp_get_wtime() - t0);
    if (nalive) { printf("  alive a:"); for (int i = 0; i < nalive && i < 80; i++) printf(" %d", alive[i]); printf("\n"); }
    return 0;
}
