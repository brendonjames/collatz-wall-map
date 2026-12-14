/* Build 363 E2: the R = 5 three-pair ghost, sieved exactly over every residue tuple mod E.
   Ghost:  mult * 2^(a+9) - K = sum_{r=1..3} 3^{x_r} (3^{c_r} - 1)     (real ghost: mult = 1, K = 512, a >= 1458)
   Two-level split of the lenses (no E^6 loop):
     level 1: primes p with 3^e1 = 1 mod p.  Exponents x, c only matter mod e1.  For each a, a pair-pair x pair
              meet-in-the-middle over the e1^2 single pairs lists EVERY ordered triple of pairs mod e1 that fits.
     level 2: the other primes and the 2-adic lens mod 2^k2, all with 3^E2 = 1.  A level-1 residue r mod e1 is seen
              by level 2 only through r mod g, g = gcd(e1, E2); it lifts to E2/g residues mod E2 (r' = r mod g).
              For each class triple (u1,u2,u3), u = (x mod g, c mod g), the number of lifted triples that fit level 2
              is counted by a second meet-in-the-middle, and memoised.
   Survivors(a) = sum over level-1 triples of the level-2 lift count of their class triple.  This is an exact count of
   tuples (x1,c1,x2,c2,x3,c3) mod lcm(e1, E2) satisfying all lenses; lcm(e1,E2) must equal E.
   usage: r5ghost363 E e1 E2 k2 alarge mult K alist L1primes L2primes [probe a,x1,c1,x2,c2,x3,c3]   (L2primes may be "-") */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 mix(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ULL; x ^= x >> 27; x *= 0x81dadef4bc2dd44dULL; x ^= x >> 33; return x; }
