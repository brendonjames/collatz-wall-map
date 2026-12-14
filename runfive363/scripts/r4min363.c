/* Build 363 P0: C port of Build 337's full R = 4 ghost sieve (full337.py), with prime subsets for the minimal-core search.
   Ghost:  mult * 2^(a+9) - K = 3^a3 (3^c1 - 1) + 3^a4 (3^c2 - 1)      (real ghost: mult = 1, K = 512, a >= 1458)
   Lenses: the given odd primes p (caller guarantees ord_p(2), ord_p(3) | E) and the 2-adic lens mod 2^k2 (k2 = 0: off).
   With alarge = 1 the 2-adic left side is (-K) mod 2^k2 (a + 9 >= k2); with alarge = 0 it is honest (mult*2^(a+9) - K) for the actual a.
   Every (a3, c1, a4, c2) mod E is covered for each a in the list: the vector LHS(a) - P(a3,c1) is looked up (hash) among the P(a4,c2).
   A zero count is an exact kill; positive counts are re-checked exactly on reported tuples.
   usage: r4min363 E k2 alarge mult K aspec primes [probe]
      aspec: "step:S" (a = 0, S, 2S, ...) or "step:S:mod:M:r1,r2,..." (keep a with a mod M in the list) or "list:a1,a2,..."
      primes: comma list; probe: "a,a3,c1,a4,c2" -> reports whether that tuple survives
   output: survivors, alive a residues, (a3,c1) classes, c1 residue v2 profile, first tuples */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned long long u64;
static int E, NL; static u64 mods[64], key[64]; static u64 *T3[64], *T2[64];
static u64 Kmod[64];
typedef struct { u64 h; uint32_t cnt; uint32_t first; } slot;
static slot *tab; static u64 tmask;
static inline u64 mix(u64 x) { x ^= x >> 31; x *= 0x7fb5d329728ea185ULL; x ^= x >> 27; x *= 0x81dadef4bc2dd44dULL; x ^= x >> 33; return x; }
static inline u64 hP(int x, int c) { u64 h = 0; for (int l = 0; l < NL; l++) { u64 m = mods[l]; h += key[l] * ((T3[l][x] * ((T3[l][c] + m - 1) % m)) % m); } return h; }
static void ins(u64 h, uint32_t idx) { u64 i = mix(h) & tmask; while (tab[i].cnt && tab[i].h != h) i = (i + 1) & tmask; if (!tab[i].cnt) { tab[i].h = h; tab[i].first = idx; } tab[i].cnt++; }
static inline uint32_t look(u64 h, uint32_t *first) { u64 i = mix(h) & tmask; while (tab[i].cnt) { if (tab[i].h == h) { *first = tab[i].first; return tab[i].cnt; } i = (i + 1) & tmask; } return 0; }
static u64 modstr(const char *s, u64 m) { /* decimal string (maybe negative) mod m */
    int neg = (*s == '-'); if (neg) s++; unsigned __int128 r = 0; for (; *s; s++) r = (r * 10 + (*s - '0')) % m; u64 v = (u64)r; return neg ? (m - v) % m : v; }
