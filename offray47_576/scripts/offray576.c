/* BUILD 576 COPY of floors54_c_549/scripts/coweight549.c. One addition: env DUMPFIN=<file> writes every final survivor after the extra
   stages as "n_residue modulus nx D:bound ..." (decimal n and modulus), for the exact Python diagnosis in p576.py.
   Second addition: KILL mode (env KILL=1): usage offray576 TH classfile L oL G DEADLINE; classfile lines "c0 K wk e1 e2 ..." (one n-class
   c0 mod G = gcd(Mod, oL) per line).  Every class value v = c0 + G t, t < F = oL / G, is evaluated at the listed offsets; prints per class
   the number of v with some bound < TH and the least bound seen.  A class with 0 such v is dead at modulus L for every residue in it,
   whatever its earlier bounds were (a survivor needs max over L < TH).  Classes are checkpointed by the caller; no new class after DEADLINE s.
   Original 549 header follows.
   BUILD 549 COPY of coweight421.c (421 untouched).  New: after the 421 chain (72 -> 78 -> 48 -> 54 -> 108) the surviving
   (n mod Mod, D-residue) pairs are pushed through EXTRA moduli L given on the command line as "L:o_L" (o_L = order of 2 mod the odd
   part of 3^L - 1, computed exactly in Python).  Each extra stage lifts n by F = lcm(Mod, o_L)/Mod (u128 arithmetic, asserted
   to fit) and refines the D clock to lcm(P, 2L).  Adding a modulus can only RAISE max_L B_L at every (n, D), so survivors only shrink.
   With extra stages the 421 L = 108 stage is NOT automatic: list it as 108:30769400156463619560 where it should run.  The final
   survivor set (every (n, D) with max_L B_L < TH) does not depend on the order, so cheap moduli go first and prune before 108.
   usage: coweight549 TH infile L1:o1 [L2:o2 ...]     (env CTRL_ALL=1 sets TH huge = count control)
   Build 421 E2: off-ray co-weight lifter through L = 72, 78, 48, 54, 60, 90 (written for this build; uses raykiller405's
   cold405.h big-number routines read-only).
   Per modulus L the mirror co-weight bound at upper-zero offset e = D - 13 mod 2L is
       B_L(e) = (13 - wt K) + S3((Q^L_e - (2^n - K)) mod 3^L - 1),   Q^L_e = 3^13 (3^e - 1)/2 mod 3^L - 1,  residue 0 -> 0,
   and every B_L is a valid upper bound for the count of upper zeros' complement, so the cell bound is
       joint(n) = min over D mod lcm(2L) of max_L B_L(D - 13 mod 2L)       (lcm(144,156,96,108,120,180) = 56160).
   Lifting: n0 (mod o72) -> + o72 k (k < 22607, mod A = lcm(o72,o78)) -> + A j (j < 24928, mod B = lcm(A,o48,o54))
            -> + B k (k < 525041, mod lcm(B,o60)) -> + B60 k (k < 59225, mod lcm(B,o60,o90)).
   At each stage only D-residues x with every bound so far < TH are carried; a residue with none left is dead (joint >= TH).
   usage: coweight421 TH infile        (lines "c t" ; n0 = c + o72 + 2*3^12 t)
   prints per cell the survivors and min joint after each stage; final line: FLOOR. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "cold405_copy.h"   /* byte-for-byte copy of 405's cold405.h */
#include <omp.h>
typedef struct { int L, v; u192 M; mont MT; u192 Q[240]; } Lctx;
static void setupL(Lctx *C, int L){
  C->L = L; u192 M = {{1, 0, 0}};
  for (int i = 0; i < L; i++){ u192 t; add192(&t, &M, &M); add192(&M, &t, &M); }
  u192 one = {{1, 0, 0}}; sub192(&M, &M, &one); C->M = M;
  u192 Mo = M; int v = 0; while (!(Mo.w[0] & 1)){ Mo.w[0] = (Mo.w[0] >> 1) | (Mo.w[1] << 63); Mo.w[1] = (Mo.w[1] >> 1) | (Mo.w[2] << 63); Mo.w[2] >>= 1; v++; }
  C->v = v; mont_setup(&C->MT, &Mo);
  u192 acc = {{0, 0, 0}}; u192 p3[240]; p3[0] = (u192){{1, 0, 0}};
  for (int i = 1; i < L; i++){ u192 t; add192(&t, &p3[i - 1], &p3[i - 1]); add192(&p3[i], &t, &p3[i - 1]); }
  for (int e = 0; e < 2 * L; e++){ C->Q[e] = acc;
    u192 t; uint64_t cy = add192(&t, &acc, &p3[(13 + e) % L]); if (cy || cmp192(&t, &M) >= 0){ u192 u; sub192(&u, &t, &M); t = u; } acc = t; } }
