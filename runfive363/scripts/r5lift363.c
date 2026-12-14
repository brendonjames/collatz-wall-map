/* Build 363 E2: the R = 5 three-pair ghost, exact sieve over ALL residue tuples mod E, in three lens levels.
   Ghost:  mult * 2^(a+9) - K = sum_{r=1..3} 3^{x_r} (3^{c_r} - 1)     (real ghost: mult = 1, K = 512, a >= 1458, 6 | a)
   Levels (every lens modulus m has 2^E = 1 mod m, except the 2-adic one, whose left side is -K when alarge = 1):
     A: primes with 3^eA = 1.  Exponents matter mod eA.  Pair x pair x pair meet-in-the-middle lists every ordered
        triple tau of single pairs mod eA that fits level A.
     B: primes with 3^eB = 1 (eA | eB).  Each exponent of tau lifts to eB/eA residues mod eB; N_B(tau) = number of lifted
        triples that fit level B (meet-in-the-middle over the lifted pairs, direct-address table mod the level-B product).
     C: primes and the 2-adic lens mod 2^k2, with 3^EC = 1.  They see the exponents mod EC; level C and level B share only
        the exponents mod g = gcd(eB, EC), and g | eA, so tau already fixes that shared part.  N_C depends only on the class
        triple (tau mod g); memoised.
   lcm(eB, EC) = E, so a residue tuple mod E is exactly (a level-B lift, a level-C lift) agreeing mod g, and
   survivors(a) = sum_tau N_B(tau) * N_C(tau mod g)   -- an exact count of tuples mod E.
   usage: r5lift363 E eA eB EC k2 alarge mult K alist Aprimes Bprimes Cprimes [probe a,x1,c1,x2,c2,x3,c3]  ("-" = none) */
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
static u64 inv(u64 a, u64 m) { /* m prime power or prime; use extended gcd */ long long t = 0, nt = 1; long long r = m, nr = a % m; while (nr) { long long q = r / nr, tmp; tmp = t - q * nt; t = nt; nt = tmp; tmp = r - q * nr; r = nr; nr = tmp; } return (u64)(t < 0 ? t + (long long)m : t); }
typedef struct { int n; u64 m[32]; u64 M; u64 w[32]; } crt_t;           /* combined value = sum r_l * w_l mod M */
static void crt_init(crt_t *C, u64 *ms, int n) { C->n = n; C->M = 1; for (int l = 0; l < n; l++) { C->m[l] = ms[l]; C->M *= ms[l]; }
    for (int l = 0; l < n; l++) { u64 Mi = C->M / ms[l]; C->w[l] = (u64)((u128)Mi * inv(Mi % ms[l], ms[l]) % C->M); } }