static u64 pw(u64 b, u64 e, u64 m) { u64 r = 1 % m; b %= m; while (e) { if (e & 1) r = (u128)r * b % m; b = (u128)b * b % m; e >>= 1; } return r; }
static u64 modstr(const char *s, u64 m) { int neg = (*s == '-'); if (neg) s++; u128 r = 0; for (; *s; s++) r = (r * 10 + (*s - '0')) % m; u64 v = (u64)r; return neg ? (m - v) % m : v; }
static int gcdi(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }
static int parse(char *s, u64 *out) { int n = 0; if (!strcmp(s, "-")) return 0; for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) out[n++] = strtoull(t, 0, 10); return n; }
/* sorted (hash, index) arrays for multimap lookup */
typedef struct { u64 h; uint32_t i; } hv;
static int cmphv(const void *a, const void *b) { u64 x = ((hv *)a)->h, y = ((hv *)b)->h; return x < y ? -1 : x > y; }
static long lo_bound(hv *A, long n, u64 h) { long lo = 0, hi = n; while (lo < hi) { long md = (lo + hi) >> 1; if (A[md].h < h) lo = md + 1; else hi = md; } return lo; }
int main(int argc, char **argv) {
    if (argc < 11) { fprintf(stderr, "usage\n"); return 1; }
    int E = atoi(argv[1]), e1 = atoi(argv[2]), E2 = atoi(argv[3]), k2 = atoi(argv[4]), alarge = atoi(argv[5]);
    u64 mult = strtoull(argv[6], 0, 10); const char *Ks = argv[7];
    int al[8192], na = 0; { char b[65536]; strcpy(b, argv[8]); for (char *t = strtok(b, ","); t; t = strtok(NULL, ",")) al[na++] = atoi(t); }
    u64 m1[64], m2[64]; char b1[4096], b2[4096]; strcpy(b1, argv[9]); strcpy(b2, argv[10]);
    int n1 = parse(b1, m1), n2 = parse(b2, m2); int np2 = n2; if (k2 > 0) m2[n2++] = 1ULL << k2;
    int probe[7] = {-1}; if (argc > 11) sscanf(argv[11], "%d,%d,%d,%d,%d,%d,%d", &probe[0], &probe[1], &probe[2], &probe[3], &probe[4], &probe[5], &probe[6]);
    int g = gcdi(e1, E2); int lift = E2 / g;
    /* sanity: clock conditions */
    if ((long)e1 * E2 / g != E) { fprintf(stderr, "lcm(e1,E2) != E\n"); return 2; }
    for (int l = 0; l < n1; l++) if (pw(3, e1, m1[l]) != 1 || pw(2, E, m1[l]) != 1) { fprintf(stderr, "bad L1 prime %llu\n", m1[l]); return 2; }
    for (int l = 0; l < n2; l++) if (pw(3, E2, m2[l]) != 1 || (l < np2 && pw(2, E, m2[l]) != 1)) { fprintf(stderr, "bad L2 modulus %llu\n", m2[l]); return 2; }
    u64 key1[64], key2[64], s = 0x9e3779b97f4a7c15ULL ^ (u64)E;
    for (int l = 0; l < 64; l++) { s = mix(s + l + 1); key1[l] = s | 1; s = mix(s + 77); key2[l] = s | 1; }
    /* level-1 single-pair residues: P1[l][x*e1+c] */
    int NP1 = e1 * e1; u64 *P1 = malloc(sizeof(u64) * (n1 ? n1 : 1) * NP1);
    for (int l = 0; l < n1; l++) for (int x = 0; x < e1; x++) for (int c = 0; c < e1; c++) { u64 m = m1[l]; P1[(long)l * NP1 + x * e1 + c] = pw(3, x, m) * ((pw(3, c, m) + m - 1) % m) % m; }
    /* level-2 single-pair residues on the full E2 grid: P2[l][x*E2+c] */
    long NP2 = (long)E2 * E2; u64 *P2 = malloc(sizeof(u64) * (n2 ? n2 : 1) * NP2);
    for (int l = 0; l < n2; l++) { u64 m = m2[l]; for (int x = 0; x < E2; x++) { u64 tx = pw(3, x, m); for (int c = 0; c < E2; c++) P2[l * NP2 + (long)x * E2 + c] = tx * ((pw(3, c, m) + m - 1) % m) % m; } }
    /* level-1 hash of pair3 (vector hash) */
    hv *H1 = malloc(sizeof(hv) * NP1);
    for (int i = 0; i < NP1; i++) { u64 h = 0; for (int l = 0; l < n1; l++) h += key1[l] * P1[(long)l * NP1 + i]; H1[i].h = h; H1[i].i = i; }
    qsort(H1, NP1, sizeof(hv), cmphv);
    int G2 = g * g; long NT = (long)G2 * G2 * G2; int L = lift * lift;
    if (L > 4096) { fprintf(stderr, "lift too large\n"); return 2; }
    uint32_t *TC = malloc(NT * sizeof(uint32_t)); u64 *EX = malloc(NT * sizeof(u64));
    double t0 = omp_get_wtime(); u128 grand = 0; int nalive = 0; int alive[8192]; int bad = 0, checked = 0; int probe_hit = 0;
    for (int ia = 0; ia < na; ia++) {
        int a = al[ia]; double ta = omp_get_wtime();
        u64 L1[64], L2[64];
        for (int l = 0; l < n1; l++) { u64 m = m1[l]; L1[l] = ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m; }
        for (int l = 0; l < n2; l++) { u64 m = m2[l];
            if (l >= np2 && alarge) L2[l] = (m - modstr(Ks, m)) % m;
            else L2[l] = ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m; }
        memset(TC, 0, NT * sizeof(uint32_t)); long nL1 = 0;
        #pragma omp parallel for schedule(dynamic, 16) reduction(+:nL1)
        for (int i1 = 0; i1 < NP1; i1++) {
            int x1 = i1 / e1, c1 = i1 % e1; long u1 = (x1 % g) * g + (c1 % g);
            for (int i2 = 0; i2 < NP1; i2++) {
                int x2 = i2 / e1, c2 = i2 % e1; long u2 = (x2 % g) * g + (c2 % g);
                u64 h = 0; for (int l = 0; l < n1; l++) { u64 m = m1[l]; u64 t = (L1[l] + 2 * m - P1[(long)l * NP1 + i1] - P1[(long)l * NP1 + i2]) % m; h += key1[l] * t; }
                long p = lo_bound(H1, NP1, h);
                for (; p < NP1 && H1[p].h == h; p++) { int i3 = H1[p].i; int x3 = i3 / e1, c3 = i3 % e1; long u3 = (x3 % g) * g + (c3 % g);
                    long t = (u1 * G2 + u2) * G2 + u3;
                    if (__atomic_fetch_add(&TC[t], 1, __ATOMIC_RELAXED) == 0) EX[t] = ((u64)i1 << 42) | ((u64)i2 << 21) | (u64)i3;
                    nL1++; }
            }
        }
        long nidx = 0; for (long t = 0; t < NT; t++) if (TC[t]) nidx++;
        long *tl = malloc(sizeof(long) * (nidx + 1)); u64 *lc = calloc(nidx + 1, sizeof(u64)); u64 *lex = calloc(nidx + 1, sizeof(u64));
        nidx = 0; for (long t = 0; t < NT; t++) if (TC[t]) tl[nidx++] = t;
        #pragma omp parallel for schedule(dynamic, 1)
        for (long q = 0; q < nidx; q++) {
            long t = tl[q]; int u3 = t % G2, u2 = (t / G2) % G2, u1 = t / G2 / G2;
            int us[3] = {u1, u2, u3}; static __thread long pid[3][4096]; static __thread hv H3[4096];
            for (int r = 0; r < 3; r++) { int xr = us[r] / g, cr = us[r] % g; int k = 0;
                for (int i = 0; i < lift; i++) for (int j = 0; j < lift; j++) pid[r][k++] = (long)(xr + g * i) * E2 + (cr + g * j); }
            for (int k = 0; k < L; k++) { u64 h = 0; for (int l = 0; l < n2; l++) h += key2[l] * P2[l * NP2 + pid[2][k]]; H3[k].h = h; H3[k].i = k; }
            qsort(H3, L, sizeof(hv), cmphv);
            u64 cnt = 0, ex = 0;
            for (int k1 = 0; k1 < L; k1++) for (int kk = 0; kk < L; kk++) {
                u64 h = 0; for (int l = 0; l < n2; l++) { u64 m = m2[l]; h += key2[l] * ((L2[l] + 2 * m - P2[l * NP2 + pid[0][k1]] - P2[l * NP2 + pid[1][kk]]) % m); }
                long p = lo_bound(H3, L, h); for (; p < L && H3[p].h == h; p++) { if (!cnt) ex = ((u64)pid[0][k1] << 42) | ((u64)pid[1][kk] << 21) | (u64)pid[2][H3[p].i]; cnt++; } }
            lc[q] = cnt; lex[q] = ex;
        }
        u128 tot = 0; long ncls = 0; int shown = 0;
        for (long q = 0; q < nidx; q++) if (lc[q]) { tot += (u128)TC[tl[q]] * lc[q]; ncls++;
            /* exact re-check of one reconstructed tuple per class triple (first 50) */
            if (checked < 50) { u64 e = EX[tl[q]], f = lex[q]; long i_[3] = {(long)(e >> 42), (long)((e >> 21) & 0x1fffff), (long)(e & 0x1fffff)};
                long j_[3] = {(long)(f >> 42), (long)((f >> 21) & 0x1fffff), (long)(f & 0x1fffff)}; int X[3], C[3];
                for (int r = 0; r < 3; r++) { int xa = i_[r] / e1, ca = i_[r] % e1, xb = j_[r] / E2, cb = j_[r] % E2; X[r] = -1; C[r] = -1;
                    for (int z = 0; z < E; z++) { if (z % e1 == xa && z % E2 == xb) X[r] = z; if (z % e1 == ca && z % E2 == cb) C[r] = z; } }
                int ok = 1; for (int r = 0; r < 3; r++) if (X[r] < 0 || C[r] < 0) ok = 0;
                for (int l = 0; l < n1 + n2 && ok; l++) { u64 m = l < n1 ? m1[l] : m2[l - n1]; int is2 = (l >= n1 && l - n1 >= np2);
                    u64 lhs = (is2 && alarge) ? (m - modstr(Ks, m)) % m : ((u128)(mult % m) * pw(2, a + 9, m) % m + m - modstr(Ks, m)) % m;
                    u64 rhs = 0; for (int r = 0; r < 3; r++) rhs = (rhs + (u128)pw(3, X[r], m) * ((pw(3, C[r], m) + m - 1) % m)) % m;
                    if (lhs != rhs) ok = 0; }
                checked++; if (!ok) bad++;
                if (shown < 3) { printf("    tuple a=%d (x,c)=(%d,%d)(%d,%d)(%d,%d) %s\n", a, X[0], C[0], X[1], C[1], X[2], C[2], ok ? "ok" : "BAD"); shown++; } } }
        if (probe[0] == a) { int u[3]; for (int r = 0; r < 3; r++) u[r] = (probe[1 + 2 * r] % g) * g + probe[2 + 2 * r] % g;
            long t = ((long)u[0] * G2 + u[1]) * G2 + u[2];
            for (long q = 0; q < nidx; q++) if (tl[q] == t && lc[q]) probe_hit = 1; }
        grand += tot; if (tot) alive[nalive++] = a;
        printf("  a=%d: level-1 ordered triples %ld in %ld class triples; level-2 alive class triples %ld; survivors %llu  [%.1fs]\n", a, nL1, nidx, ncls, (u64)tot, omp_get_wtime() - ta);
        fflush(stdout); free(tl); free(lc); free(lex);
    }
    printf("E=%d e1=%d E2=%d g=%d lift=%d L1=%d primes L2=%d primes+%s: a-residues %d, survivors %llu, alive a %d; exact re-check %d bad of %d",
        E, e1, E2, g, lift, n1, np2, k2 ? "2adic" : "none", na, (u64)grand, nalive, bad, checked);
    if (probe[0] >= 0) printf("; probe %s", probe_hit ? "FOUND" : "absent");
    printf("; total %.1fs\n", omp_get_wtime() - t0);
    if (nalive) { printf("  alive a:"); for (int i = 0; i < nalive && i < 60; i++) printf(" %d", alive[i]); printf("\n"); }
    return 0;
}