/* Montgomery-form y = 2^(n - v) mod Mo  ->  Y = 2^n - K mod M */
static void toY(Lctx *C, u192 *Y, const u192 *y, uint64_t K){
  u192 x; from_mont(&C->MT, &x, y);
  for (int i = 0; i < C->v; i++){ u192 t; add192(&t, &x, &x); x = t; }
  u192 Ku = {{K, 0, 0}};
  if (cmp192(&x, &Ku) >= 0) sub192(Y, &x, &Ku); else { u192 t; add192(&t, &x, &C->M); sub192(Y, &t, &Ku); } }
#ifndef EARLY
#define EARLY 0
#endif
static int TH;
/* Build 549: capped digit sum.  s3_192 peels base-3^40 chunks off the low end and every chunk sum is >= 0, so once the running sum
   reaches cap the true sum is >= cap.  Bat only feeds comparisons "< TH" and minima, so with cap = TH - 13 + wk survivors are exact
   and any bound >= TH is reported as exactly TH (EARLY=1 build only; EARLY=0 is 421's arithmetic). */
static int s3_192_cap(const u192 *a, int cap){
  u192 x = *a; int s = 0;
  while (!iszero192(&x)){ u128 rem = 0;
    for (int i = 2; i >= 0; i--){ u128 cur = (rem << 64) | x.w[i]; x.w[i] = (uint64_t)(cur / P40); rem = cur % P40; }
    s += s3_64((uint64_t)rem); if (s >= cap) return cap; }
  return s; }
static int Bat(Lctx *C, const u192 *Y, int e, int wk){
  u192 V; if (cmp192(&C->Q[e], Y) >= 0) sub192(&V, &C->Q[e], Y); else { u192 t; add192(&t, &C->Q[e], &C->M); sub192(&V, &t, Y); }
#if EARLY
  { int cap = TH - 13 + wk; if (cap < 0) cap = 0; return 13 - wk + (iszero192(&V) ? 0 : s3_192_cap(&V, cap)); }
#else
  return 13 - wk + (iszero192(&V) ? 0 : s3_192(&V));
#endif
}
static u128 parse128(const char *s){ u128 x = 0; for (; *s; s++) x = x * 10 + (unsigned)(*s - '0'); return x; }
static void p128(char *b, u128 x){ char t[50]; int i = 49; t[i] = 0; if (!x) t[--i] = '0'; while (x){ t[--i] = '0' + (int)(x % 10); x /= 10; } strcpy(b, t + i); }
static Lctx C72, C78, C48, C54, C60, C90, C108, CX[32]; static int MODE108;
static int XN = 0; static u128 XO[32]; static char XS[32][64];
#define PER 56160
typedef struct { u128 n; int P, nx; int *x; int *b; } res_t;   /* residue n, carried D-residues x mod P and their running max bound */
static int gcdi(int a, int b){ while (b){ int t = a % b; a = b; b = t; } return a; }
/* lift a list of residues by F steps of size S through modulus C: keep (n', x) with max(b, B_C(x mod 2L)) < TH */
static res_t *lift(res_t *in, int nin, Lctx *C, u128 S, long F, uint64_t K, int wk, int *nout, int *minj){
  int cap = 1024, no = 0; res_t *out = malloc(sizeof(res_t) * cap); int mj = 1 << 30;
  int twoL = 2 * C->L;
  for (int r = 0; r < nin; r++){
    int P = in[r].P, P2 = P / gcdi(P, twoL) * twoL, rep = P2 / P, NX = in[r].nx * rep;
    int *X = malloc(sizeof(int) * NX), *Bv = malloc(sizeof(int) * NX);
    for (int q = 0, k = 0; q < in[r].nx; q++) for (int i = 0; i < rep; i++, k++){ X[k] = in[r].x[q] + P * i; Bv[k] = in[r].b[q]; }
    u192 stepm; pow2_mont(&C->MT, &stepm, S);
    #pragma omp parallel
    { int *bx = malloc(sizeof(int) * NX), *bb = malloc(sizeof(int) * NX); int lmj = 1 << 30;
      int nt = omp_get_num_threads(), id = omp_get_thread_num(); long lo = F * id / nt, hi = F * (id + 1) / nt;
      u192 y; if (lo < hi) pow2_mont(&C->MT, &y, in[r].n + S * (u128)lo - C->v);
      for (long k = lo; k < hi; k++){
        u128 n = in[r].n + S * (u128)k;
        u192 Y; toY(C, &Y, &y, K);
        int cache[240]; for (int e = 0; e < twoL; e++) cache[e] = -1;
        int m = 0, jm = 1 << 30;
        for (int q = 0; q < NX; q++){ int e = X[q] % twoL; if (cache[e] < 0) cache[e] = Bat(C, &Y, e, wk);
          int b = Bv[q] > cache[e] ? Bv[q] : cache[e]; if (b < jm) jm = b;
          if (b < TH){ bx[m] = X[q]; bb[m] = b; m++; } }
        if (jm < lmj) lmj = jm;
        if (m){
          #pragma omp critical
          { if (no == cap){ cap *= 2; out = realloc(out, sizeof(res_t) * cap); }
            out[no].n = n; out[no].P = P2; out[no].nx = m; out[no].x = malloc(sizeof(int) * m); out[no].b = malloc(sizeof(int) * m);
            memcpy(out[no].x, bx, sizeof(int) * m); memcpy(out[no].b, bb, sizeof(int) * m); no++; } }
        u192 t2; montmul(&C->MT, &t2, &y, &stepm); y = t2; }
      #pragma omp critical
      { if (lmj < mj) mj = lmj; }
      free(bx); free(bb); }
    free(X); free(Bv); }
  *nout = no; *minj = mj; return out; }
