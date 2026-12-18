/* Build 525 E2: four-level on-the-fly lifter for the base-3 R = 5 ghost on the blind class a = 1152 mod 2304.
 * Built on 420's working three-level engine (r5kill420.c; the checkpoint's r5ghost420.c does not compile, brace mismatch,
 * so the working sibling was used as the base).  Levels A (144) / B (576) / C (4608) are 420's, unchanged.
 * NEW level D, on the fly: every ordered tuple (x_r, c_r mod 4608) that survives C is lifted to clock 18432
 * (x_r + 4608 i, c_r + 4608 j, i, j = 0..3: 16 lifts per slot, 4096 per tuple) and tested at the D lenses
 * 12289, 147457 and mod 8192 by a 16 x 16 meet-in-the-middle against the sorted third slot.  No 18432 x 18432 pair table
 * is ever built (451's 2.7 GB wall): D pair values are computed from small power tables per tuple.
 * The 8 sub-classes a_i = a0 + 2304 i (mod 18432), i = 0..7, share the levels A..C (every A..C lens has 2-order dividing 2304)
 * and differ only in the D targets, so one pass serves all 8.
 * PLANT mode: targets at every level are replaced by the value of a random tuple mod 18432; the run must report that tuple
 * ALIVE at level D (lethal control: the D filter cannot be silently killing everything).
 * usage: lift525 a0 Amods Bmods Cmods Dmods [plant seed]      (env PRICE=1: count A-triples and B-surviving lifts only, to price the run)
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
/* ---------------- level D (new) ---------------- */
#define ED 18432
#define NSUB 8
static lens_t LD; static u64 *P3D[8];              /* P3D[l][e] = 3^e mod m_l, e < ED */
static u64 TD[NSUB][8];                             /* per sub-class, per D lens target residue */
static long A0; static int PRICE = 0;
static int planted = 0; static long PX[3], PC3[3];  /* planted tuple mod ED */
static inline u64 pairD(int l, long x, long c) { u64 m = LD.m[l]; return (u128)P3D[l][x % ED] * ((P3D[l][c % ED] + m - 1) % m) % m; }
static inline u64 packD(const u64 *r) { u64 k = 0; for (int l = 0; l < LD.n; l++) k = k * LD.m[l] + r[l]; return k; }
/* one ordered C-surviving tuple mod 4608: counts its lifts mod ED that pass D, for every sub-class; mult = orderings */
static u64 dsurv[NSUB], dtup[NSUB]; static long dwx[NSUB][3], dwc[NSUB][3]; static int dhave[NSUB]; static u64 plant_hit = 0;
static void levelD(const int *xs, const int *cs, u64 mult, u64 *ls, u64 *lt, long (*lwx)[3], long (*lwc)[3], int *lh, u64 *lph) {
    u64 r[3][16][8]; long lx[3][16], lcc[3][16];
    for (int s = 0; s < 3; s++) { int k = 0; for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) { long x = xs[s] + E * i, c = cs[s] + E * j; lx[s][k] = x; lcc[s][k] = c;
        for (int l = 0; l < LD.n; l++) r[s][k][l] = pairD(l, x, c); k++; } }
    for (int sub = 0; sub < NSUB; sub++) { u64 cnt = 0;
        u64 key3[16]; for (int k = 0; k < 16; k++) key3[k] = packD(r[2][k]);
        for (int k1 = 0; k1 < 16; k1++) for (int k2 = 0; k2 < 16; k2++) { u64 t[8];
            for (int l = 0; l < LD.n; l++) { u64 m = LD.m[l]; t[l] = (TD[sub][l] + 2 * m - r[0][k1][l] - r[1][k2][l]) % m; }
            u64 kt = packD(t);
            for (int k3 = 0; k3 < 16; k3++) if (key3[k3] == kt) { cnt++;
                if (!lh[sub]) { lh[sub] = 1; lwx[sub][0] = lx[0][k1]; lwx[sub][1] = lx[1][k2]; lwx[sub][2] = lx[2][k3]; lwc[sub][0] = lcc[0][k1]; lwc[sub][1] = lcc[1][k2]; lwc[sub][2] = lcc[2][k3]; }
                if (planted && sub == 0 && lx[0][k1] == PX[0] && lx[1][k2] == PX[1] && lx[2][k3] == PX[2] && lcc[0][k1] == PC3[0] && lcc[1][k2] == PC3[1] && lcc[2][k3] == PC3[2]) (*lph)++; } }
        if (cnt) { ls[sub] += mult * cnt; lt[sub] += mult; } }
}
/* stage B + C (420's, enumerating every C hit) then D */
static u64 liftcountD(const int *ia, u64 TB, u64 TC, u64 perms, u64 *ls, u64 *lt, long (*lwx)[3], long (*lwc)[3], int *lh, u64 *lph) {
    int nb = kB * kB, nc = kC * kC; int bx[3][4096], bc[3][4096]; u64 bv[3][4096];
    for (int s = 0; s < 3; s++) { int x0 = ia[s] / eA, c0 = ia[s] % eA, k = 0;
        for (int i = 0; i < kB; i++) for (int j = 0; j < kB; j++) { int x = x0 + eA * i, c = c0 + eA * j; bx[s][k] = x; bc[s][k] = c; bv[s][k++] = LB.n ? PB[(long)x * eB + c] : 0; } }
    u64 tot = 0;
    for (int i1 = 0; i1 < nb; i1++) for (int i2 = 0; i2 < nb; i2++) { u64 r = LB.n ? subm(subm(TB, bv[0][i1], LB.M), bv[1][i2], LB.M) : 0;
        for (int i3 = 0; i3 < nb; i3++) { if (LB.n && bv[2][i3] != r) continue;
            if (PRICE) { tot++; continue; }   /* pricing mode: count B-surviving lift triples only */
            int xs[3] = {bx[0][i1], bx[1][i2], bx[2][i3]}, cs[3] = {bc[0][i1], bc[1][i2], bc[2][i3]};
            u64 v3[4096]; u64 cv[2][4096];
            for (int s = 0; s < 3; s++) { int k = 0; for (int i = 0; i < kC; i++) for (int j = 0; j < kC; j++) {
                u64 v = PC[(long)(xs[s] + eB * i) * E + (cs[s] + eB * j)]; if (s < 2) cv[s][k++] = v; else v3[k++] = v; } }
            for (int k1 = 0; k1 < nc; k1++) { u64 b = subm(TC, cv[0][k1], LC.M);
                for (int k2 = 0; k2 < nc; k2++) { u64 t = subm(b, cv[1][k2], LC.M);
                    for (int k3 = 0; k3 < nc; k3++) if (v3[k3] == t) { tot++;
                        int X[3] = {xs[0] + eB * (k1 / kC), xs[1] + eB * (k2 / kC), xs[2] + eB * (k3 / kC)}, C[3] = {cs[0] + eB * (k1 % kC), cs[1] + eB * (k2 % kC), cs[2] + eB * (k3 % kC)};
                        levelD(X, C, perms, ls, lt, lwx, lwc, lh, lph); } } } } }
    return tot;
}
static int recheckD(long a, const long *X, const long *C) { /* plain pow on every lens A..D, exponents mod ED, a mod ED */
    lens_t *Ls[2] = {&ALL, &LD};
    for (int q = 0; q < 2; q++) for (int l = 0; l < Ls[q]->n; l++) { u64 m = Ls[q]->m[l]; u64 s = 0;
        for (int r = 0; r < 3; r++) s = (s + (u128)pw(3, X[r], m) * ((pw(3, C[r], m) + m - 1) % m)) % m;
        u64 want; if (planted) { want = 0; for (int r = 0; r < 3; r++) want = (want + (u128)pw(3, PX[r], m) * ((pw(3, PC3[r], m) + m - 1) % m)) % m; }
        else want = lhs_m(m, Ls[q]->D[l], a);
        if (s != want) return 0; }
    return 1;
}
static u64 plantT(lens_t *L) { u64 r[32]; for (int l = 0; l < L->n; l++) { u64 m = L->m[l]; u64 s = 0; for (int q = 0; q < 3; q++) s = (s + (u128)pw(3, PX[q], m) * ((pw(3, PC3[q], m) + m - 1) % m)) % m; r[l] = s; } return crt(L, r); }
int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage\n"); return 1; }
    A0 = atol(argv[1]); PRICE = getenv("PRICE") != 0; E = 4608; eA = 144; eB = 576;
    parse(argv[2], &LA); parse(argv[3], &LB); parse(argv[4], &LC); parse(argv[5], &LD);
    if (argc > 7 && !strcmp(argv[6], "plant")) { planted = 1; srand(atoi(argv[7])); for (int q = 0; q < 3; q++) { PX[q] = rand() % ED; PC3[q] = 1 + rand() % (ED - 1); }
        /* canonical slot order = the engine's sorted A-index order, so the planted tuple is enumerated exactly as written */
        for (int i = 0; i < 3; i++) for (int j = 0; j < 2 - i; j++) { long ki = (PX[j] % 144) * 144 + PC3[j] % 144, kj = (PX[j + 1] % 144) * 144 + PC3[j + 1] % 144;
            if (ki > kj) { long t = PX[j]; PX[j] = PX[j + 1]; PX[j + 1] = t; t = PC3[j]; PC3[j] = PC3[j + 1]; PC3[j + 1] = t; } } }
    { lens_t *Ls[3] = {&LA, &LB, &LC}; ALL.n = 0; for (int q = 0; q < 3; q++) for (int l = 0; l < Ls[q]->n; l++) { ALL.m[ALL.n] = Ls[q]->m[l]; ALL.D[ALL.n++] = Ls[q]->D[l]; } }
    for (int l = 0; l < LD.n; l++) { u64 m = LD.m[l]; if (LD.D[l] ? (ED % (1 << (LD.D[l] - 2))) : (pw(3, ED, m) != 1 || pw(2, ED, m) != 1)) { fprintf(stderr, "bad D lens %llu\n", m); return 2; }
        P3D[l] = malloc(8 * ED); P3D[l][0] = 1 % m; for (int e = 1; e < ED; e++) P3D[l][e] = (u128)P3D[l][e - 1] * 3 % m; }
    kB = eB / eA; kC = E / eB;
    PA = malloc(8L * eA * eA); for (int x = 0; x < eA; x++) for (int c = 0; c < eA; c++) PA[x * eA + c] = pairval(&LA, x, c);
    PB = malloc(8L * eB * eB); if (LB.n) for (int x = 0; x < eB; x++) for (int c = 0; c < eB; c++) PB[(long)x * eB + c] = pairval(&LB, x, c);
    PC = malloc(8L * E * E);
    #pragma omp parallel for schedule(dynamic, 16)
    for (int x = 0; x < E; x++) for (int c = 0; c < E; c++) PC[(long)x * E + c] = pairval(&LC, x, c);
    buildA();
    u64 TA, TB, TC;
    if (planted) { TA = plantT(&LA); TB = LB.n ? plantT(&LB) : 0; TC = plantT(&LC); for (int sub = 0; sub < NSUB; sub++) for (int l = 0; l < LD.n; l++) { lens_t one = LD; (void)one;
            u64 m = LD.m[l], s = 0; for (int q = 0; q < 3; q++) s = (s + (u128)pw(3, PX[q], m) * ((pw(3, PC3[q], m) + m - 1) % m)) % m; TD[sub][l] = s; } }
    else { TA = target(&LA, A0); TB = LB.n ? target(&LB, A0) : 0; TC = target(&LC, A0);
        for (int sub = 0; sub < NSUB; sub++) for (int l = 0; l < LD.n; l++) TD[sub][l] = lhs_m(LD.m[l], LD.D[l], A0 + 2304L * sub); }
    printf("# E=%d -> ED=%d, a0=%ld (sub-classes a0 + 2304 i mod %d), |A|=%d |B|=%d |C|=%d |D|=%d, MD=%llu%s\n", E, ED, A0, ED, LA.n, LB.n, LC.n, LD.n, LD.M,
        planted ? " PLANT" : ""); if (planted) printf("# planted x=(%ld,%ld,%ld) c=(%ld,%ld,%ld)\n", PX[0], PX[1], PX[2], PC3[0], PC3[1], PC3[2]); fflush(stdout);
    double t0 = omp_get_wtime(); int N = eA * eA; u64 Ccount = 0, nAs = 0;
    #pragma omp parallel
    { u64 ls[NSUB] = {0}, lt[NSUB] = {0}, lc = 0, lA = 0, lph = 0; int lh[NSUB] = {0}; long lwx[NSUB][3], lwc[NSUB][3];
      #pragma omp for schedule(dynamic, 4)
      for (int i1 = 0; i1 < N; i1++) { u64 b = subm(TA, PA[i1], LA.M);
        for (int i2 = i1; i2 < N; i2++) { long h = hfind(subm(b, PA[i2], LA.M)); if (h < 0) continue;
            for (uint32_t q = hstart[h]; q < hstart[h] + hcnt[h]; q++) { int i3 = hidx[q]; if (i3 < i2) continue;
                int ia[3] = {i1, i2, i3}; lA++;
                u64 perms = (i1 == i2 && i2 == i3) ? 1 : (i1 == i2 || i2 == i3) ? 3 : 6;
                lc += perms * liftcountD(ia, TB, TC, perms, ls, lt, lwx, lwc, lh, &lph); } } }
      #pragma omp critical
      { Ccount += lc; nAs += lA; plant_hit += lph; for (int s = 0; s < NSUB; s++) { dsurv[s] += ls[s]; dtup[s] += lt[s]; if (lh[s] && !dhave[s]) { dhave[s] = 1; memcpy(dwx[s], lwx[s], sizeof dwx[s]); memcpy(dwc[s], lwc[s], sizeof dwc[s]); } } } }
    if (PRICE){ printf("PRICE: sorted A-triples %llu, B-surviving lift triples (weighted by orderings) %llu; each costs a %d x %d C scan of %d [%.1fs]\n", nAs, Ccount, kC * kC, kC * kC, kC * kC, omp_get_wtime() - t0); return 0; }
    printf("level C (clock 4608): sorted A-triples %llu, ordered C-surviving tuples %llu\n", nAs, Ccount);
    int alive = 0;
    for (int s = 0; s < NSUB; s++) { long a = A0 + 2304L * s; alive += dsurv[s] > 0;
        printf("sub-class a = %ld mod %d: C-tuples with a live lift %llu, ordered D-survivors mod %d: %llu%s", a, ED, dtup[s], ED, dsurv[s], dsurv[s] ? "" : " (KILLED)");
        if (dhave[s]) printf("; witness x=(%ld,%ld,%ld) c=(%ld,%ld,%ld) plain-pow recheck %s", dwx[s][0], dwx[s][1], dwx[s][2], dwc[s][0], dwc[s][1], dwc[s][2], recheckD(a, dwx[s], dwc[s]) ? "OK" : "BAD");
        printf("\n"); if (planted) break; }
    if (planted) printf("PLANT: planted tuple found among level-D survivors: %s (%llu)\n", plant_hit ? "ALIVE" : "LOST", plant_hit);
    else printf("SUMMARY a0=%ld: %d of %d sub-classes alive at clock %d [%.1fs]\n", A0, alive, NSUB, ED, omp_get_wtime() - t0);
    return 0;
}
