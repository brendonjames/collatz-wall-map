/* Build 539 E1: atomop539.c, the deterministic pair operator of 499 (op499.py) in C, with piece LENGTHS kept on an exact
   atom ladder instead of a grid.  Same rules as op499 (470's chain): state = neighbour pair (yA, lA, S, c, lB);
   one step enumerates every digit with weight 1/q (no sampling): stretch by lam = p/q, A's phase -> frac(lam yA + d/q),
   an exact space stretches (c = 0) or a coin space gets frac(lam S + d'/q) (c = 1, q more branches); measure
   KC += 2 kc(lam lA, S mod 1, lam lB), KV += 2 G(lam lB); cut both pieces by the gaps (k + a/p, k + (a+1)/p); emit B's
   sister pairs and the bridge (last child of A, space, first child of B); a swallowed A re-pairs with its left neighbour X
   read from the current pairs whose right element is A (first-order closure); a double swallow is dropped (weight reported).
   What changed against 499:
     * lengths are atoms: every distinct post-cut length value (to 1e-12) is its own atom; after each step only the MAXA
       heaviest atoms are kept and the others are moved to the nearest kept atom (by value).  No length grid at all.
     * phases (yA, and the fractional part of every space) live on a grid of N = 256 (or as given); an exact space keeps
       its integer part exactly (S = n + j/N), and turns into a coin once it reaches SC.
     * open-addressing hash tables in C; the kernel G is 499's table (2^20 points, trapezoid integrals).
   Power iteration renormalises every step; the family factor 1 + KC/KV is read at each step; the answer is the mean of the
   last 20 steps, with its spread.
   States lighter than PRUNE (default 1e-10, env PRUNE) of the total are dropped after each step (their weight is reported
   as part of the growth renormalisation).  The left-neighbour fallback table merges coin-space neighbours over their space.
   Env GRIDL = M: lengths on a 1/M grid instead of atoms (499's discretisation; with M = N and MAXA large this is op499).
   usage: atomop539 NAME p q a N MAXA SC STEPS OUT */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