/* Build 549 CLASS MODE for an extra stage L (same output as lift(), different order of work).
   B_L at a lift depends on n only through n mod o_L.  Residues r with the same n_r mod G, G = gcd(Mod, o_L), have lifts n_r + Mod k
   (k < F = o_L / G) whose values mod o_L run through the SAME F classes {c + G t}.  So each class is scanned once: for every class
   value v the bounds B_L(e) are computed for the e (mod 2L) that some residue of the class needs; only when one of them is < TH do the
   residues get looked at, and a survivor residue is glued back by the congruences n = n_r (mod Mod), n = v (mod o_L).        */
typedef struct { u128 key; int r; } kr_t;
static int cmpkr(const void *a, const void *b){ const kr_t *x = a, *y = b; return x->key < y->key ? -1 : x->key > y->key ? 1 : x->r - y->r; }
static u128 mulmod128(u128 a, u128 b, u128 m){ u128 r = 0; a %= m; while (b){ if (b & 1){ r += a; if (r >= m) r -= m; } a <<= 1; if (a >= m) a -= m; b >>= 1; } return r; }
static res_t *lift_class(res_t *in, int nin, Lctx *C, u128 Mod, u128 oL, uint64_t K, int wk, int *nout, int *minj, long *nclasses){
  u128 g = Mod, h = oL; while (h){ u128 q = g % h; g = h; h = q; } u128 G = g, F = oL / G;
  int twoL = 2 * C->L; kr_t *KR = malloc(sizeof(kr_t) * nin);
  for (int r = 0; r < nin; r++){ KR[r].key = in[r].n % G; KR[r].r = r; }
  /* expand every residue's D-residues to the new D-clock lcm(P, 2L) first, exactly as lift() does */
  res_t *ex = malloc(sizeof(res_t) * nin);
  for (int r = 0; r < nin; r++){ int P = in[r].P, P2 = P / gcdi(P, twoL) * twoL, rep = P2 / P; ex[r] = in[r]; ex[r].P = P2; ex[r].nx = in[r].nx * rep;
    ex[r].x = malloc(sizeof(int) * ex[r].nx); ex[r].b = malloc(sizeof(int) * ex[r].nx);
    for (int q = 0, k = 0; q < in[r].nx; q++) for (int i = 0; i < rep; i++, k++){ ex[r].x[k] = in[r].x[q] + P * i; ex[r].b[k] = in[r].b[q]; } }
  qsort(KR, nin, sizeof(kr_t), cmpkr);
  int cap = 1024, no = 0; res_t *out = malloc(sizeof(res_t) * cap); int mj = 1 << 30; long ncl = 0;
  /* inverse of (Mod / G) mod F, for gluing */
  u128 MG = (Mod / G) % F, inv = 0;
  { /* extended Euclid on (MG, F) */ __int128 a0 = (__int128)MG, b0 = (__int128)F, x0 = 1, x1 = 0; while (b0){ __int128 q = a0 / b0, t = a0 - q * b0; a0 = b0; b0 = t; t = x0 - q * x1; x0 = x1; x1 = t; }
    if (F == 1) inv = 0; else { x0 %= (__int128)F; if (x0 < 0) x0 += F; inv = (u128)x0; } }
  for (int s0 = 0; s0 < nin; ){
    int s1 = s0; while (s1 < nin && KR[s1].key == KR[s0].key) s1++;
    ncl++;
    unsigned char need[256]; memset(need, 0, sizeof need);
    for (int q = s0; q < s1; q++){ res_t *R = &ex[KR[q].r]; for (int i = 0; i < R->nx; i++) need[R->x[i] % twoL] = 1; }
    int ne = 0, E[256]; for (int e = 0; e < twoL; e++) if (need[e]) E[ne++] = e;
    u128 c0 = KR[s0].key;   /* class base: c0 mod G; class values v = c0 + G t, t < F (all of them, reached by every residue) */
    u192 stepm; pow2_mont(&C->MT, &stepm, G);
    #pragma omp parallel
    { int nt = omp_get_num_threads(), id = omp_get_thread_num(); long lo = (long)(F * id / nt), hi = (long)(F * (id + 1) / nt); int lmj = 1 << 30;
      u192 y; if (lo < hi) pow2_mont(&C->MT, &y, c0 + G * (u128)lo + oL * 4 - C->v);   /* + 4 o_L keeps the exponent >= v */
      int bv[256];
      for (long t = lo; t < hi; t++){
        u192 Y; toY(C, &Y, &y, K); int anyb = 0, mn = 1 << 30;
        for (int i = 0; i < ne; i++){ int b = Bat(C, &Y, E[i], wk); bv[E[i]] = b; if (b < mn) mn = b; if (b < TH) anyb = 1; }
        if (anyb){
          u128 v = (c0 + G * (u128)t) % oL;
          for (int q = s0; q < s1; q++){ res_t *R = &ex[KR[q].r]; int m = 0; int *bx = malloc(sizeof(int) * (R->nx + 1)), *bb = malloc(sizeof(int) * (R->nx + 1));
            for (int i = 0; i < R->nx; i++){ int b = R->b[i] > bv[R->x[i] % twoL] ? R->b[i] : bv[R->x[i] % twoL]; if (b < TH){ bx[m] = R->x[i]; bb[m] = b; m++; } }
            if (m){ u128 nr = R->n % oL; u128 d = (v + oL - nr) % oL; u128 tt = mulmod128((d / G) % F, inv, F);
              #pragma omp critical
              { if (no == cap){ cap *= 2; out = realloc(out, sizeof(res_t) * cap); }
                out[no].n = R->n + Mod * tt; out[no].P = R->P; out[no].nx = m; out[no].x = bx; out[no].b = bb; no++; } }
            else { free(bx); free(bb); } } }
        /* minimum over the class, counting only the e some residue needs, maxed with that residue's own running bound */
        if (mn < lmj) lmj = mn;
        u192 t2; montmul(&C->MT, &t2, &y, &stepm); y = t2; }
      #pragma omp critical
      { if (lmj < mj) mj = lmj; } }
    s0 = s1; }
  for (int r = 0; r < nin; r++){ free(ex[r].x); free(ex[r].b); } free(ex);
  free(KR); *nout = no; *minj = mj; *nclasses = ncl; return out; }