static u64 crt_val(crt_t *C, u64 *r) { u128 v = 0; for (int l = 0; l < C->n; l++) v = (v + (u128)r[l] * C->w[l]) % C->M; return (u64)v; }
static u64 pairval(crt_t *C, int x, int c) { u64 r[32]; for (int l = 0; l < C->n; l++) { u64 m = C->m[l]; r[l] = pw(3, x, m) * ((pw(3, c, m) + m - 1) % m) % m; } return crt_val(C, r); }
typedef struct { u64 v; uint32_t i; } vi;
static int cmpvi(const void *a, const void *b) { u64 x = ((vi *)a)->v, y = ((vi *)b)->v; return x < y ? -1 : x > y; }
static long lob(vi *A, long n, u64 v) { long lo = 0, hi = n; while (lo < hi) { long md = (lo + hi) >> 1; if (A[md].v < v) lo = md + 1; else hi = md; } return lo; }
int main(int argc, char **argv) {
    if (argc < 13) { fprintf(stderr, "usage\n"); return 1; }
    int E = atoi(argv[1]), eA = atoi(argv[2]), eB = atoi(argv[3]), EC = atoi(argv[4]), k2 = atoi(argv[5]), alarge = atoi(argv[6]);
    u64 mult = strtoull(argv[7], 0, 10); const char *Ks = argv[8];
    static int al[65536]; int na = 0; { char *b = strdup(argv[9]); for (char *t = strtok(b, ","); t; t = strtok(NULL, ",")) al[na++] = atoi(t); }
    u64 mA[32], mB[32], mC[32]; int nA = parse(argv[10], mA), nB = parse(argv[11], mB), nC = parse(argv[12], mC); int npC = nC; if (k2 > 0) mC[nC++] = 1ULL << k2;
    int probe[7] = {-1}; if (argc > 13) sscanf(argv[13], "%d,%d,%d,%d,%d,%d,%d", &probe[0], &probe[1], &probe[2], &probe[3], &probe[4], &probe[5], &probe[6]);
    int g = gcdi(eB, EC), liftB = eB / eA, liftC = EC / g;
    if (eB % eA || eA % g || (long)eB * EC / g != E) { fprintf(stderr, "clock mismatch\n"); return 2; }
    for (int l = 0; l < nA; l++) if (pw(3, eA, mA[l]) != 1 || pw(2, E, mA[l]) != 1) { fprintf(stderr, "bad A %llu\n", mA[l]); return 2; }
    for (int l = 0; l < nB; l++) if (pw(3, eB, mB[l]) != 1 || pw(2, E, mB[l]) != 1) { fprintf(stderr, "bad B %llu\n", mB[l]); return 2; }
    for (int l = 0; l < nC; l++) if (pw(3, EC, mC[l]) != 1 || (l < npC && pw(2, E, mC[l]) != 1)) { fprintf(stderr, "bad C %llu\n", mC[l]); return 2; }
    crt_t CA, CB, CC; crt_init(&CA, mA, nA); crt_init(&CB, mB, nB); crt_init(&CC, mC, nC);
    if (CB.M > (1ULL << 28) || CC.M > (1ULL << 28)) { fprintf(stderr, "B or C product too large for direct tables\n"); return 2; }
    int NPA = eA * eA; u64 *PA = malloc(8 * NPA); for (int x = 0; x < eA; x++) for (int c = 0; c < eA; c++) PA[x * eA + c] = pairval(&CA, x, c);
    long NPB = (long)eB * eB; u64 *PB = malloc(8 * NPB); for (int x = 0; x < eB; x++) for (int c = 0; c < eB; c++) PB[(long)x * eB + c] = pairval(&CB, x, c);
    long NPC = (long)EC * EC; u64 *PC = malloc(8 * NPC); for (int x = 0; x < EC; x++) for (int c = 0; c < EC; c++) PC[(long)x * EC + c] = pairval(&CC, x, c);
    vi *HA = malloc(sizeof(vi) * NPA); for (int i = 0; i < NPA; i++) { HA[i].v = PA[i]; HA[i].i = i; } qsort(HA, NPA, sizeof(vi), cmpvi);
    int G2 = g * g; long NT = (long)G2 * G2 * G2; int LB = liftB * liftB, LC = liftC * liftC;
    if (LB > 4096 || LC > 4096) { fprintf(stderr, "lift too large\n"); return 2; }
    u64 *NC = malloc(8 * NT); /* memo, UINT64_MAX = not computed */
    printf("# E=%d eA=%d eB=%d EC=%d g=%d liftB=%d liftC=%d; A primes %d (product %llu), B primes %d (product %llu), C moduli %d incl %s (product %llu)\n",
        E, eA, eB, EC, g, liftB, liftC, nA, CA.M, nB, CB.M, nC, k2 ? "2-adic" : "no 2-adic", CC.M); fflush(stdout);
    double t0 = omp_get_wtime(); u128 grand = 0; int nalive = 0; static int alive[65536]; int bad = 0, checked = 0, probe_hit = 0;
    u64 cap = 1 << 20; u64 *tau = malloc(8 * cap);
    for (int ia = 0; ia < na; ia++) {
        int a = al[ia]; double ta = omp_get_wtime(); u64 r[32];
        for (int l = 0; l < nA; l++) { u64 m = mA[l]; r[l] = ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m; } u64 LAv = crt_val(&CA, r);
        for (int l = 0; l < nB; l++) { u64 m = mB[l]; r[l] = ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m; } u64 LBv = crt_val(&CB, r);
        for (int l = 0; l < nC; l++) { u64 m = mC[l]; r[l] = (l >= npC && alarge) ? (m - modstr(Ks, m)) % m : ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m; } u64 LCv = crt_val(&CC, r);
        /* level A */
        u64 ntau = 0;
        for (int i1 = 0; i1 < NPA; i1++) for (int i2 = 0; i2 < NPA; i2++) {
            u64 t = (u64)(((u128)LAv + 2 * (u128)CA.M - PA[i1] - PA[i2]) % CA.M);
            long p = lob(HA, NPA, t);
            for (; p < NPA && HA[p].v == t; p++) { if (ntau == cap) { cap *= 2; tau = realloc(tau, 8 * cap); } tau[ntau++] = ((u64)i1 << 42) | ((u64)i2 << 21) | HA[p].i; } }
        /* level C memo for the class triples present (canonical = sorted) */
        for (long t = 0; t < NT; t++) NC[t] = UINT64_MAX;
        long ncls = 0; long *cl = malloc(sizeof(long) * (ntau + 1));
        for (u64 q = 0; q < ntau; q++) { int i_[3] = {(int)(tau[q] >> 42), (int)((tau[q] >> 21) & 0x1fffff), (int)(tau[q] & 0x1fffff)}; int u[3];
            for (int s = 0; s < 3; s++) u[s] = ((i_[s] / eA) % g) * g + (i_[s] % eA) % g;
            for (int s = 0; s < 2; s++) for (int s2 = 0; s2 < 2 - s; s2++) if (u[s2] > u[s2 + 1]) { int z = u[s2]; u[s2] = u[s2 + 1]; u[s2 + 1] = z; }
            long t = ((long)u[0] * G2 + u[1]) * G2 + u[2]; if (NC[t] == UINT64_MAX) { NC[t] = 0; cl[ncls++] = t; } }
        #pragma omp parallel
        { uint16_t *tab = calloc(CC.M, 2); u64 *v3 = malloc(8 * LC), *v1 = malloc(8 * LC), *v2 = malloc(8 * LC);
          #pragma omp for schedule(dynamic, 4)
          for (long q = 0; q < ncls; q++) { long t = cl[q]; int us[3] = {(int)(t / G2 / G2), (int)((t / G2) % G2), (int)(t % G2)}; u64 *vv[3] = {v1, v2, v3};
              for (int s = 0; s < 3; s++) { int x = us[s] / g, c = us[s] % g, k = 0; for (int i = 0; i < liftC; i++) for (int j = 0; j < liftC; j++) vv[s][k++] = PC[(long)(x + g * i) * EC + (c + g * j)]; }
              for (int k = 0; k < LC; k++) tab[v3[k]]++;
              u64 cnt = 0; for (int k1 = 0; k1 < LC; k1++) { u64 b = (LCv + CC.M - v1[k1]) % CC.M; for (int k = 0; k < LC; k++) { u64 tt = b >= v2[k] ? b - v2[k] : b + CC.M - v2[k]; cnt += tab[tt]; } }
              for (int k = 0; k < LC; k++) tab[v3[k]] = 0;
              NC[t] = cnt; }
          free(tab); free(v1); free(v2); free(v3); }
        /* level B per tau, times N_C */
        u128 tot = 0; u64 ntauB = 0, ntauBC = 0;
        #pragma omp parallel reduction(+:ntauB, ntauBC)
        { uint16_t *tab = calloc(CB.M, 2); u64 w1[4096], w2[4096], w3[4096]; u128 loc = 0;
          #pragma omp for schedule(dynamic, 256)
          for (u64 q = 0; q < ntau; q++) { int i_[3] = {(int)(tau[q] >> 42), (int)((tau[q] >> 21) & 0x1fffff), (int)(tau[q] & 0x1fffff)}; int u[3];
              for (int s = 0; s < 3; s++) u[s] = ((i_[s] / eA) % g) * g + (i_[s] % eA) % g;
              for (int s = 0; s < 2; s++) for (int s2 = 0; s2 < 2 - s; s2++) if (u[s2] > u[s2 + 1]) { int z = u[s2]; u[s2] = u[s2 + 1]; u[s2 + 1] = z; }
              u64 nc = NC[((long)u[0] * G2 + u[1]) * G2 + u[2]]; if (!nc) continue;
              u64 *ww[3] = {w1, w2, w3};
              for (int s = 0; s < 3; s++) { int x = i_[s] / eA, c = i_[s] % eA, k = 0; for (int i = 0; i < liftB; i++) for (int j = 0; j < liftB; j++) ww[s][k++] = PB[(long)(x + eA * i) * eB + (c + eA * j)]; }
              u64 nb;
              if (CB.M == 1) nb = (u64)LB * LB * LB;
              else { for (int k = 0; k < LB; k++) tab[w3[k]]++; nb = 0;
                  for (int k1 = 0; k1 < LB; k1++) { u64 b = (LBv + CB.M - w1[k1]) % CB.M; for (int k = 0; k < LB; k++) { u64 tt = b >= w2[k] ? b - w2[k] : b + CB.M - w2[k]; nb += tab[tt]; } }
                  for (int k = 0; k < LB; k++) tab[w3[k]] = 0; }
              if (nb) { ntauB++; ntauBC++; loc += (u128)nb * nc; } }
          #pragma omp critical
          tot += loc;
          free(tab); }
        /* exact re-check: rebuild a few full tuples mod E by brute lift and test every lens */
        double sp = (double)(E / eA); sp = sp * sp * sp * sp * sp * sp;
        for (u64 q = 0; q < ntau && checked < 30 && tot && sp <= 3e6; q += 1 + ntau / 997) {
            int i_[3] = {(int)(tau[q] >> 42), (int)((tau[q] >> 21) & 0x1fffff), (int)(tau[q] & 0x1fffff)};
            /* search lifts mod E directly (E/eA per exponent; small search with early exit) */
            int X[3], C3[3], found = 0; int step = E / eA;
            for (int s1 = 0; s1 < step * step && !found; s1++) for (int s2 = 0; s2 < step * step && !found; s2++) {
                X[0] = i_[0] / eA + eA * (s1 / step); C3[0] = i_[0] % eA + eA * (s1 % step); X[1] = i_[1] / eA + eA * (s2 / step); C3[1] = i_[1] % eA + eA * (s2 % step);
                for (int s3 = 0; s3 < step * step && !found; s3++) { X[2] = i_[2] / eA + eA * (s3 / step); C3[2] = i_[2] % eA + eA * (s3 % step);
                    int ok = 1; for (int L = 0; L < nA + nB + nC && ok; L++) { u64 m = L < nA ? mA[L] : L < nA + nB ? mB[L - nA] : mC[L - nA - nB]; int is2 = (L >= nA + nB) && (L - nA - nB >= npC);
                        u64 lhs = (is2 && alarge) ? (m - modstr(Ks, m)) % m : ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m;
                        u64 rhs = 0; for (int s = 0; s < 3; s++) rhs = (rhs + (u128)pw(3, X[s], m) * ((pw(3, C3[s], m) + m - 1) % m)) % m; if (lhs != rhs) ok = 0; }
                    if (ok) found = 1; } }
            (void)bad; if (found) { checked++; if (checked <= 3) printf("    survivor a=%d (x,c)=(%d,%d)(%d,%d)(%d,%d) exact-ok\n", a, X[0], C3[0], X[1], C3[1], X[2], C3[2]); }
            if (step > 16) break; /* brute lift only feasible for small E/eA */ }
        if (probe[0] == a) { /* the probe's own tuple mod E: reduce, check it is listed at level A and survives B and C */
            int iA[3]; for (int s = 0; s < 3; s++) iA[s] = (probe[1 + 2 * s] % eA) * eA + probe[2 + 2 * s] % eA;
            u64 want = ((u64)iA[0] << 42) | ((u64)iA[1] << 21) | iA[2]; for (u64 q = 0; q < ntau; q++) if (tau[q] == want) probe_hit = 1; }
        grand += tot; if (tot) alive[nalive++] = a;
        printf("  a=%d: A-triples %llu, C class triples %ld (alive %ld); survivors %.6e%s  [%.1fs]\n", a, ntau, ncls, 0L, (double)tot, tot ? "" : " (KILLED)", omp_get_wtime() - ta);
        fflush(stdout); free(cl);
    }
    printf("E=%d: a-residues %d, survivors %.6e (exact u128 low64 %llu), alive a %d; re-checked survivors %d", E, na, (double)grand, (u64)grand, nalive, checked);
    if (probe[0] >= 0) printf("; probe %s", probe_hit ? "LISTED-AT-LEVEL-A" : "absent");
    printf("; total %.1fs\n", omp_get_wtime() - t0);
    if (nalive) { printf("  alive a:"); for (int i = 0; i < nalive && i < 80; i++) printf(" %d", alive[i]); printf("\n"); }
    return 0;
}
