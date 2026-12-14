/* Build 358 E1.1: unconstrained B-binge reach M_B(K).  Build 332's twobinge332.c with the binge cap 2 replaced by BMAX
   (binge 1 opens at the root; gaps of non-long letters of length <= GMAX; a binge numbered BMAX+1 is cut).
   bestB[w][b] = max long steps among words of weight exactly w with exactly b binges.  NO stay-above condition.
   usage: multibinge358 MACHINE(0=B32,1=B5) KMAX GMAX BMAX [D0] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define NL 8
typedef struct { uint64_t l[NL]; } big;
static int MAC, KMAX, GMAX, D0, NLET, BMAX;
#define BC 16
static int LK[4], LE[4], LM[4], LC[4], LLONG[4];
static void ovf(void) { fprintf(stderr, "ovf\n"); exit(2); }
static void muladd(big *d, const big *a, uint64_t m, const big *b) { /* d = a*m + b */
    unsigned __int128 c = 0; for (int i = 0; i < NL; i++) { c += (unsigned __int128)a->l[i] * m + b->l[i]; d->l[i] = (uint64_t)c; c >>= 64; } if (c) ovf(); }
static void mulsmall(big *d, const big *a, uint64_t m, uint64_t add) {
    unsigned __int128 c = add; for (int i = 0; i < NL; i++) { c += (unsigned __int128)a->l[i] * m; d->l[i] = (uint64_t)c; c >>= 64; } if (c) ovf(); }