static int kill_mode(int argc, char **argv){
  TH = atoi(argv[1]); int L = atoi(argv[3]); u128 oL = parse128(argv[4]), G = parse128(argv[5]); double DL = atof(argv[6]);
  static Lctx C; setupL(&C, L); u128 F = oL / G; FILE *f = fopen(argv[2], "r"); char line[4096]; double T0 = omp_get_wtime();
  while (fgets(line, sizeof line, f)){
    if (omp_get_wtime() - T0 > DL){ printf("DEADLINE\n"); fflush(stdout); break; }
    char *p = line; char tok[64]; int k; if (sscanf(p, "%63s%n", tok, &k) != 1) continue; p += k; u128 c0 = parse128(tok);
    unsigned long long K; int wk; sscanf(p, "%llu %d%n", &K, &wk, &k); p += k; int E[256], ne = 0, e; while (sscanf(p, "%d%n", &e, &k) == 1){ E[ne++] = e; p += k; }
    long nsurv = 0; int mj = 1 << 30; double ts = omp_get_wtime();
    u192 stepm; pow2_mont(&C.MT, &stepm, G);
    #pragma omp parallel reduction(+:nsurv)
    { int nt = omp_get_num_threads(), id = omp_get_thread_num(); long lo = (long)(F * id / nt), hi = (long)(F * (id + 1) / nt); int lmj = 1 << 30;
      u192 y; if (lo < hi) pow2_mont(&C.MT, &y, c0 + G * (u128)lo + oL * 4 - C.v);
      for (long t = lo; t < hi; t++){ u192 Y; toY(&C, &Y, &y, K); int any = 0;
        for (int i = 0; i < ne; i++){ int b = Bat(&C, &Y, E[i], wk); if (b < lmj) lmj = b; if (b < TH) any = 1; }
        nsurv += any; u192 t2; montmul(&C.MT, &t2, &y, &stepm); y = t2; }
      #pragma omp critical
      { if (lmj < mj) mj = lmj; } }
    char cb[64]; p128(cb, c0); printf("CLASS %s values %llu survivors %ld min_bound %d sec %.1f\n", cb, (unsigned long long)F, nsurv, mj, omp_get_wtime() - ts); fflush(stdout); }
  return 0; }
