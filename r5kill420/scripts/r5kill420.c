/* Build 420 E1: exact three-level sieve for the base-3 R = 5 three-pair ghost
 *
 *     2^9 (2^a - 1) == sum_{r=1..3} 3^{x_r} (3^{c_r} - 1)        (mod every lens)
 *
 * Exponents x_r, c_r are residues mod E; a is a residue mod E (only a mod ord_p(2) matters per lens).
 * A 2-power lens 2^D reads the left side as -512 (the real ghost has a >= 1458, PROVED in Build 363 E2.1).
 *
 * Levels  eA | eB | E :
 *   A  lenses whose 3-clock divides eA.  Unordered triples of pairs mod eA, found by pair + lookup (hash, CSR lists).
 *   B  lenses whose 3-clock divides eB.  Each A-triple lifts per slot to (eB/eA)^2 pairs; direct triple loop.
 *   C  lenses whose 3-clock divides E.   Each B-triple lifts per slot to (E/eB)^2 pairs; pair x pair + sorted lookup.
 * Count = sum over sorted A-triples of (#distinct orderings) x (#ordered lift-triples passing B and C).
 * Since a tuple mod E is the same thing as its A-part plus its lifts, the count of ordered tuples mod E is EXACT.
 * Every witness is rechecked with plain modular powers on every lens (no tables).
 *
 * usage: r5kill420 E eA eB Amods Bmods Cmods alist [exist]
 *   mods: comma list of odd primes, or p2^D for the 2-power lens; '-' = empty.  alist: comma list or lo:hi:step.
 *   exist: stop each a at the first surviving tuple (verdict mode).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
static u64 pw(u64 b, u64 e, u64 m) { u64 r = 1 % m; b %= m; while (e) { if (e & 1) r = (u128)r * b % m; b = (u128)b * b % m; e >>= 1; } return r; }
static u64 inv(u64 a, u64 m) { __int128 t = 0, nt = 1, r = m, nr = a % m; while (nr) { __int128 q = r / nr, tmp; tmp = t - q * nt; t = nt; nt = tmp; tmp = r - q * nr; r = nr; nr = tmp; } return (u64)(t < 0 ? t + m : t); }
typedef struct { int n; u64 m[32]; int D[32]; u64 M; u64 w[32]; } lens_t;
static void parse(const char *s0, lens_t *L) {
    char s[4096]; strcpy(s, s0); L->n = 0; L->M = 1;
    if (strcmp(s, "-")) for (char *t = strtok(s, ","); t; t = strtok(NULL, ",")) {
        if (t[0] == 'p') { int D = atoi(t + 3); L->m[L->n] = 1ULL << D; L->D[L->n] = D; }
        else { L->m[L->n] = strtoull(t, 0, 10); L->D[L->n] = 0; }
        L->M *= L->m[L->n]; L->n++; }
    for (int l = 0; l < L->n; l++) { u64 Mi = L->M / L->m[l]; L->w[l] = (u64)((u128)Mi * inv(Mi % L->m[l], L->m[l]) % L->M); }
}
static u64 crt(lens_t *L, u64 *r) { u128 v = 0; for (int l = 0; l < L->n; l++) v = (v + (u128)r[l] * L->w[l]) % L->M; return (u64)v; }
static u64 pairval(lens_t *L, long x, long c) { u64 r[32]; for (int l = 0; l < L->n; l++) { u64 m = L->m[l]; r[l] = (u128)pw(3, x, m) * ((pw(3, c, m) + m - 1) % m) % m; } return crt(L, r); }
static u64 lhs_m(u64 m, int D, long a) { if (D) return (m - 512 % m) % m; return (pw(2, a + 9, m) + m - 512 % m) % m; }
static u64 target(lens_t *L, long a) { u64 r[32]; for (int l = 0; l < L->n; l++) r[l] = lhs_m(L->m[l], L->D[l], a); return crt(L, r); }
static inline u64 subm(u64 a, u64 b, u64 M) { return a >= b ? a - b : a + M - b; }
static u64 mixh(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ULL; x ^= x >> 27; x *= 0x81dadef4bc2dd44dULL; x ^= x >> 33; return x; }
static int cmpu(const void *a, const void *b) { u64 x = *(const u64 *)a, y = *(const u64 *)b; return x < y ? -1 : x > y; }

static int E, eA, eB, kB, kC, EXIST; static lens_t LA, LB, LC, ALL;
static u64 *PA, *PB, *PC;           /* pair tables: index x*e + c */
static u64 *hkey; static uint32_t *hstart, *hcnt, *hidx; static u64 hmask;
static void buildA(void) {
    int N = eA * eA; hmask = 1; while (hmask < 4ULL * N) hmask <<= 1; hmask--;
    hkey = malloc(8 * (hmask + 1)); hstart = calloc(hmask + 1, 4); hcnt = calloc(hmask + 1, 4); hidx = malloc(4 * N);
    for (u64 i = 0; i <= hmask; i++) hkey[i] = ~0ULL;
    for (int i = 0; i < N; i++) { u64 v = PA[i], h = mixh(v) & hmask; while (hkey[h] != ~0ULL && hkey[h] != v) h = (h + 1) & hmask; hkey[h] = v; hcnt[h]++; }
    uint32_t s = 0; for (u64 h = 0; h <= hmask; h++) { hstart[h] = s; s += hcnt[h]; hcnt[h] = 0; }
    for (int i = 0; i < N; i++) { u64 v = PA[i], h = mixh(v) & hmask; while (hkey[h] != v) h = (h + 1) & hmask; hidx[hstart[h] + hcnt[h]++] = i; }
}
static inline long hfind(u64 v) { u64 h = mixh(v) & hmask; while (hkey[h] != ~0ULL) { if (hkey[h] == v) return (long)h; h = (h + 1) & hmask; } return -1; }