static int v2i(int x) { if (!x) return 99; int k = 0; while (!(x & 1)) { x >>= 1; k++; } return k; }
int main(int argc, char **argv) {
    if (argc < 8) { fprintf(stderr, "usage\n"); return 1; }
    E = atoi(argv[1]); int k2 = atoi(argv[2]); int alarge = atoi(argv[3]); u64 mult = strtoull(argv[4], 0, 10); const char *Ks = argv[5];
    char *aspec = argv[6]; char *pl = argv[7]; int probe[5] = {-1}; if (argc > 8) sscanf(argv[8], "%d,%d,%d,%d,%d", &probe[0], &probe[1], &probe[2], &probe[3], &probe[4]);
    NL = 0; for (char *t = strtok(pl, ","); t; t = strtok(NULL, ",")) mods[NL++] = strtoull(t, 0, 10);
    int np = NL; if (k2 > 0) mods[NL++] = 1ULL << k2;
    u64 seed = 0x9e3779b97f4a7c15ULL ^ (u64)E * 1315423911ULL;
    for (int l = 0; l < NL; l++) { seed = mix(seed + l + 1); key[l] = seed | 1; Kmod[l] = modstr(Ks, mods[l]);
        T3[l] = malloc(sizeof(u64) * E); T2[l] = malloc(sizeof(u64) * E); u64 x = 1, y = 1;
        for (int i = 0; i < E; i++) { T3[l][i] = x; T2[l][i] = y; x = x * 3 % mods[l]; y = y * 2 % mods[l]; } }
    /* a list */
    int *al = malloc(sizeof(int) * E); int na = 0;
    if (!strncmp(aspec, "list:", 5)) { for (char *t = strtok(aspec + 5, ","); t; t = strtok(NULL, ",")) al[na++] = atoi(t); }
    else { int S = 1, M = 0; int keep[4096]; int nk = 0; char buf[8192]; strcpy(buf, aspec);
        char *p = strtok(buf, ":"); p = strtok(NULL, ":"); S = atoi(p); p = strtok(NULL, ":");
        if (p && !strcmp(p, "mod")) { p = strtok(NULL, ":"); M = atoi(p); p = strtok(NULL, ":"); for (char *t = strtok(p, ","); t; t = strtok(NULL, ",")) keep[nk++] = atoi(t); }
        for (int a = 0; a < E; a += S) { if (M) { int ok = 0; for (int j = 0; j < nk; j++) if (a % M == keep[j]) ok = 1; if (!ok) continue; } al[na++] = a; } }
    double t0 = omp_get_wtime();
    u64 n2 = (u64)E * E; u64 ts = 1; while (ts < 2 * n2) ts <<= 1; tmask = ts - 1; tab = calloc(ts, sizeof(slot));
    for (int x = 0; x < E; x++) for (int c = 0; c < E; c++) ins(hP(x, c), (uint32_t)(x * E + c));
    double tb = omp_get_wtime() - t0;
    u64 total = 0; int alive_a[4096]; int nalive = 0; static unsigned char clsAlive[1]; int probe_hit = 0;
    unsigned char *c1seen = calloc(E, 1); u64 ncls = 0;
    int ftup[20][5]; int nf = 0;
    #pragma omp parallel for schedule(dynamic, 1) reduction(+:total, ncls)
    for (int ia = 0; ia < na; ia++) {
        int a = al[ia]; u64 L[64];
        for (int l = 0; l < NL; l++) {
            u64 m = mods[l];
            if (k2 > 0 && l == NL - 1) { if (alarge) L[l] = (m - Kmod[l]) % m; else { /* honest: mult*2^(a+9) - K with the actual a */ u64 t = 1; for (int i = 0; i < a + 9 && t; i++) t = t * 2 % m; L[l] = (mult % m * t % m + m - Kmod[l]) % m; } }
            else L[l] = ((mult % m) * T2[l][(a + 9) % E] % m + m - Kmod[l]) % m;
        }
        u64 sub = 0, cls = 0;
        for (int x = 0; x < E; x++) for (int c = 0; c < E; c++) {
            u64 h = 0; for (int l = 0; l < NL; l++) { u64 m = mods[l]; u64 P = (T3[l][x] * ((T3[l][c] + m - 1) % m)) % m; h += key[l] * ((L[l] + m - P) % m); }
            uint32_t first; uint32_t k = look(h, &first);
            if (k) { sub += k; cls++; c1seen[c] = 1;
                if (probe[0] == a && probe[1] == x && probe[2] == c) { /* is the probe's (a4,c2) among the matches? */ if (hP(probe[3], probe[4]) == h) probe_hit = 1; }
                #pragma omp critical
                { if (nf < 20) { ftup[nf][0] = a; ftup[nf][1] = x; ftup[nf][2] = c; ftup[nf][3] = first / E; ftup[nf][4] = first % E; nf++; } }
            }
        }
        total += sub; ncls += cls;
        if (sub) {
            #pragma omp critical
            { alive_a[nalive++] = a; }
        }
    }
    /* exact re-check of reported tuples */
    int bad = 0;
    for (int i = 0; i < nf; i++) { int a = ftup[i][0], x = ftup[i][1], c = ftup[i][2], x2 = ftup[i][3], c2 = ftup[i][4];
        for (int l = 0; l < NL; l++) { u64 m = mods[l]; u64 Ll;
            if (k2 > 0 && l == NL - 1) { if (alarge) Ll = (m - Kmod[l]) % m; else { u64 t = 1; for (int j = 0; j < a + 9 && t; j++) t = t * 2 % m; Ll = (mult % m * t % m + m - Kmod[l]) % m; } }
            else Ll = ((mult % m) * T2[l][(a + 9) % E] % m + m - Kmod[l]) % m;
            u64 r = ((T3[l][x] * ((T3[l][c] + m - 1) % m)) % m + (T3[l][x2] * ((T3[l][c2] + m - 1) % m)) % m) % m;
            if (r != Ll) { bad++; break; } } }
    int prof[100] = {0}; int nc1 = 0; for (int c = 0; c < E; c++) if (c1seen[c]) { nc1++; prof[v2i(c)]++; }
    printf("E=%d lenses=%d primes+%s a-residues=%d: survivors %llu; alive a %d; (a,a3,c1) classes %llu; c1 residues %d v2-profile", E, np, k2 ? "2adic" : "none", na, total, nalive, ncls, nc1);
    for (int k = 0; k < 100; k++) if (prof[k]) printf(" %d:%d", k, prof[k]);
    printf("; reported tuples re-checked exactly: %d bad of %d", bad, nf);
    if (probe[0] >= 0) printf("; probe (%d,%d,%d,%d,%d) %s", probe[0], probe[1], probe[2], probe[3], probe[4], probe_hit ? "FOUND" : "absent");
    printf("; build %.2fs total %.2fs\n", tb, omp_get_wtime() - t0);
    if (nalive) { printf("  alive a:"); for (int i = 0; i < nalive; i++) printf(" %d", alive_a[i]); printf("\n"); }
    if (nf) { printf("  first:"); for (int i = 0; i < nf && i < 6; i++) printf(" (%d,%d,%d,%d,%d)", ftup[i][0], ftup[i][1], ftup[i][2], ftup[i][3], ftup[i][4]); printf("\n"); }
    return 0;
}
