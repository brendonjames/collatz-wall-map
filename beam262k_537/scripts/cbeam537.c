/* Build 537: cbeam537.c = Build 497's cbeam497.c (copied) + POOL-FREE bounded top-W selection during scoring (see the
   comment in main): the candidate pool never exists; memory for selection is (W + threads * 4096) * 17 bytes.
   Build 497: cbeam497.c = Build 468's cbeam468.c (copied) + streaming memory:
   (1) the candidate pool is sized exactly (sum over parents of L - t0 + 1) instead of NB * (w1 + 1);
   (2) the new beam is built parent-block by parent-block (children grouped by parent with a counting sort, rank order kept
       in NBM), and every parent's exact state is freed as soon as its last child is built; parents with no surviving child
       are freed right after the cut.  So the two generations of member states no longer overlap in full.
   Output format, scoring, ordering and every arithmetic step are unchanged (W = 1024 replica of 431/468 checked). */
/* Build 468: cbeam468.c = Build 431's cbeam431.c (copied) + (1) a diversity cap CMAX: at most CMAX surviving children per
   parent (greedy over the exact (S desc, L1 desc, x asc) order; CMAX = 0 = no cap = 431 exactly), and (2) a lean memory layout:
   17-byte packed candidates, in-place quickselect (no score copy), candidates freed before the new beam is built.
   modes: beam W KEND w1 lamP lamM lamA POL CMAX outfile seeds...
   ORIGINAL HEADER: Build 431: cbeam431.c -- the whole one-bit fuel-gauge beam in C (pool, scoring, top-W cut, child construction).
   Map: T(y) = (3y+1)/2 if y odd else y/2.  Cone rule: step t+1 allowed iff t+1 <= FL[U_(t+1)], FL[u] = floor(u log2 3) (exact,
   from the bit length of 3^u).  Life L(x) = the time the orbit leaves the cone.  Restart identity: if b >= bitlen(x) then
   T^b(x + 2^b) = T^b(x) + 3^(U_b), so a child's orbit is the parent's up to b, then shifted by 3^(U_b).
   Every beam member carries its EXACT full state T^t0(x) (t0 = first landing spot of its window), so nothing is ever recomputed
   in Python and no valid-bit budget is ever exhausted on the stored state.  Child walks run on a 768-bit low window (snapshot of
   the parent's exact state + 3^U mod 2^768) with validity tracked; a walk that runs out of bits is redone exactly (fallback).
   Score of a child: S = L1 + lamP*Hpeak + lamM*Hmean + lamA*A10 where h(t) = FL[U_t] - t (headroom),
     Hpeak = max h over t in [max(b1, L1-120), L1]   (the 408 fuel gauge),
     Hmean = mean h over t in [max(b1, L1-160), L1],  A10 = sum max(0, h-10) over the same window.
   Pool cut: top W by (S desc, L1 desc, x asc) -- identical ordering to lineage408.py.
   Optional polish (POL > 0): the POL best new members get an exhaustive two-bit scan (b1 window w1, b2 window w1); grandchildren
   only update the level-(K+2) records (certified like everything else).
   modes:  beam  W KEND w1 lamP lamM lamA POL outfile seeds...
           dump  w1 w2 infile outfile      (infile: one stem per line, bits list; dumps every child's features + two-bit future) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#include <time.h>
#include <sys/resource.h>
typedef unsigned __int128 u128;
#define NW 12
#define CAP 640
#define UMAX 26000
#define MAXS 3000
static int FL[UMAX + 2];
static uint64_t *P3[UMAX + 2]; static int P3n[UMAX + 2];
static uint64_t P3w[UMAX + 2][NW];
static void init_tables(void){
  uint64_t *cur = calloc(CAP * 2, 8); int n = 1; cur[0] = 1;
  for (int u = 0; u <= UMAX + 1; u++){
    P3[u] = malloc((size_t)n * 8); memcpy(P3[u], cur, (size_t)n * 8); P3n[u] = n;
    for (int i = 0; i < NW; i++) P3w[u][i] = i < n ? cur[i] : 0;
    int top = 63 - __builtin_clzll(cur[n - 1]); FL[u] = 64 * (n - 1) + top;
    u128 c = 0; for (int i = 0; i < n; i++){ c += (u128)cur[i] * 3; cur[i] = (uint64_t)c; c >>= 64; } if (c) cur[n++] = (uint64_t)c; }
  free(cur); }
/* full-precision state */
typedef struct { uint64_t y[CAP]; int n; } big;
static inline void bstep(big *b, int odd){
  int n = b->n; uint64_t *y = b->y;
  if (odd){ u128 c = 1; for (int i = 0; i < n; i++){ c += (u128)y[i] * 3; y[i] = (uint64_t)c; c >>= 64; } if (c){ y[n++] = (uint64_t)c; if (n >= CAP){ fprintf(stderr, "CAP\n"); exit(3);} } }
  for (int i = 0; i < n - 1; i++) y[i] = (y[i] >> 1) | (y[i + 1] << 63); y[n - 1] >>= 1; if (n > 1 && y[n - 1] == 0) n--; b->n = n; }
