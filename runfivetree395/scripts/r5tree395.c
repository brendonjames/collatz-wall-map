/* r5tree395.c -- the lifting kernel of the base-q run-count sieve (Build 395).
   Input (binary int64 file, written by eng395.py): one node class.
     nfree, nstages, want, cap
     coeffs[nfree]                         (+1 / -1)
     for each stage s: L_s, nlens_s, then per lens:
        G, Kmod, kind (0 = coset table, 1 = power test), isnew (1 if its q-clock does not divide L_(s-1)),
        pw[L_s]   (q^e mod G, e < L_s)
        kind 0: size, sorted elems[size];   kind 1: inv, size   (v in coset  <=>  (v*inv)^size == 1 mod G)
     nbase, base[nbase][nfree]  (residues mod L_0, already through the base meet-in-the-middle)
   (The file starts with q, the base.)
   Stage 0 lenses are applied to the base tuples; each later stage lifts e -> e + L_(s-1) k (k < L_s/L_(s-1)) and applies its lenses.
   The lift is a meet-in-the-middle on one PIVOT lens (a new lens of the stage with the smallest coset): left half / right half of the
   coordinates, every left lift x every coset element looked up among the sorted right lifts.  Every full survivor is re-checked on
   every lens of every stage with plain arithmetic before it is counted.  Output: "ALIVE count first-tuple" or "DEAD 0", plus per-stage
   tallies.  The count is exact up to cap.  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef int64_t i64; typedef unsigned __int128 u128;
typedef struct { i64 G, K, kind, isnew, *pw, size, *el, inv; } Lens;
static int nf, ns, want; static i64 cap, Q;
static i64 co[16]; static i64 Ls[8]; static int nl[8]; static Lens *lens[8];
static i64 found = 0; static i64 first[16]; static int have_first = 0;
static i64 reach[8];
static FILE *fi;
static i64 rd(void) { i64 x; if (fread(&x, 8, 1, fi) != 1) { fprintf(stderr, "short read\n"); exit(2); } return x; }
static i64 mulm(i64 a, i64 b, i64 m) { return (i64)((u128)(uint64_t)a * (uint64_t)b % (uint64_t)m); }
static i64 powm(i64 b, i64 e, i64 m) { i64 r = 1 % m; b %= m; while (e) { if (e & 1) r = mulm(r, b, m); b = mulm(b, b, m); e >>= 1; } return r; }
static int member(Lens *p, i64 v) {
    if (p->kind == 0) { i64 lo = 0, hi = p->size - 1; while (lo <= hi) { i64 md = (lo + hi) / 2; if (p->el[md] == v) return 1; if (p->el[md] < v) lo = md + 1; else hi = md - 1; } return 0; }
    if (v == 0) return 0;
    return powm(mulm(v, p->inv, p->G), p->size, p->G) == 1;
}
static i64 lensval(Lens *p, i64 *e, i64 L) {
    i64 v = p->K;
    for (int j = 0; j < nf; j++) { i64 t = p->pw[e[j] % L]; v += (co[j] > 0) ? t : (p->G - t); if (v >= p->G) v -= p->G; }
    return v;
}
static int stage_ok(int s, i64 *e, int skip) {
    for (int i = 0; i < nl[s]; i++) { if (i == skip) continue; Lens *p = &lens[s][i]; if (!member(p, lensval(p, e, Ls[s]))) return 0; }
    return 1;
}
static i64 nrecheck_bad = 0;
static int full_recheck(i64 *e) {       /* independent of the pw tables: plain modular powers */
    for (int s = 0; s < ns; s++) for (int i = 0; i < nl[s]; i++) { Lens *p = &lens[s][i];
        i64 v = p->K % p->G;
        for (int j = 0; j < nf; j++) { i64 t = powm(Q, e[j], p->G); v = (co[j] > 0) ? (v + t) % p->G : (v + p->G - t) % p->G; }
        if (!member(p, v)) return 0; }
    return 1;
}
typedef struct { i64 v; int idx; } VI;
static int cmpvi(const void *a, const void *b) { i64 x = ((VI *)a)->v, y = ((VI *)b)->v; return x < y ? -1 : x > y; }
static int done(void) { return (!want && found > 0) || found >= cap; }
static void rec(int s, i64 *e);
static void lift(int s, i64 *e) {           /* lift e (mod L_(s-1)) to stage s */
    i64 f = Ls[s] / Ls[s - 1], P = Ls[s - 1];
    int h = nf / 2, r = nf - h;
    i64 nlft = 1, nrgt = 1; for (int j = 0; j < h; j++) nlft *= f; for (int j = 0; j < r; j++) nrgt *= f;
    /* pivot: new lens with smallest coset (kind 0) */
    int piv = -1; i64 best = -1;
    for (int i = 0; i < nl[s]; i++) { Lens *p = &lens[s][i]; if (!p->isnew || p->kind != 0) continue; if (piv < 0 || p->size < best) { piv = i; best = p->size; } }
    i64 x[16];
    if (piv < 0 || best > 4096) {          /* plain enumeration */
        i64 tot = nlft * nrgt;
        for (i64 c = 0; c < tot && !done(); c++) {
            i64 t = c; for (int j = 0; j < nf; j++) { x[j] = e[j] + P * (t % f); t /= f; }
            if (stage_ok(s, x, -1)) rec(s + 1, x);
        }
        return;
    }
    Lens *p = &lens[s][piv]; i64 G = p->G, L = Ls[s];
    VI *R = malloc(sizeof(VI) * nrgt);
    for (i64 c = 0; c < nrgt; c++) {
        i64 t = c, v = 0;
        for (int j = h; j < nf; j++) { i64 xx = e[j] + P * (t % f); t /= f; i64 w = p->pw[xx % L]; v += co[j] > 0 ? w : G - w; if (v >= G) v -= G; }
        R[c].v = v; R[c].idx = (int)c;
    }
    qsort(R, nrgt, sizeof(VI), cmpvi);
    for (i64 c = 0; c < nlft && !done(); c++) {
        i64 t = c, v = p->K;
        for (int j = 0; j < h; j++) { x[j] = e[j] + P * (t % f); t /= f; i64 w = p->pw[x[j] % L]; v += co[j] > 0 ? w : G - w; if (v >= G) v -= G; }
        for (i64 k = 0; k < p->size && !done(); k++) {
            i64 need = (p->el[k] - v) % G; if (need < 0) need += G;
            i64 lo = 0, hi = nrgt;
            while (lo < hi) { i64 md = (lo + hi) / 2; if (R[md].v < need) lo = md + 1; else hi = md; }
            for (i64 q = lo; q < nrgt && R[q].v == need && !done(); q++) {
                i64 tt = R[q].idx; for (int j = h; j < nf; j++) { x[j] = e[j] + P * (tt % f); tt /= f; }
                if (stage_ok(s, x, piv)) rec(s + 1, x);
            }
        }
    }
    free(R);
}
static void rec(int s, i64 *e) {
    if (s == ns) {
        if (!full_recheck(e)) { nrecheck_bad++; return; }
        found++;
        if (!have_first) { memcpy(first, e, sizeof(i64) * nf); have_first = 1; }
        return;
    }
    reach[s]++;
    lift(s, e);
}
int main(int argc, char **argv) {
    fi = fopen(argv[1], "rb"); if (!fi) { perror("spec"); return 2; }
    Q = rd(); nf = (int)rd(); ns = (int)rd(); want = (int)rd(); cap = rd();
    for (int j = 0; j < nf; j++) co[j] = rd();
    for (int s = 0; s < ns; s++) {
        Ls[s] = rd(); nl[s] = (int)rd(); lens[s] = calloc(nl[s] + 1, sizeof(Lens));
        for (int i = 0; i < nl[s]; i++) {
            Lens *p = &lens[s][i]; p->G = rd(); p->K = rd(); p->kind = rd(); p->isnew = rd();
            p->pw = malloc(sizeof(i64) * Ls[s]); for (i64 k = 0; k < Ls[s]; k++) p->pw[k] = rd();
            if (p->kind == 0) { p->size = rd(); p->el = malloc(sizeof(i64) * (p->size + 1)); for (i64 k = 0; k < p->size; k++) p->el[k] = rd(); }
            else { p->inv = rd(); p->size = rd(); }
        }
    }
    i64 nb = rd(); i64 e[16]; i64 pass0 = 0;
    for (i64 b = 0; b < nb; b++) {
        for (int j = 0; j < nf; j++) e[j] = rd();
        if (done()) continue;
        if (!stage_ok(0, e, -1)) continue;
        pass0++;
        if (ns == 1) { rec(1, e); continue; }
        rec(1, e) ;
    }
    printf("%s %lld", found ? "ALIVE" : "DEAD", (long long)found);
    if (have_first) { printf(" ["); for (int j = 0; j < nf; j++) printf("%s%lld", j ? "," : "", (long long)first[j]); printf("]"); }
    printf(" pass0 %lld recheck_bad %lld reach", (long long)pass0, (long long)nrecheck_bad); for (int s = 1; s < ns; s++) printf(" %lld", (long long)reach[s]); printf("\n");
    (void)full_recheck;
    return 0;
}