int main(int argc, char **argv){
  s3_init(); if (getenv("KILL")) return kill_mode(argc, argv);
  TH = atoi(argv[1]); if (getenv("CTRL_ALL")) TH = 1 << 20;
  for (int i = 3; i < argc && XN < 32; i++){ int l; char os[64]; if (sscanf(argv[i], "%d:%63s", &l, os) != 2) continue; setupL(&CX[XN], l); XO[XN] = parse128(os); strcpy(XS[XN], os); XN++; }
  setupL(&C72, 72); setupL(&C78, 78); setupL(&C48, 48); setupL(&C54, 54); setupL(&C60, 60); setupL(&C90, 90); setupL(&C108, 108); MODE108 = argc > 3;
  const u128 o72 = 70607251260ULL, A = (u128)1596218129234820ULL, B = A * 24928, B60 = B * 525041;
  FILE *f = fopen(argv[2], "r"); long c, t; int gfloor = 1 << 30; int cells = 0;
  while (fscanf(f, "%ld %ld", &c, &t) == 2){
    u128 n0 = (u128)c + o72 + (u128)1062882 * t;
    uint64_t K = 1, bs = 2, P13 = 1594323; long e = c; while (e){ if (e & 1) K = K * bs % P13; bs = bs * bs % P13; e >>= 1; }
    int wk = s3_64(K);
    /* stage 0: all D residues mod 56160, bound from L = 72 */
    res_t r0; r0.n = n0; r0.P = 144; r0.nx = 0; r0.x = malloc(sizeof(int) * 144); r0.b = malloc(sizeof(int) * 144);
    { u192 y; pow2_mont(&C72.MT, &y, n0 - C72.v); u192 Y; toY(&C72, &Y, &y, K); int B72[144]; for (int q = 0; q < 144; q++) B72[q] = Bat(&C72, &Y, q, wk);
      for (int x = 0; x < 144; x++) if (B72[x] < TH){ r0.x[r0.nx] = x; r0.b[r0.nx++] = B72[x]; } }
    int n1, n2, n3, n4, m1, m2, m3, m4;
    fprintf(stderr, "cell %ld: stage0 nx %d\n", c, r0.nx);
    res_t *s1 = lift(&r0, 1, &C78, o72, 22607, K, wk, &n1, &m1); fprintf(stderr, "  78: %d (min %d)\n", n1, m1);
    res_t *s2a = lift(s1, n1, &C48, A, 24928, K, wk, &n2, &m2);   /* the 24928 lifts of A -> B; L = 48 and 54 both see n mod B */
    fprintf(stderr, "  48: %d\n", n2); int n2b, m2b; res_t *s2 = lift(s2a, n2, &C54, B, 1, K, wk, &n2b, &m2b); fprintf(stderr, "  54: %d (min %d)\n", n2b, m2b);
    if (getenv("DUMP54")){ FILE *fd = fopen(getenv("DUMP54"), "w"); char nb[64];
      for (int r = 0; r < n2b; r++){ p128(nb, s2[r].n); fprintf(fd, "%s %d", nb, s2[r].nx); for (int q = 0; q < s2[r].nx; q++) fprintf(fd, " %d:%d", s2[r].x[q], s2[r].b[q]); fputc('\n', fd); }
      fclose(fd); }
    if (XN){ res_t *cur = s2; int ncur = n2b;
      printf("cell c %ld t %ld TH %d: after 78: %d (min %d) | 48: %d | 54: %d (min %d); then the stages below in the order given\n", c, t, TH, n1, m1, n2, n2b, m2b); fflush(stdout);
      u128 Mod = B;
      for (int i = 0; i < XN && ncur; i++){ u128 g = Mod, h = XO[i]; while (h){ u128 q = g % h; g = h; h = q; } u128 F = XO[i] / g;
        if (F && Mod > ((u128)~(u128)0) / F){ printf("  extra L %d: modulus would pass 2^128, stop\n", CX[i].L); break; }
        int nn, mm; long ncls = 0; res_t *nx;
        if (getenv("CLASS") && F > 1){ nx = lift_class(cur, ncur, &CX[i], Mod, XO[i], K, wk, &nn, &mm, &ncls); printf("  (class mode: %ld classes for %d residues)\n", ncls, ncur); }
        else nx = lift(cur, ncur, &CX[i], Mod, (long)F, K, wk, &nn, &mm);
        long tot = 0; for (int r = 0; r < nn; r++) tot += nx[r].nx;
        printf("  extra L %d (o_L %s): lifts per residue %ld, residues in %d -> out %d (D-pairs %ld), min joint over all lifts %d\n", CX[i].L, XS[i], (long)F, ncur, nn, tot, mm); fflush(stdout);
        cur = nx; ncur = nn; Mod *= F; }
      if (ncur){ int fl = 1 << 30; for (int r = 0; r < ncur; r++) for (int q = 0; q < cur[r].nx; q++) if (cur[r].b[q] < fl) fl = cur[r].b[q];
        printf("  => SURVIVORS %d residues, floor >= %d (min of survivors)\n", ncur, fl); if (fl < gfloor) gfloor = fl;
        if (getenv("DUMPFIN")){ FILE *fd = fopen(getenv("DUMPFIN"), "w"); char nb[64], mb[64]; p128(mb, Mod);
          for (int r = 0; r < ncur; r++){ p128(nb, cur[r].n); fprintf(fd, "%s %s %d", nb, mb, cur[r].nx); for (int q = 0; q < cur[r].nx; q++) fprintf(fd, " %d:%d", cur[r].x[q], cur[r].b[q]); fputc('\n', fd); }
          fclose(fd); } }
      else { printf("  => NO SURVIVORS: floor >= %d\n", TH); if (TH < gfloor) gfloor = TH; }
      cells++; continue; }
    if (MODE108){ int n5, m5; lift(s2, n2b, &C108, B, 551853, K, wk, &n5, &m5); printf("cell c %ld t %ld: <%d after 78: %d (min %d) | 48: %d | 54: %d (min %d) | 108: %d (min %d) => floor >= %d\n", c, t, TH, n1, m1, n2, n2b, m2b, n5, m5, n5 ? m5 : TH); fflush(stdout); if ((n5 ? m5 : TH) < gfloor) gfloor = n5 ? m5 : TH; cells++; continue; }
    res_t *s3 = lift(s2, n2b, &C60, B, 525041, K, wk, &n3, &m3);
    fprintf(stderr, "  60: %d (min %d)\n", n3, m3); res_t *s4 = lift(s3, n3, &C90, B60, 59225, K, wk, &n4, &m4);
    int fl = n4 ? 0 : TH; if (n4){ fl = 1 << 30; for (int i = 0; i < n4; i++) for (int q = 0; q < s4[i].nx; q++) if (s4[i].b[q] < fl) fl = s4[i].b[q]; }
    printf("cell c %ld t %ld: <%d after 78: %d (min %d) | 48: %d (min %d) | 54: %d (min %d) | 60: %d (min %d) | 90: %d (min %d) => floor >= %d\n",
           c, t, TH, n1, m1, n2, m2, n2b, m2b, n3, m3, n4, m4, fl); fflush(stdout);
    if (fl < gfloor) gfloor = fl; cells++; }
  printf("CELLS %d  FLOOR over cells (capped at TH = %d): %d\n", cells, TH, gfloor); return 0; }