static inline void badd3(big *b, int u){
  int n = b->n, m = P3n[u]; uint64_t *y = b->y; const uint64_t *p = P3[u]; if (m > n){ for (int i = n; i < m; i++) y[i] = 0; n = m; }
  u128 c = 0; int i; for (i = 0; i < m; i++){ c += (u128)y[i] + p[i]; y[i] = (uint64_t)c; c >>= 64; }
  for (; c && i < n; i++){ c += y[i]; y[i] = (uint64_t)c; c >>= 64; } if (c) y[n++] = (uint64_t)c; b->n = n; }
static inline void wstep(uint64_t *y, int odd){
  if (odd){ u128 c = 1; for (int i = 0; i < NW; i++){ c += (u128)y[i] * 3; y[i] = (uint64_t)c; c >>= 64; } }
  for (int i = 0; i < NW - 1; i++) y[i] = (y[i] >> 1) | (y[i + 1] << 63); y[NW - 1] >>= 1; }
static inline void wadd(uint64_t *y, const uint64_t *p){ u128 c = 0; for (int i = 0; i < NW; i++){ c += (u128)y[i] + p[i]; y[i] = (uint64_t)c; c >>= 64; } }
static double lamP = 5.3, lamM = 0, lamA = 0;
typedef struct { int L1, Hp; double Hm, A10; } feat;
static void features(const int *hs, int b1, int L1, feat *f){
  int lo = L1 - 120; if (lo < b1) lo = b1; int H = -1000000; for (int t = lo; t <= L1; t++) if (hs[t - b1] > H) H = hs[t - b1];
  int lo2 = L1 - 160; if (lo2 < b1) lo2 = b1; double s = 0, a = 0; for (int t = lo2; t <= L1; t++){ s += hs[t - b1]; if (hs[t - b1] > 10) a += hs[t - b1] - 10; }
  f->L1 = L1; f->Hp = H; f->Hm = s / (L1 - lo2 + 1); f->A10 = a; }
/* window walk from (y, t, U) with v valid bits; hs[t - tb] = headroom; returns life or -1 (out of bits / too long) */
static int wwalk(uint64_t *y, int t, int U, int v, int *hs, int tb, long long *st, uint64_t *snap, int *snapU){
  for (;;){
    if (t - tb >= MAXS) return -1;
    if (hs) hs[t - tb] = FL[U] - t;
    if (snap){ memcpy(snap + (size_t)(t - tb) * NW, y, NW * 8); snapU[t - tb] = U; }
    int o = (int)(y[0] & 1), U2 = U + o;
    if (t + 1 > FL[U2]) return t;
    if (v < 2) return -1;
    wstep(y, o); t++; U = U2; v--; (*st)++; } }
