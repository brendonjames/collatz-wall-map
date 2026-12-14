/* Build 375: agemc375.c -- the age-lattice renewal model, simulated.
 *
 * MODEL ("random digit").  A post-cut piece is [y, y + l] in its cell frame (y in [0,1), the integer part I is not stored).
 * One step: x -> (p/q) x.  Because p = q + 1, (p/q) I = I + I/q, so frac((p/q)(I + y)) = frac(lambda y + d/q) with
 * d = I mod q.  The model takes d uniform on {0..q-1}, fresh every step.  The stretched piece [u, u + lambda l] is then cut
 * against the open gaps (k + a/p, k + b/p), b = a + 1; closed survivors are the daughters (degenerate points kept).
 *
 * AGE TRUNCATION K^(A).  Each edge carries its age (0 = born at this cut; an edge of age j-1 sits on the q^-j lattice at the
 * next step).  If the youngest edge of a piece has age <= A - 1 the phase is tracked exactly (u = frac(lambda y + d/q));
 * otherwise u is drawn uniform on [0,1) -- the "continuous bulk".  A = 0 is the uniform-phase law of Build 346; A = 99 means
 * no truncation (A = infinity).  Phases are doubles: exact for young edges (dyadic), continuous for old ones.
 *
 * modes:
 *   POP  p q a A M burn steps seed      population of M pieces, resampled to M after every step (uniform with replacement);
 *                                       prints rho (daughters per parent), mean l, fine histogram, split/death rates, and the
 *                                       one-step moments of Sum l_d (exact enumeration over the q digits, or over u for bulk).
 *   TAIL p q a A ntrial cap seed        independent fresh-birth cells [(pk+a)/q, (pk+a+1)/q], k mod q uniform; prints lifetimes.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

static int P, Q, A_, B_, AGE;
static double LAM, GL, GR;      /* lambda, gap edges a/p, b/p */
typedef struct { double y, l; int aL, aR; } pc;