static int recheck(long a, const long *X, const long *C) {
    for (int l = 0; l < ALL.n; l++) { u64 m = ALL.m[l]; u64 s = 0;
        for (int r = 0; r < 3; r++) s = (s + (u128)pw(3, X[r], m) * ((pw(3, C[r], m) + m - 1) % m)) % m;
        if (s != lhs_m(m, ALL.D[l], a)) return 0; }
    return 1;
}
/* stage B + C for one sorted A-triple; returns ordered lift count (or >0 at first hit in EXIST mode); fills witness */
static u64 liftcount(long a, const int *ia, u64 TB, u64 TC, long *wx, long *wc, int *have) {
    int nb = kB * kB, nc = kC * kC; int bx[3][4096], bc[3][4096]; u64 bv[3][4096];
    for (int s = 0; s < 3; s++) { int x0 = ia[s] / eA, c0 = ia[s] % eA, k = 0;
        for (int i = 0; i < kB; i++) for (int j = 0; j < kB; j++) { int x = x0 + eA * i, c = c0 + eA * j; bx[s][k] = x; bc[s][k] = c; bv[s][k++] = LB.n ? PB[(long)x * eB + c] : 0; } }
    u64 tot = 0;
    for (int i1 = 0; i1 < nb; i1++) for (int i2 = 0; i2 < nb; i2++) { u64 r = LB.n ? subm(subm(TB, bv[0][i1], LB.M), bv[1][i2], LB.M) : 0;
        for (int i3 = 0; i3 < nb; i3++) { if (LB.n && bv[2][i3] != r) continue;
            /* stage C */
            int xs[3] = {bx[0][i1], bx[1][i2], bx[2][i3]}, cs[3] = {bc[0][i1], bc[1][i2], bc[2][i3]};
            u64 v3[4096]; u64 cv[2][4096];
            for (int s = 0; s < 3; s++) { int k = 0; for (int i = 0; i < kC; i++) for (int j = 0; j < kC; j++) {
                u64 v = PC[(long)(xs[s] + eB * i) * E + (cs[s] + eB * j)]; if (s < 2) cv[s][k++] = v; else v3[k++] = v; } }
            u64 sv3[4096]; memcpy(sv3, v3, 8 * nc); qsort(sv3, nc, 8, cmpu);
            for (int k1 = 0; k1 < nc; k1++) { u64 b = subm(TC, cv[0][k1], LC.M);
                for (int k2 = 0; k2 < nc; k2++) { u64 t = subm(b, cv[1][k2], LC.M);
                    int lo = 0, hi = nc; while (lo < hi) { int md = (lo + hi) / 2; if (sv3[md] < t) lo = md + 1; else hi = md; }
                    int cnt = 0; while (lo + cnt < nc && sv3[lo + cnt] == t) cnt++;
                    if (cnt) { tot += cnt;
                        if (!*have) { int k3 = 0; while (v3[k3] != t) k3++;
                            int kk[3] = {k1, k2, k3};
                            for (int s = 0; s < 3; s++) { wx[s] = xs[s] + eB * (kk[s] / kC); wc[s] = cs[s] + eB * (kk[s] % kC); }
                            *have = 1; }
                        if (EXIST) return tot; } } } } }
    return tot;
}
static void parse_alist(const char *s, long **out, int *n) {
    *out = malloc(8 * 100000); *n = 0;
    if (strchr(s, ':')) { long lo, hi, st; sscanf(s, "%ld:%ld:%ld", &lo, &hi, &st); for (long a = lo; a < hi; a += st) (*out)[(*n)++] = a; }
    else { char b[100000]; strcpy(b, s); for (char *t = strtok(b, ","); t; t = strtok(NULL, ",")) (*out)[(*n)++] = atol(t); }
}
int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage\n"); return 1; }
    E = atoi(argv[1]); eA = atoi(argv[2]); eB = atoi(argv[3]); EXIST = argc > 8 && !strcmp(argv[8], "exist");
    parse(argv[4], &LA); parse(argv[5], &LB); parse(argv[6], &LC);
    { lens_t *Ls[3] = {&LA, &LB, &LC}; ALL.n = 0; for (int q = 0; q < 3; q++) for (int l = 0; l < Ls[q]->n; l++) { ALL.m[ALL.n] = Ls[q]->m[l]; ALL.D[ALL.n++] = Ls[q]->D[l]; } }
    kB = eB / eA; kC = E / eB;
    long *as; int na; parse_alist(argv[7], &as, &na);
    PA = malloc(8L * eA * eA); for (int x = 0; x < eA; x++) for (int c = 0; c < eA; c++) PA[x * eA + c] = pairval(&LA, x, c);
    PB = malloc(8L * eB * eB); if (LB.n) for (int x = 0; x < eB; x++) for (int c = 0; c < eB; c++) PB[(long)x * eB + c] = pairval(&LB, x, c);
    PC = malloc(8L * E * E);
    #pragma omp parallel for schedule(dynamic, 16)
    for (int x = 0; x < E; x++) for (int c = 0; c < E; c++) PC[(long)x * E + c] = pairval(&LC, x, c);
    buildA();
    fprintf(stderr, "E=%d eA=%d eB=%d |A|=%d |B|=%d |C|=%d MA=%llu MC=%llu\n", E, eA, eB, LA.n, LB.n, LC.n, LA.M, LC.M);
    u64 grand = 0; int alive = 0; int N = eA * eA;
    for (int ai = 0; ai < na; ai++) {
        long a = as[ai]; u64 TA = target(&LA, a), TB = LB.n ? target(&LB, a) : 0, TC = target(&LC, a);
        u64 cnt = 0, nAs = 0; int have = 0; long wx[3], wc[3]; volatile int stop = 0;
        #pragma omp parallel
        { u64 lc = 0, lA = 0; int lh = 0; long lx[3], lcx[3];
          #pragma omp for schedule(dynamic, 8)
          for (int i1 = 0; i1 < N; i1++) { if (stop) continue;
            u64 b = subm(TA, PA[i1], LA.M);
            for (int i2 = i1; i2 < N && !stop; i2++) { long h = hfind(subm(b, PA[i2], LA.M)); if (h < 0) continue;
                for (uint32_t q = hstart[h]; q < hstart[h] + hcnt[h]; q++) { int i3 = hidx[q]; if (i3 < i2) continue;
                    int ia[3] = {i1, i2, i3}; lA++;
                    u64 perms = (i1 == i2 && i2 == i3) ? 1 : (i1 == i2 || i2 == i3) ? 3 : 6;
                    u64 k = liftcount(a, ia, TB, TC, lx, lcx, &lh);
                    lc += perms * k;
                    if (k && EXIST) { stop = 1; break; } } } }
          #pragma omp critical
          { cnt += lc; nAs += lA; if (lh && !have) { have = 1; memcpy(wx, lx, sizeof wx); memcpy(wc, lcx, sizeof wc); } } }
        grand += cnt; alive += cnt > 0;
        printf("a=%ld Atriples(sorted)=%llu count=%llu", a, nAs, cnt);
        if (have) printf(" witness x=(%ld,%ld,%ld) c=(%ld,%ld,%ld) recheck=%s", wx[0], wx[1], wx[2], wc[0], wc[1], wc[2], recheck(a, wx, wc) ? "OK" : "BAD");
        printf("\n"); fflush(stdout);
    }
    printf("TOTAL count=%llu alive_a=%d of %d\n", grand, alive, na);
    return 0;
}