/* exact walk on a full state */
static int bwalk(big *b, int t, int U, int *hs, int tb, long long *st){
  for (;;){
    if (hs && t - tb >= MAXS){ fprintf(stderr, "MAXS exact\n"); exit(4); }
    if (hs) hs[t - tb] = FL[U] - t;
    int o = (int)(b->y[0] & 1), U2 = U + o;
    if (t + 1 > FL[U2]) return t;
    bstep(b, o); t++; U = U2; (*st)++; } }
typedef struct { int K, L, t0, U0, n; int *bits; uint64_t *st; int nst; double S; } member;   /* bits ascending */
static int cmpx(const int *ba, int ka, int ea, const int *bb, int kb, int eb){
  /* compare (parent bits ba[0..ka) + extra ea) vs (bb + eb) as integers; extra is the top bit; -1 if a < b */
  if (ea != eb) return ea < eb ? -1 : 1;
  int i = ka - 1, j = kb - 1;
  while (i >= 0 && j >= 0){ if (ba[i] != bb[j]) return ba[i] < bb[j] ? -1 : 1; i--; j--; }
  if (i >= 0) return 1; if (j >= 0) return -1; return 0; }
typedef struct __attribute__((packed)) { double S; int L1, par; uint8_t i; } cand;
#define B1(c) (BEAM[(c).par].t0 + (int)(c).i)
static member *BEAM; static int NB;
static int cmpc(const void *a, const void *b){
  const cand *x = a, *y = b;
  if (x->S != y->S) return x->S > y->S ? -1 : 1;
  if (x->L1 != y->L1) return x->L1 > y->L1 ? -1 : 1;
  return cmpx(BEAM[x->par].bits, BEAM[x->par].K, B1(*x), BEAM[y->par].bits, BEAM[y->par].K, B1(*y)); }
static void load(big *b, const member *m){ memcpy(b->y, m->st, (size_t)m->nst * 8); b->n = m->nst; }
/* build a member from bits: exact full state at t0 = max(bitlen, L - w1) */
static member make_seed(const int *bits, int K, int w1, long long *st){
  member m; m.K = K; m.bits = malloc(K * sizeof(int)); memcpy(m.bits, bits, K * sizeof(int));
  big *b = malloc(sizeof(big)); memset(b, 0, sizeof(big)); b->n = 1;
  for (int i = 0; i < K; i++) b->y[bits[i] / 64] |= 1ULL << (bits[i] % 64);
  b->n = bits[K - 1] / 64 + 1;
  big *c = malloc(sizeof(big)); *c = *b; int *hs = malloc(MAXS * 4 * 20);
  int t = 0, U = 0; for (;;){ int o = c->y[0] & 1, U2 = U + o; if (t + 1 > FL[U2]) break; bstep(c, o); t++; U = U2; }
  m.L = t; int bl = bits[K - 1] + 1; m.t0 = m.L - w1 > bl ? m.L - w1 : bl; if (m.t0 > m.L) m.t0 = m.L + 1;
  t = 0; U = 0; while (t < m.t0){ int o = b->y[0] & 1; bstep(b, o); U += o; t++; }
  m.U0 = U; m.nst = b->n; m.st = malloc((size_t)b->n * 8); memcpy(m.st, b->y, (size_t)b->n * 8); m.S = m.L;
  free(b); free(c); free(hs); (void)st; return m; }
static void print_bits(FILE *f, const int *bits, int K, int extra){
  fprintf(f, "["); for (int i = 0; i < K; i++) fprintf(f, "%s%d", i ? ", " : "", bits[i]); if (extra >= 0) fprintf(f, ", %d", extra); fprintf(f, "]"); }
