/* Build 421 E2: off-ray co-weight lifter through L = 72, 78, 48, 54, 60, 90 (written for this build; uses raykiller405's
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
#include "cold405.h"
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
static int Bat(Lctx *C, const u192 *Y, int e, int wk){
  u192 V; if (cmp192(&C->Q[e], Y) >= 0) sub192(&V, &C->Q[e], Y); else { u192 t; add192(&t, &C->Q[e], &C->M); sub192(&V, &t, Y); }
  return 13 - wk + (iszero192(&V) ? 0 : s3_192(&V)); }
static u128 parse128(const char *s){ u128 x = 0; for (; *s; s++) x = x * 10 + (unsigned)(*s - '0'); return x; }
static void p128(char *b, u128 x){ char t[50]; int i = 49; t[i] = 0; if (!x) t[--i] = '0'; while (x){ t[--i] = '0' + (int)(x % 10); x /= 10; } strcpy(b, t + i); }
static Lctx C72, C78, C48, C54, C60, C90, C108; static int MODE108;
static int TH;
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
int main(int argc, char **argv){
  s3_init(); TH = atoi(argv[1]);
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
    if (MODE108){ int n5, m5; lift(s2, n2b, &C108, B, 551853, K, wk, &n5, &m5); printf("cell c %ld t %ld: <%d after 78: %d (min %d) | 48: %d | 54: %d (min %d) | 108: %d (min %d) => floor >= %d\n", c, t, TH, n1, m1, n2, n2b, m2b, n5, m5, n5 ? m5 : TH); fflush(stdout); if ((n5 ? m5 : TH) < gfloor) gfloor = n5 ? m5 : TH; cells++; continue; }
    res_t *s3 = lift(s2, n2b, &C60, B, 525041, K, wk, &n3, &m3);
    fprintf(stderr, "  60: %d (min %d)\n", n3, m3); res_t *s4 = lift(s3, n3, &C90, B60, 59225, K, wk, &n4, &m4);
    int fl = n4 ? 0 : TH; if (n4){ fl = 1 << 30; for (int i = 0; i < n4; i++) for (int q = 0; q < s4[i].nx; q++) if (s4[i].b[q] < fl) fl = s4[i].b[q]; }
    printf("cell c %ld t %ld: <%d after 78: %d (min %d) | 48: %d (min %d) | 54: %d (min %d) | 60: %d (min %d) | 90: %d (min %d) => floor >= %d\n",
           c, t, TH, n1, m1, n2, m2, n2b, m2b, n3, m3, n4, m4, fl); fflush(stdout);
    if (fl < gfloor) gfloor = fl; cells++; }
  printf("CELLS %d  FLOOR over cells (capped at TH = %d): %d\n", cells, TH, gfloor); return 0; }