static void shr(big *a, int s) { for (int i = 0; i < NL - 1; i++) a->l[i] = (a->l[i] >> s) | (a->l[i + 1] << (64 - s)); a->l[NL - 1] >>= s; }
static void setbits(big *r, int k, unsigned t) { for (int j = 0; j < 3; j++) if (t >> j & 1) { int p = k + j; if (p >= 64 * NL) ovf(); r->l[p / 64] |= 1ULL << (p % 64); } }
typedef struct { int best1[128], best2[128], bestB[64][BC + 1]; big arg2[128]; int arglen[128]; char argw[128][256]; unsigned long long nodes; } st_t;
static st_t ST[64];
static void rec(st_t *S, big *r, int k, const big *Y, const big *A, int w, int nb, int inb, int gap, int nl, char *word, int len) {
    S->nodes++;
    if (nb == 1 && nl > S->best1[w]) S->best1[w] = nl;
    if (nl > S->bestB[w][nb]) S->bestB[w][nb] = nl;
    if (nl > S->best2[w]) { S->best2[w] = nl; S->arg2[w] = *r; S->arglen[w] = len; memcpy(S->argw[w], word, len); }
    if (len >= 250) ovf();
    for (int L = 0; L < NLET; L++) {
        int nb2, inb2, gap2;
        if (LLONG[L]) { if (!inb && nb == BMAX) continue; nb2 = inb ? nb : nb + 1; inb2 = 1; gap2 = 0; }
        else { if (nb == 0) continue; if (gap + 1 > GMAX) continue; nb2 = nb; inb2 = 0; gap2 = gap + 1; }
        unsigned mod = 1u << LK[L], ainv = (unsigned)(A->l[0] & 7);   /* A = 3^a: A^-1 = A mod 8 (and mod 2, 4) */
        unsigned t0 = (unsigned)(((LE[L] - (long)(Y->l[0] & 7)) * (long)ainv) & (mod - 1));
        int w2 = w + __builtin_popcount(t0); if (w2 > KMAX) continue;
        big Yt, Y2, A2, r2 = *r; big zero; memset(&zero, 0, sizeof zero);
        muladd(&Yt, A, t0, Y);
        mulsmall(&Y2, &Yt, LM[L], LC[L]);
        if (Y2.l[0] & (mod - 1)) { fprintf(stderr, "nondiv\n"); exit(3); }
        shr(&Y2, LK[L]);
        mulsmall(&A2, A, LM[L], 0);
        setbits(&r2, k, t0);
        word[len] = (char)L;
        if (len + 1 == D0 && S == &ST[63]) { /* frontier collection handled in main */ }
        rec(S, &r2, k + LK[L], &Y2, &A2, w2, nb2, inb2, gap2, nl + LLONG[L], word, len + 1);
    }
}
/* frontier: replicate rec to depth D0 collecting states */
typedef struct { big r, Y, A; int k, w, nb, inb, gap, nl, len; char word[64]; } fr_t;
static fr_t *FR; static long nfr, cap;
static void collect(st_t *S, big *r, int k, const big *Y, const big *A, int w, int nb, int inb, int gap, int nl, char *word, int len) {
    if (len == D0) { if (nfr == cap) { cap = cap ? 2 * cap : 1024; FR = realloc(FR, cap * sizeof(fr_t)); } fr_t *f = &FR[nfr++]; f->r = *r; f->Y = *Y; f->A = *A; f->k = k; f->w = w; f->nb = nb; f->inb = inb; f->gap = gap; f->nl = nl; f->len = len; memcpy(f->word, word, len); return; }
    S->nodes++;
    if (nb == 1 && nl > S->best1[w]) S->best1[w] = nl;
    if (nl > S->bestB[w][nb]) S->bestB[w][nb] = nl;
    if (nl > S->best2[w]) { S->best2[w] = nl; S->arg2[w] = *r; S->arglen[w] = len; memcpy(S->argw[w], word, len); }
    for (int L = 0; L < NLET; L++) {
        int nb2, inb2, gap2;
        if (LLONG[L]) { if (!inb && nb == BMAX) continue; nb2 = inb ? nb : nb + 1; inb2 = 1; gap2 = 0; }
        else { if (nb == 0) continue; if (gap + 1 > GMAX) continue; nb2 = nb; inb2 = 0; gap2 = gap + 1; }
        unsigned mod = 1u << LK[L], ainv = (unsigned)(A->l[0] & 7);
        unsigned t0 = (unsigned)(((LE[L] - (long)(Y->l[0] & 7)) * (long)ainv) & (mod - 1));
        int w2 = w + __builtin_popcount(t0); if (w2 > KMAX) continue;
        big Yt, Y2, A2, r2 = *r;
        muladd(&Yt, A, t0, Y); mulsmall(&Y2, &Yt, LM[L], LC[L]); shr(&Y2, LK[L]); mulsmall(&A2, A, LM[L], 0); setbits(&r2, k, t0);
        word[len] = (char)L;
        collect(S, &r2, k + LK[L], &Y2, &A2, w2, nb2, inb2, gap2, nl + LLONG[L], word, len + 1);
    }
}
static void pbig(const big *a) { /* decimal print */
    big t = *a; char buf[400]; int n = 0; int nz = 1;
    while (nz) { unsigned __int128 rem = 0; nz = 0; for (int i = NL - 1; i >= 0; i--) { unsigned __int128 cur = (rem << 64) | t.l[i]; t.l[i] = (uint64_t)(cur / 10); rem = cur % 10; if (t.l[i]) nz = 1; } buf[n++] = '0' + (int)rem; }
    while (n) putchar(buf[--n]);
}
int main(int argc, char **argv) {
    MAC = atoi(argv[1]); KMAX = atoi(argv[2]); GMAX = atoi(argv[3]); BMAX = atoi(argv[4]); D0 = argc > 5 ? atoi(argv[5]) : 10;
    if (BMAX > BC || KMAX > 63) { fprintf(stderr, "caps\n"); return 1; }
    if (MAC == 0) { NLET = 4; int k[] = {1, 2, 3, 3}, e[] = {0, 1, 3, 7}, m[] = {1, 3, 9, 9}, c[] = {0, 1, 5, 9}, lg[] = {0, 0, 1, 1};
        memcpy(LK, k, sizeof k); memcpy(LE, e, sizeof e); memcpy(LM, m, sizeof m); memcpy(LC, c, sizeof c); memcpy(LLONG, lg, sizeof lg); }
    else { NLET = 3; int k[] = {1, 2, 2}, e[] = {0, 3, 1}, m[] = {1, 5, 5}, c[] = {0, 1, 3}, lg[] = {0, 1, 1};
        memcpy(LK, k, sizeof(int) * 3); memcpy(LE, e, sizeof(int) * 3); memcpy(LM, m, sizeof(int) * 3); memcpy(LC, c, sizeof(int) * 3); memcpy(LLONG, lg, sizeof(int) * 3); }
    /* B5 A = 5^a: A^-1 mod 4 = A mod 4 (5 = 1 mod 4), so the "A mod 8" trick still gives a valid inverse mod 4 */
    big r, Y, A; memset(&r, 0, sizeof r); memset(&Y, 0, sizeof Y); memset(&A, 0, sizeof A); A.l[0] = 1;
    char word[256];
    collect(&ST[0], &r, 0, &Y, &A, 0, 0, 0, 0, 0, word, 0);
    #pragma omp parallel for schedule(dynamic, 1)
    for (long i = 0; i < nfr; i++) { fr_t *f = &FR[i]; char wd[256]; memcpy(wd, f->word, f->len); big rr = f->r;
        rec(&ST[omp_get_thread_num()], &rr, f->k, &f->Y, &f->A, f->w, f->nb, f->inb, f->gap, f->nl, wd, f->len); }
    unsigned long long nodes = 0; int b1[128] = {0}, b2[128] = {0}; int who[128];
    for (int t = 0; t < 64; t++) { nodes += ST[t].nodes; for (int w = 0; w <= KMAX; w++) { if (ST[t].best1[w] > b1[w]) b1[w] = ST[t].best1[w]; if (ST[t].best2[w] > b2[w]) { b2[w] = ST[t].best2[w]; who[w] = t; } } }
    printf("machine %s KMAX %d GMAX %d BMAX %d nodes %llu\n", MAC ? "B5" : "B32", KMAX, GMAX, BMAX, nodes);
    { int cum[BC + 1] = {0}; printf("# cumulative max long steps over weight <= K, by number of binges b = 1..BMAX (MB = max over b <= B)\n");
      for (int K = 1; K <= KMAX; K++) { printf("MB K %d", K); int run = 0; for (int b = 1; b <= BMAX; b++) { for (int t = 0; t < 64; t++) if (ST[t].bestB[K][b] > cum[b]) cum[b] = ST[t].bestB[K][b]; if (cum[b] > run) run = cum[b]; printf(" %d", run); } printf("\n"); } }
    printf("%3s %4s %4s %5s %6s  witness for M2 (least residue X, binge depths, gap letters)\n", "K", "M1", "MB", "MB-M1", "MB/M1");
    int m1 = 0, m2 = 0, ww = 0;
    for (int K = 1; K <= KMAX; K++) {
        if (b1[K] > m1) m1 = b1[K];
        if (b2[K] > m2) { m2 = b2[K]; ww = K; }
        if (K < 2) continue;
        st_t *S = &ST[who[ww]]; int runs[256], nr = 0, cur = 0, ng = 0;
        for (int i = 0; i < S->arglen[ww]; i++) { int L = S->argw[ww][i]; if (LLONG[L]) cur++; else { ng++; if (cur) { runs[nr++] = cur; cur = 0; } } }
        if (cur) runs[nr++] = cur;
        printf("%3d %4d %4d %5d %6.3f  X=", K, m1, m2, m2 - m1, (double)m2 / m1); pbig(&S->arg2[ww]);
        printf(" binges ["); for (int i = 0; i < nr; i++) printf(i ? ", %d" : "%d", runs[i]); printf("] gap letters %d\n", ng);
    }
    return 0;
}