static int p, q, aa, N, MAXA, STEPS; static double PRUNE = 1e-10; static double lam, g0, g1, SC, IH;
#define NG (1 << 20)
static double *Gt;
static double G(double x){ double n = floor(x), r = x - n, idx = r * NG; int i0 = (int)idx; if (i0 > NG - 1) i0 = NG - 1; double w = idx - i0; return n * IH + Gt[i0] * (1 - w) + Gt[i0 + 1] * w; }
static double kc(double A, double S, double B){ return G(A + S + B) - G(A + S) - G(S + B) + G(S); }
/* ---- atoms ---- */
#define AMAX 200000
static double AV[AMAX]; static int NA;
static int64_t *AH; static int AHS = 1 << 19;   /* hash of rounded value -> atom id + 1 */
static int GRIDL = 0;
static int atom(double v){
  if (GRIDL) v = round(v * GRIDL) / GRIDL;   /* grid mode (499's discretisation, for regression and comparison) */
  int64_t key = llround(v * 1e12); uint64_t h = (uint64_t)key * 0x9E3779B97F4A7C15ULL; int i = (int)(h >> 45) & (AHS - 1);
  while (AH[2 * i + 1]){ if (AH[2 * i] == key) return (int)AH[2 * i + 1] - 1; i = (i + 1) & (AHS - 1); }
  if (NA >= AMAX){ fprintf(stderr, "atom overflow\n"); exit(3); }
  AH[2 * i] = key; AH[2 * i + 1] = NA + 1; AV[NA] = v; return NA++;
}
/* ---- states ---- */
typedef struct { int yA, lA, S, c, lB; } st_t;
static uint64_t pack(st_t s){ return (uint64_t)s.yA | ((uint64_t)s.lA << 10) | ((uint64_t)(uint32_t)s.S << 28) | ((uint64_t)s.c << 50) | ((uint64_t)s.lB << 51); }
static st_t unpack(uint64_t k){ st_t s; s.yA = k & 1023; s.lA = (k >> 10) & 0x3ffff; s.S = (k >> 28) & 0x3fffff; s.c = (k >> 50) & 1; s.lB = (k >> 51) & 0x1fff; return s; }
typedef struct { uint64_t *k; double *w; long cap, n; } map_t;
static void mnew(map_t *m, long cap){ m->cap = cap; m->n = 0; m->k = malloc(cap * 8); m->w = malloc(cap * 8); memset(m->k, 0xff, cap * 8); }
static void mfree(map_t *m){ free(m->k); free(m->w); }
static void madd(map_t *m, uint64_t k, double w);
static void grow(map_t *m){ map_t n2; mnew(&n2, m->cap * 2); for (long i = 0; i < m->cap; i++) if (m->k[i] != ~0ULL) madd(&n2, m->k[i], m->w[i]); mfree(m); *m = n2; }
static void madd(map_t *m, uint64_t k, double w){
  if (m->n * 2 > m->cap) grow(m);
  uint64_t h = k * 0x9E3779B97F4A7C15ULL; long i = (long)(h >> 20) & (m->cap - 1);
  while (m->k[i] != ~0ULL){ if (m->k[i] == k){ m->w[i] += w; return; } i = (i + 1) & (m->cap - 1); }
  m->k[i] = k; m->w[i] = w; m->n++;
}
static int gph(double y){ double f = y - floor(y); int g = (int)llround(f * N); return g % N; }
static int gsp(double S, int c){ if (c) return gph(S); return (int)llround(S * N); }
static double spv(int S, int c){ return (double)S / N; }
static int ncut(double x, double L, double *s, double *e){
  double end = x + L, cur = x; int n = 0; long k0 = (long)floor(x) - 1, k1 = (long)floor(end) + 1;
  for (long k = k0; k <= k1; k++){ double lo = k + g0, hi = k + g1; if (hi <= cur || lo >= end) continue;
    if (lo > cur){ s[n] = cur; e[n] = lo; n++; } if (hi > cur) cur = hi; }
  if (cur < end){ s[n] = cur; e[n] = end; n++; }
  int m = 0; for (int i = 0; i < n; i++) if (e[i] - s[i] > 1e-13){ s[m] = s[i]; e[m] = e[i]; m++; } return m;
}
/* closure tables: right element (phase grid of B's start, lB) -> list of (yA, lA, S, c, w) */
typedef struct { int yA, lA, S, c; double w; } cl_t;
int main(int argc, char **argv){
  const char *NAME = argv[1]; p = atoi(argv[2]); q = atoi(argv[3]); aa = atoi(argv[4]); N = atoi(argv[5]); MAXA = atoi(argv[6]); SC = atof(argv[7]); STEPS = atoi(argv[8]); FILE *out = fopen(argv[9], "w"); if (getenv("PRUNE")) PRUNE = atof(getenv("PRUNE")); if (getenv("GRIDL")) GRIDL = atoi(getenv("GRIDL"));
  lam = (double)p / q; g0 = (double)aa / p; g1 = (double)(aa + 1) / p;
  /* kernel */
  double *H = malloc((NG + 1) * 8); Gt = malloc((NG + 1) * 8); H[0] = 0; double fprev = 0;
  for (int i = 0; i <= NG; i++){ double z = (double)i / NG, dd = z < 1 - z ? z : 1 - z, f = (1.0 / p - dd > 0 ? 1.0 / p - dd : 0) - 1.0 / ((double)p * p);
    if (i){ H[i] = H[i - 1] + (f + fprev) / 2 / NG; } fprev = f; }
  Gt[0] = 0; for (int i = 1; i <= NG; i++) Gt[i] = Gt[i - 1] + (H[i] + H[i - 1]) / 2 / NG; IH = Gt[NG];
  AH = calloc(2 * (size_t)AHS, 8);
  map_t pop; mnew(&pop, 1 << 16);
  { st_t s0 = {0, atom(1.0), gsp(0.5, 1), 1, atom(1.0)}; madd(&pop, pack(s0), 1.0); }
  double hist[100000]; double drops[100000]; clock_t c0 = clock();
  for (int t = 0; t < STEPS; t++){
    /* atom projection: keep the MAXA heaviest length atoms, move the rest to the nearest kept one */
    double *aw = calloc(NA, 8);
    for (long i = 0; i < pop.cap; i++) if (pop.k[i] != ~0ULL){ st_t s = unpack(pop.k[i]); aw[s.lA] += pop.w[i]; aw[s.lB] += pop.w[i]; }
    int *ord = malloc(NA * sizeof(int)); int nz = 0; for (int i = 0; i < NA; i++) if (aw[i] > 0) ord[nz++] = i;
    for (int i = 1; i < nz; i++){ int x = ord[i], j = i; while (j > 0 && aw[ord[j - 1]] < aw[x]){ ord[j] = ord[j - 1]; j--; } ord[j] = x; }
    int nk = nz < MAXA ? nz : MAXA; int *map = malloc(NA * sizeof(int)); for (int i = 0; i < NA; i++) map[i] = i;
    for (int i = nk; i < nz; i++){ int x = ord[i], best = ord[0]; double bd = 1e300; for (int j = 0; j < nk; j++){ double d = fabs(AV[ord[j]] - AV[x]); if (d < bd){ bd = d; best = ord[j]; } } map[x] = best; }
    double moved = 0; for (int i = nk; i < nz; i++) moved += aw[ord[i]];
    map_t P2; mnew(&P2, pop.cap);
    for (long i = 0; i < pop.cap; i++) if (pop.k[i] != ~0ULL){ st_t s = unpack(pop.k[i]); s.lA = map[s.lA]; s.lB = map[s.lB]; madd(&P2, pack(s), pop.w[i]); }
    mfree(&pop); pop = P2; free(aw); free(ord); free(map);
    /* closure tables */
    double tot = 0; for (long i = 0; i < pop.cap; i++) if (pop.k[i] != ~0ULL) tot += pop.w[i];
    /* index by (yB grid, lB) for c = 0 pairs, and by lB only (fallback) */
    long n = pop.n; uint64_t *K1 = malloc(n * 8); long *I1 = malloc(n * 8); long m1 = 0;
    uint64_t *K2 = malloc(n * 8); long *I2 = malloc(n * 8); long m2 = 0; long *idxs = malloc(n * 8); long ni = 0;
    for (long i = 0; i < pop.cap; i++) if (pop.k[i] != ~0ULL) idxs[ni++] = i;
    for (long r = 0; r < ni; r++){ long i = idxs[r]; st_t s = unpack(pop.k[i]);
      if (s.c == 0){ int yB = gph((double)s.yA / N + AV[s.lA] + spv(s.S, 0)); K1[m1] = ((uint64_t)yB << 20) | s.lB; I1[m1] = i; m1++; }
      (void)K2; (void)I2; }
    /* fallback table by lB only, aggregated: coin-space neighbours merged over their space (it is never used) */
    map_t FB; mnew(&FB, 1 << 16);
    for (long r = 0; r < ni; r++){ long i = idxs[r]; st_t s = unpack(pop.k[i]); st_t g = s; if (g.c) g.S = 0; madd(&FB, pack(g), pop.w[i]); }
    /* sort index lists by key (simple: qsort of pairs) */
    typedef struct { uint64_t k; long i; } kp; kp *A1 = malloc((m1 + 1) * sizeof(kp)), *A2 = malloc((m2 + 1) * sizeof(kp));
    for (long r = 0; r < m1; r++){ A1[r].k = K1[r]; A1[r].i = I1[r]; }
    free(A2); A2 = malloc((FB.n + 1) * sizeof(kp)); m2 = 0; for (long i = 0; i < FB.cap; i++) if (FB.k[i] != ~0ULL){ A2[m2].k = unpack(FB.k[i]).lB; A2[m2].i = i; m2++; }
    int cmpkp(const void *x, const void *y){ uint64_t a = ((const kp *)x)->k, b = ((const kp *)y)->k; return a < b ? -1 : a > b; }
    qsort(A1, m1, sizeof(kp), cmpkp); qsort(A2, m2, sizeof(kp), cmpkp);
    map_t NW; mnew(&NW, pop.cap * 2); double KC = 0, KV = 0, dropped = 0;
    for (long r = 0; r < ni; r++){
      long i = idxs[r]; st_t s = unpack(pop.k[i]); double w = pop.w[i] / tot;
      double yA = (double)s.yA / N, lA = AV[s.lA], lB = AV[s.lB], S = spv(s.S, s.c), LA = lam * lA, LB = lam * lB;
      for (int dA = 0; dA < q; dA++){
        double yA2 = fmod(lam * yA + (double)dA / q, 1.0);
        int nb = s.c == 0 ? 1 : q;
        for (int dB = 0; dB < nb; dB++){
          double Sx = s.c == 0 ? lam * S : fmod(lam * S + (double)dB / q, 1.0), ww = w / q / (s.c == 0 ? 1 : q);
          KC += ww * 2 * kc(LA, Sx - floor(Sx), LB); KV += ww * 2 * G(LB);
          double xB = yA2 + LA + Sx, cAs[64], cAe[64], cBs[64], cBe[64];
          int nA = ncut(yA2, LA, cAs, cAe), nB = ncut(xB, LB, cBs, cBe);
          for (int k = 0; k + 1 < nB; k++){ st_t t2 = { gph(cBs[k]), atom(cBe[k] - cBs[k]), gsp(cBs[k + 1] - cBe[k], 0), 0, atom(cBe[k + 1] - cBs[k + 1]) }; madd(&NW, pack(t2), ww); }
          if (!nB) continue;
          double fs = cBs[0], fe = cBe[0];
          if (nA){ double ls = cAs[nA - 1], le = cAe[nA - 1], sp = fs - le; int cc = s.c; if (cc == 0 && sp >= SC) cc = 1;
            st_t t2 = { gph(ls), atom(le - ls), gsp(cc ? sp - floor(sp) : sp, cc), cc, atom(fe - fs) }; madd(&NW, pack(t2), ww); }
          else {
            /* closure: pairs whose right element is A: key (phase of A, lA) among c = 0 pairs, else by lA only */
            uint64_t key = ((uint64_t)s.yA << 20) | s.lA; long lo = 0, hi = m1;
            while (lo < hi){ long mid = (lo + hi) / 2; if (A1[mid].k < key) lo = mid + 1; else hi = mid; }
            kp *L0 = A1; long st0 = lo, en0 = lo; while (en0 < m1 && A1[en0].k == key) en0++;
            if (st0 == en0){ key = s.lA; lo = 0; hi = m2; while (lo < hi){ long mid = (lo + hi) / 2; if (A2[mid].k < key) lo = mid + 1; else hi = mid; }
              L0 = A2; st0 = lo; en0 = lo; while (en0 < m2 && A2[en0].k == key) en0++; }
            if (st0 == en0){ dropped += ww; continue; }
            uint64_t *SK = L0 == A2 ? FB.k : pop.k; double *SW = L0 == A2 ? FB.w : pop.w;
            double tw = 0; for (long z = st0; z < en0; z++) tw += SW[L0[z].i];
            for (long z = st0; z < en0; z++){ st_t X = unpack(SK[L0[z].i]); double wx = SW[L0[z].i] / tw, lX = AV[X.lA];
              if (X.c == 0){ double xX = yA2 - lam * (spv(X.S, 0) + lX); double cs[64], ce[64]; int nX = ncut(xX, lam * lX, cs, ce);
                if (!nX){ dropped += ww * wx; continue; }
                double ls = cs[nX - 1], le = ce[nX - 1], sp = fs - le; int cc = s.c; if (cc == 0 && sp >= SC) cc = 1;
                st_t t2 = { gph(ls), atom(le - ls), gsp(cc ? sp - floor(sp) : sp, cc), cc, atom(fe - fs) }; madd(&NW, pack(t2), ww * wx); }
              else for (int dX = 0; dX < q; dX++){ double xX = fmod(lam * ((double)X.yA / N) + (double)dX / q, 1.0); double cs[64], ce[64]; int nX = ncut(xX, lam * lX, cs, ce);
                if (!nX){ dropped += ww * wx / q; continue; }
                double ls = cs[nX - 1], le = ce[nX - 1], sp = fs - le;
                st_t t2 = { gph(ls), atom(le - ls), gsp(sp - floor(sp), 1), 1, atom(fe - fs) }; madd(&NW, pack(t2), ww * wx / q); } } } } } }
    free(K1); free(I1); free(K2); free(I2); free(idxs); free(A1); free(A2); mfree(&FB);
    double tw = 0; for (long i = 0; i < NW.cap; i++) if (NW.k[i] != ~0ULL) tw += NW.w[i];
    map_t P3; mnew(&P3, 1 << 16); for (long i = 0; i < NW.cap; i++) if (NW.k[i] != ~0ULL && NW.w[i] > PRUNE * tw) madd(&P3, NW.k[i], NW.w[i]);
    mfree(&NW); mfree(&pop); pop = P3;
    double fac = 1 + KC / KV; hist[t] = fac; drops[t] = dropped;
    if (t % 10 == 0 || t < 12 || t == STEPS - 1){ fprintf(out, "%s N=%d MAXA=%d step %d: states %ld, atoms seen %d, kept %d, moved weight %.2e, growth %.5f, step factor %.5f, dropped %.2e, cpu %.1f s\n", NAME, N, MAXA, t, pop.n, NA, nk, moved, tw, fac, dropped, (double)(clock() - c0) / CLOCKS_PER_SEC); fflush(out); }
  }
  double mean = 0, mx = -1e9, mn = 1e9, dm = 0; int L = STEPS < 20 ? STEPS : 20;
  for (int t = STEPS - L; t < STEPS; t++){ mean += hist[t] / L; if (hist[t] > mx) mx = hist[t]; if (hist[t] < mn) mn = hist[t]; dm += drops[t] / L; }
  fprintf(out, "%s (p, q, a) = (%d, %d, %d), N = %d, MAXA = %d, SC = %g, steps %d: FAMILY FACTOR (mean of last %d steps) = %.5f (spread %.1e); dropped per step %.2e; cpu %.1f s\n", NAME, p, q, aa, N, MAXA, SC, STEPS, L, mean, mx - mn, dm, (double)(clock() - c0) / CLOCKS_PER_SEC);
  fclose(out); return 0;
}