static uint64_t rs[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rnd(void) { uint64_t s0 = rs[0], s1 = rs[1], r = s0 + s1; s1 ^= s0; rs[0] = rotl(s0, 55) ^ s1 ^ (s1 << 14); rs[1] = rotl(s1, 36); return r; }
static inline double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

/* cut the stretched segment [u, u+L] (u in [0,1), L <= 1); parent edge ages aL, aR (already incremented); out <= 3 */
static inline int cut(double u, double L, int aL, int aR, pc *out) {
    double e = u + L; int m = 0;
    for (int k = -1; k <= 1; k++) {
        double s0 = k + GR, s1 = k + 1 + GL;          /* allowed stretch [k + b/p, k + 1 + a/p] */
        double lo = u > s0 ? u : s0, hi = e < s1 ? e : s1;
        if (lo <= hi) {
            pc d; double fl = floor(lo); d.y = lo - fl; d.l = hi - lo;
            d.aL = (lo == u) ? aL : 0; d.aR = (hi == e) ? aR : 0; out[m++] = d;
        }
    }
    return m;
}
static inline int exact_phase(const pc *x) { int a = x->aL < x->aR ? x->aL : x->aR; return a <= AGE - 1; }
static inline double phase(const pc *x, int d) { double v = LAM * x->y + (double)d / Q; return v - floor(v); }
static inline int step1(const pc *x, pc *out) {
    double u = exact_phase(x) ? phase(x, (int)(rnd() % Q)) : urand();
    return cut(u, LAM * x->l, x->aL + 1 < 1000 ? x->aL + 1 : 1000, x->aR + 1 < 1000 ? x->aR + 1 : 1000, out);
}
/* one-step moments of S = Sum l_d and of n_d, exact: over the q digits, or (bulk) by fine midpoint quadrature over u */
static void moments(const pc *x, double *m1, double *m2, double *n1, double *n2) {
    pc o[4]; double s1 = 0, s2 = 0, c1 = 0, c2 = 0;
    if (exact_phase(x)) {
        for (int d = 0; d < Q; d++) { int m = cut(phase(x, d), LAM * x->l, 1, 1, o); double S = 0; for (int i = 0; i < m; i++) S += o[i].l; s1 += S; s2 += S * S; c1 += m; c2 += m * m; }
        *m1 = s1 / Q; *m2 = s2 / Q; *n1 = c1 / Q; *n2 = c2 / Q;
    } else {
        const int NU = 4096;
        for (int j = 0; j < NU; j++) { int m = cut((j + 0.5) / NU, LAM * x->l, 1, 1, o); double S = 0; for (int i = 0; i < m; i++) S += o[i].l; s1 += S; s2 += S * S; c1 += m; c2 += m * m; }
        *m1 = s1 / NU; *m2 = s2 / NU; *n1 = c1 / NU; *n2 = c2 / NU;
    }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: POP p q a A M burn steps seed | TAIL p q a A ntrial cap seed\n"); return 1; }
    P = atoi(argv[2]); Q = atoi(argv[3]); A_ = atoi(argv[4]); B_ = A_ + 1; AGE = atoi(argv[5]);
    LAM = (double)P / Q; GL = (double)A_ / P; GR = (double)B_ / P;
    if (!strcmp(argv[1], "POP")) {
        long M = atol(argv[6]), burn = atol(argv[7]), steps = atol(argv[8]); rs[0] = 0x9E3779B97F4A7C15ULL ^ atol(argv[9]); rs[1] = 0xD1B54A32D192ED03ULL; for (int i = 0; i < 20; i++) rnd();
        pc *cur = malloc(sizeof(pc) * M), *nx = malloc(sizeof(pc) * 3 * M);
        /* start: uniform-phase pieces of length uniform in (0, 1-g) with old edges */
        for (long i = 0; i < M; i++) { pc o[4]; int m; do { m = cut(urand(), urand(), 1000, 1000, o); } while (!m); cur[i] = o[rnd() % m]; cur[i].aL = cur[i].aR = 1000; }
        const int NB = 2000; double *hist = calloc(NB + 1, sizeof(double));
        double sd = 0, sl = 0, sn = 0, s0 = 0, s2d = 0, sfresh = 0; long nsamp = 0;
        double M1 = 0, M2 = 0, MV = 0, N1 = 0, N2 = 0, LL = 0; long nmom = 0;
        for (long t = 0; t < burn + steps; t++) {
            long m = 0; long nzero = 0, ntwo = 0;
            for (long i = 0; i < M; i++) { int k = step1(&cur[i], nx + m); m += k; if (!k) nzero++; if (k == 2) ntwo++; }
            if (t >= burn) {
                double ml = 0; for (long i = 0; i < M; i++) ml += cur[i].l; ml /= M;
                sd += (double)m / M; sl += ml; s0 += (double)nzero / M; s2d += (double)ntwo / M; nsamp++;
                long nf = 0; for (long i = 0; i < M; i++) { int b = (int)(cur[i].l * NB); if (b > NB) b = NB; hist[b] += 1.0; if (cur[i].aL == 0 || cur[i].aR == 0) nf++; }
                sfresh += (double)nf / M;
                if ((t - burn) % 50 == 0) {  /* one-step moments on a subsample */
                    for (long i = 0; i < M; i += 37) { double a, b, c, d; moments(&cur[i], &a, &b, &c, &d); M1 += a; M2 += b; MV += b - a * a; N1 += c; N2 += d; LL += cur[i].l; nmom++; }
                }
            }
            if (m == 0) { fprintf(stderr, "population died\n"); return 2; }
            for (long i = 0; i < M; i++) cur[i] = nx[rnd() % m];
        }
        if (getenv("SAMPLE")) { FILE *sf = fopen(getenv("SAMPLE"), "w"); for (long i = 0; i < M; i++) fprintf(sf, "%.12f %d %d\n", cur[i].l, cur[i].aL, cur[i].aR); fclose(sf); }
        printf("POP p=%d q=%d a=%d A=%d M=%ld burn=%ld steps=%ld\n", P, Q, A_, AGE, M, burn, steps);
        printf("rho %.6f\nmean_l %.6f\ndeath_rate %.6f\nsplit_rate %.6f\nfresh_edge_share %.6f\n", sd / nsamp, sl / nsamp, s0 / nsamp, s2d / nsamp, sfresh / nsamp);
        printf("count_law_ratio %.6f   (rho / ((1-g) + lambda mean_l))\n", (sd / nsamp) / ((1.0 - 1.0 / P) + LAM * sl / nsamp));
        printf("moments n=%ld  <l> %.6f  <E S> %.6f  <E S^2> %.6f  <Var S> %.7f  <E n> %.6f  <E n^2> %.6f\n", nmom, LL / nmom, M1 / nmom, M2 / nmom, MV / nmom, N1 / nmom, N2 / nmom);
        double tot = 0; for (int b = 0; b <= NB; b++) tot += hist[b];
        printf("HIST %d", NB); for (int b = 0; b <= NB; b++) printf(" %.7f", hist[b] / tot); printf("\n");
        return 0;
    }
    if (!strcmp(argv[1], "TAIL")) {
        long NT = atol(argv[6]), cap = atol(argv[7]); rs[0] = 0x9E3779B97F4A7C15ULL ^ atol(argv[8]); rs[1] = 0x6A09E667F3BCC909ULL; for (int i = 0; i < 20; i++) rnd();
        long capn = 1 << 16; pc *cur = malloc(sizeof(pc) * 3 * capn), *nx = malloc(sizeof(pc) * 3 * capn);
        for (long tr = 0; tr < NT; tr++) {
            /* fresh-birth cell: x_0 in [(pk+a)/q, (pk+a+1)/q], frac(x_0) = ((k + a) mod q)/q, k mod q uniform; edges on the 1/q lattice */
            int j = (int)(rnd() % Q); long n = cut((double)j / Q, 1.0 / Q, 1, 1, cur); long t = 0, peak = n;
            while (n > 0 && t < cap) {
                t++;
                if (n > capn) { capn = 2 * n; cur = realloc(cur, sizeof(pc) * 3 * capn); nx = realloc(nx, sizeof(pc) * 3 * capn); }
                long m = 0; for (long i = 0; i < n; i++) m += step1(&cur[i], nx + m);
                pc *tmp = cur; cur = nx; nx = tmp; n = m; if (n > peak) peak = n;
            }
            if (n > 0) printf("ALIVE %ld %ld\n", cap, n); else printf("T %ld %ld\n", t, peak);
        }
        return 0;
    }
    return 1;
}