int main(int argc, char **argv){
  init_tables();
  if (!strcmp(argv[1], "dump")){
    int w1 = atoi(argv[2]), w2 = atoi(argv[3]); FILE *in = fopen(argv[4], "r"), *out = fopen(argv[5], "w"); char line[1 << 16]; int sid = 0;
    fprintf(out, "# stem b1 hpar L1 Hpeak Hmean A10 L2 b2\n");
    while (fgets(line, sizeof line, in)){
      int bits[400], K = 0; char *p = line; while (*p){ while (*p && (*p < '0' || *p > '9')) p++; if (!*p) break; bits[K++] = strtol(p, &p, 10); }
      if (!K) continue; long long st = 0; member m = make_seed(bits, K, w1, &st);
      big *b = malloc(sizeof(big)); load(b, &m); int t = m.t0, U = m.U0; int n = m.L - m.t0 + 1;
      #pragma omp parallel for schedule(dynamic, 1)
      for (int i = 0; i < n; i++){
        int b1 = m.t0 + i; big *c = malloc(sizeof(big)); load(c, &m); int tt = m.t0, UU = m.U0; long long s2 = 0;
        while (tt < b1){ int o = c->y[0] & 1; bstep(c, o); UU += o; tt++; }
        int hpar = FL[UU] - b1; badd3(c, UU);
        int *hs = malloc(MAXS * 4); big *d = malloc(sizeof(big)); *d = *c;
        int L1 = bwalk(d, b1, UU, hs, b1, &s2); feat f; features(hs, b1, L1, &f);
        /* two-bit future: best grandchild over b2 in [max(b1+1, L1-w2), L1] */
        int lo = L1 - w2; if (lo < b1 + 1) lo = b1 + 1; int best = -1, bb = -1;
        *d = *c; int t2 = b1, U2 = UU;
        for (int b2 = b1 + 1; b2 <= L1; b2++){
          int o = d->y[0] & 1; bstep(d, o); U2 += o; t2++;
          if (b2 < lo) continue;
          big *e = malloc(sizeof(big)); *e = *d; badd3(e, U2); int L2 = bwalk(e, b2, U2, 0, 0, &s2); free(e);
          if (L2 > best){ best = L2; bb = b2; } }
        #pragma omp critical
        fprintf(out, "%d %d %d %d %d %.4f %.1f %d %d\n", sid, b1, hpar, L1, f.Hp, f.Hm, f.A10, best, bb);
        free(c); free(d); free(hs); }
      free(b); (void)t; (void)U; sid++; fflush(out); }
    fclose(out); return 0; }
  /* beam mode */
  int W = atoi(argv[2]), KEND = atoi(argv[3]), w1 = atoi(argv[4]); lamP = atof(argv[5]); lamM = atof(argv[6]); lamA = atof(argv[7]);
  int POL = atoi(argv[8]); int CMAX = atoi(argv[9]); FILE *out = fopen(argv[10], "w");
  int ns = argc - 11; long long STEPS = 0, FALLB = 0, PSTEPS = 0;
  fprintf(out, "# cbeam468 W %d w1 %d lamP %g lamM %g lamA %g POL %d CMAX %d seeds", W, w1, lamP, lamM, lamA, POL, CMAX);
  for (int i = 0; i < ns; i++) fprintf(out, " %s", argv[11 + i]); fprintf(out, "\n"); fflush(out);
  BEAM = malloc(sizeof(member) * ns); NB = 0; int K = -1;
  for (int i = 0; i < ns; i++){ long long x = atoll(argv[11 + i]); int bits[64], k = 0; for (int j = 0; j < 63; j++) if (x >> j & 1) bits[k++] = j;
    BEAM[NB++] = make_seed(bits, k, w1, &STEPS); K = k; }
  /* records for K+2 from polish */
  int recL2 = -1; int *recB2 = malloc(4 * 400); int recK2 = 0;
  double T0 = omp_get_wtime();
  while (K < KEND){
    int per = w1 + 1; size_t *off = malloc(sizeof(size_t) * (NB + 1)); off[0] = 0;
    for (int mi = 0; mi < NB; mi++){ int cn = BEAM[mi].L - BEAM[mi].t0 + 1; if (cn < 0) cn = 0; off[mi + 1] = off[mi] + (size_t)cn; }
    size_t NC = off[NB]; (void)NC;
    /* Build 537: POOL-FREE bounded top-W selection.  No pool of all candidates exists: each thread scores into a local
       buffer of LB candidates and flushes it into a global buffer G (capacity W + NTH*LB).  A flush first drops every
       candidate that is worse (in the exact (S desc, L1 desc, x asc) order) than the current W-th best THR; when G
       overflows W + NTH*LB it is sorted exactly and cut to W, and THR becomes its last entry.  THR only ever improves, so a
       dropped candidate could never have been in the final top W: the result equals the full-pool cut exactly.
       The level record (best L1, tie smaller x) is taken over every candidate on the fly, before any dropping. */
    const int LB = 4096; int NTH = omp_get_max_threads();
    size_t GCAP = (size_t)W + (size_t)NTH * LB + 1;
    cand *G = malloc(GCAP * sizeof(cand)); size_t gn = 0; int have_thr = 0; cand THR; memset(&THR, 0, sizeof THR);
    size_t n = 0; cand REC; int have_rec = 0; size_t PRUNES = 0;
    int *nc = calloc(NB, sizeof(int));
    #pragma omp parallel reduction(+:STEPS, FALLB)
    {
      big *b = malloc(sizeof(big)); uint64_t *snap = malloc((size_t)per * NW * 8); int *snapU = malloc(per * 4); int *hs = malloc(MAXS * 4);
      cand *loc = malloc((size_t)LB * sizeof(cand)); int ln = 0; size_t lcount = 0; cand lrec; int lhave = 0;
      #pragma omp for schedule(dynamic, 4)
      for (int mi = 0; mi < NB; mi++){
        member *m = &BEAM[mi]; load(b, m); int t = m->t0, U = m->U0, k = 0; long long st = 0;
        for (;;){ /* snapshots of the exact parent state over [t0, L] */
          if (t > m->L) break;
          for (int i = 0; i < NW; i++) snap[(size_t)k * NW + i] = i < b->n ? b->y[i] : 0; snapU[k] = U; k++;
          if (t == m->L) break; int o = b->y[0] & 1; bstep(b, o); U += o; t++; }
        for (int i = 0; i < k; i++){
          int b1 = m->t0 + i; uint64_t z[NW]; memcpy(z, snap + (size_t)i * NW, NW * 8); int Ub = snapU[i]; wadd(z, P3w[Ub]);
          int L1 = wwalk(z, b1, Ub, 64 * NW, hs, b1, &st, 0, 0);
          if (L1 < 0){ FALLB++; big *c = malloc(sizeof(big)); load(c, m); int tt = m->t0, UU = m->U0;
            while (tt < b1){ int o = c->y[0] & 1; bstep(c, o); UU += o; tt++; } badd3(c, UU); L1 = bwalk(c, b1, UU, hs, b1, &st); free(c); }
          feat f; features(hs, b1, L1, &f);
          cand cc; cc.L1 = L1; cc.par = mi; cc.i = (uint8_t)i;
          cc.S = (double)L1 + lamP * f.Hp + lamM * f.Hm + lamA * f.A10;   /* same float expression order as lineage408.py when lamM = lamA = 0 */
          if (lamM == 0 && lamA == 0) cc.S = L1 + lamP * f.Hp;
          lcount++;
          if (!lhave || cc.L1 > lrec.L1 || (cc.L1 == lrec.L1 && cmpx(BEAM[cc.par].bits, BEAM[cc.par].K, B1(cc), BEAM[lrec.par].bits, BEAM[lrec.par].K, B1(lrec)) < 0)){ lrec = cc; lhave = 1; }
          loc[ln++] = cc;
          if (ln == LB){
            #pragma omp critical(gsel)
            { for (int q = 0; q < ln; q++) if (!have_thr || cmpc(&loc[q], &THR) < 0) G[gn++] = loc[q];
              if (gn > GCAP - LB){ qsort(G, gn, sizeof(cand), cmpc); if (gn > (size_t)W) gn = W; THR = G[gn - 1]; have_thr = gn == (size_t)W; PRUNES++; } }
            ln = 0; } }
        nc[mi] = k; STEPS += st; }
      #pragma omp critical(gsel)
      { for (int q = 0; q < ln; q++) if (!have_thr || cmpc(&loc[q], &THR) < 0) G[gn++] = loc[q];
        if (gn > GCAP - LB){ qsort(G, gn, sizeof(cand), cmpc); if (gn > (size_t)W) gn = W; THR = G[gn - 1]; have_thr = gn == (size_t)W; PRUNES++; }
        n += lcount;
        if (lhave && (!have_rec || lrec.L1 > REC.L1 || (lrec.L1 == REC.L1 && cmpx(BEAM[lrec.par].bits, BEAM[lrec.par].K, B1(lrec), BEAM[REC.par].bits, BEAM[REC.par].K, B1(REC)) < 0))){ REC = lrec; have_rec = 1; } }
      free(b); free(snap); free(snapU); free(hs); free(loc);
    }
    free(off);
    int recL = REC.L1, recpar = REC.par, recb1 = B1(REC);
    if (CMAX > 0){ fprintf(stderr, "pool-free build: CMAX not supported\n"); return 2; }
    qsort(G, gn, sizeof(cand), cmpc); size_t keep = gn > (size_t)W ? (size_t)W : gn;
    cand *C = malloc(keep * sizeof(cand) + 1); memcpy(C, G, keep * sizeof(cand)); free(G);
    (void)PRUNES;
    /* record bits copied now (the record's parent may be freed during streaming) */
    int recK = BEAM[recpar].K; int *recbits = malloc(sizeof(int) * (recK + 1)); memcpy(recbits, BEAM[recpar].bits, sizeof(int) * recK);
    /* build new beam (exact child states), streamed by parent blocks */
    member *NBM = malloc(sizeof(member) * keep + 1);
    int *cnt = calloc(NB + 1, sizeof(int)); for (size_t j = 0; j < keep; j++) cnt[C[j].par]++;
    for (int i = 0; i < NB; i++) if (!cnt[i]){ free(BEAM[i].bits); free(BEAM[i].st); BEAM[i].bits = 0; BEAM[i].st = 0; }
    size_t *start = calloc(NB + 1, sizeof(size_t)); for (int i = 0; i < NB; i++) start[i + 1] = start[i] + cnt[i];
    size_t *ord = malloc(sizeof(size_t) * keep + 1); { size_t *fill = malloc(sizeof(size_t) * (NB + 1)); memcpy(fill, start, sizeof(size_t) * (NB + 1));
      for (size_t j = 0; j < keep; j++) ord[fill[C[j].par]++] = j; free(fill); }
    const int PBLK = 2048;
    for (int p0 = 0; p0 < NB; p0 += PBLK){
      int p1 = p0 + PBLK < NB ? p0 + PBLK : NB; size_t j0 = start[p0], j1 = start[p1];
      #pragma omp parallel
      {
        big *b = malloc(sizeof(big));
        #pragma omp for schedule(dynamic, 8)
        for (size_t jj = j0; jj < j1; jj++){
          size_t j = ord[jj];
          cand *c = &C[j]; member *p = &BEAM[c->par]; member *q = &NBM[j]; int cb1 = B1(*c);
          load(b, p); int t = p->t0, U = p->U0; while (t < cb1){ int o = b->y[0] & 1; bstep(b, o); U += o; t++; }
          badd3(b, U); q->K = p->K + 1; q->bits = malloc(q->K * 4); memcpy(q->bits, p->bits, p->K * 4); q->bits[p->K] = cb1;
          q->L = c->L1; q->S = c->S; int t0 = c->L1 - w1; if (t0 < cb1 + 1) t0 = cb1 + 1; q->t0 = t0;
          if (t0 > q->L) { q->t0 = q->L + 1; }
          while (t < q->t0 && t < q->L){ int o = b->y[0] & 1; bstep(b, o); U += o; t++; }
          q->U0 = U; q->nst = b->n; q->st = malloc((size_t)b->n * 8); memcpy(q->st, b->y, (size_t)b->n * 8); }
        free(b);
      }
      for (int i = p0; i < p1; i++) if (BEAM[i].st){ free(BEAM[i].bits); free(BEAM[i].st); BEAM[i].bits = 0; BEAM[i].st = 0; }
    }
    free(cnt); free(start); free(ord);
    /* optional two-bit polish of the POL best new members: records at K+2 only */
    if (POL > 0){
      int np = keep < (size_t)POL ? (int)keep : POL; int bestL = -1, bi = -1, bb1 = -1, bb2 = -1;
      #pragma omp parallel reduction(+:PSTEPS)
      {
        big *b = malloc(sizeof(big)); uint64_t *snap = malloc((size_t)(w1 + 1) * NW * 8); int *snapU = malloc((w1 + 1) * 4);
        uint64_t *s2 = malloc((size_t)MAXS * NW * 8); int *s2U = malloc(MAXS * 4); int lb = -1, li = -1, l1 = -1, l2 = -1;
        #pragma omp for schedule(dynamic, 1)
        for (int j = 0; j < np; j++){
          member *m = &NBM[j]; load(b, m); int t = m->t0, U = m->U0, k = 0; long long st = 0;
          for (;;){ if (t > m->L) break; for (int i = 0; i < NW; i++) snap[(size_t)k * NW + i] = i < b->n ? b->y[i] : 0; snapU[k] = U; k++;
            if (t == m->L) break; int o = b->y[0] & 1; bstep(b, o); U += o; t++; }
          for (int i = 0; i < k; i++){
            int b1 = m->t0 + i; uint64_t z[NW]; memcpy(z, snap + (size_t)i * NW, NW * 8); int Ub = snapU[i]; wadd(z, P3w[Ub]);
            int L1 = wwalk(z, b1, Ub, 64 * NW, 0, b1, &st, s2, s2U); if (L1 < 0) continue;
            int lo = L1 - w1; if (lo < b1 + 1) lo = b1 + 1;
            for (int b2 = lo; b2 <= L1; b2++){
              int kk = b2 - b1; uint64_t q[NW]; memcpy(q, s2 + (size_t)kk * NW, NW * 8); int U2 = s2U[kk]; wadd(q, P3w[U2]);
              int L2 = wwalk(q, b2, U2, 64 * NW - kk, 0, b2, &st, 0, 0); if (L2 < 0) continue;
              if (L2 > lb){ lb = L2; li = j; l1 = b1; l2 = b2; } } }
          PSTEPS += st; }
        #pragma omp critical
        { if (lb > bestL || (lb == bestL && li < bi)){ bestL = lb; bi = li; bb1 = l1; bb2 = l2; } }
        free(b); free(snap); free(snapU); free(s2); free(s2U);
      }
      if (bestL >= 0){ recL2 = bestL; recK2 = K + 3; member *m = &NBM[bi]; memcpy(recB2, m->bits, m->K * 4); recB2[m->K] = bb1; recB2[m->K + 1] = bb2; }
    }
    
    /* print the K+1 record (recomputed from rb, which was taken before compaction moved entries) */
    K++;
    { struct rusage ru; getrusage(RUSAGE_SELF, &ru); fprintf(out, "K %d L %d K/L %.6f pool %zu best_score %.1f steps %lld fallbacks %d t %.0fs rss %ldMB bits ", K, recL, (double)K / recL, n, NBM[0].S, STEPS, (int)FALLB, omp_get_wtime() - T0, ru.ru_maxrss / 1024); }
    print_bits(out, recbits, recK, recb1); free(recbits); fprintf(out, "\n");
    if (POL > 0 && recL2 >= 0){ fprintf(out, "P %d L %d polish bits ", recK2, recL2); print_bits(out, recB2, recK2, -1); fprintf(out, "\n"); }
    fflush(out);
    for (int i = 0; i < NB; i++){ free(BEAM[i].bits); free(BEAM[i].st); } free(BEAM);   /* all already freed (NULL) */ BEAM = NBM; NB = (int)keep; free(C); free(nc);
  }
  return 0; }
