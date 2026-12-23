/* Build 605: desert574.c verbatim (tree, cap, 256-bit free run, sharding, checkpoints) plus ONE addition: per-level free-run
   tallies for the weighted desert partition function, accumulated with difference arrays at every visited node:
     NF[r][d]  = #{level-r nodes with free run F >= d}                               (any size)
     NS[r][d]  = #{level-r nodes T with F >= d and T < 8^d}  (top bit a + 2 < 3d)
   They are summed over the shards finished in this run and written to DUMP (argv 6) together with the list of those shard ids,
   so separate runs (disjoint shard sets) merge by addition.  usage: desert605 R CKPT FL DEADLINE TOP.txt DUMP.txt
   Build 574: realblock564/scripts/desert564.c turned into a sharded, checkpointed, zero-RAM streaming DFS. The tree, the cap
   a_(j+1) <= 3F - 1, the 256-bit free run and the per-level statistics are 564's code verbatim; what changed:
   (1) the frontier is the set of level-FL nodes (FL = 14 by default, argv 4); each frontier node is one SHARD, walked depth-first to level R
       by one thread (OpenMP dynamic over shards); memory is one accumulator per shard, independent of the level sizes;
   (2) each finished shard appends one line to CKPT ("S idx nodes_r... | M_r... | arg_r... | best_d...") and is skipped on resume;
   (3) a wall-clock DEADLINE (argv 5): after it no new shard starts; unfinished shards stay OPEN and are listed by the merger;
   (4) levels 0..FL-1 are recorded once by the frontier generator (as in 564).
   usage: desert574 R CKPT FL DEADLINE TOP.txt     (TOP.txt gets the levels < FL and the frontier size)
   Original header follows.
 Build 564 Stage B: the bit-desert prefix tree of Build 562, in C, past weight 28.
   Level 0 is the single node T = 3 (last bit a = -1). A node T with last added bit a and free run F = freerun(T) has the children
   T + 2^(b+2) for a < b <= 3F - 1 (Build 562's prefix lemma cap a_(j+1) <= 3 freerun(T^(j)) - 1). Level r = binary weight 2 + r.
   freerun is the exact B_3,2 free run (y = 3 mod 4 steps: y = 3 mod 8 -> (9y+5)/8, y = 7 mod 8 -> (9y+9)/8), computed on 256-bit integers
   (4 x 64-bit limbs) with an overflow flag (any image reaching 2^250 sets it; the run is then invalid).
   Output per level r: nodes, M(r) = max free run on the level, the smallest T reaching M(r) (hex), and for every d the least level whose
   nodes reach free run >= d (that is tau_d* - 2 by Build 562's exactness statement).
   usage: desert564 R out.txt      (compile: gcc -O2 -fopenmp; run in /tmp only) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64; typedef unsigned __int128 u128;
typedef struct { u64 w[4]; } U;
#define RMAX 48
#define DMAXF 128
static volatile int overflow = 0;
static int fr(const U *T){
  U y = *T; int k = 0;
  while ((y.w[0] & 3) == 3){
    u64 c = ((y.w[0] & 7) == 3) ? 5 : 9;
    /* y = (9y + c) >> 3 */
    u128 carry = c; U z;
    for (int i = 0; i < 4; i++){ u128 t = (u128)y.w[i] * 9 + carry; z.w[i] = (u64)t; carry = t >> 64; }
    if (carry || (z.w[3] >> 58)) overflow = 1;
    for (int i = 0; i < 4; i++) y.w[i] = (z.w[i] >> 3) | (i < 3 ? (z.w[i+1] << 61) : 0);
    k++;
    if (k > 1000) { overflow = 1; break; }
  }
  return k;
}
static int lt(const U *a, const U *b){ for (int i = 3; i >= 0; i--){ if (a->w[i] != b->w[i]) return a->w[i] < b->w[i]; } return 0; }
typedef struct { long long nodes[RMAX+1]; int M[RMAX+1]; U arg[RMAX+1]; int best[DMAXF+1]; long long NF[RMAX+1][DMAXF+2], NS[RMAX+1][DMAXF+2]; } Acc;
static void tally(Acc *A, int a, int F, int r){ int Fc = F > DMAXF ? DMAXF : F; A->NF[r][1]++; A->NF[r][Fc+1]--; int lo = (a + 2)/3 + 1; if (lo <= Fc){ A->NS[r][lo]++; A->NS[r][Fc+1]--; } }
static int R;
static void visit(Acc *A, const U *T, int a, int F, int r){
  A->nodes[r]++; tally(A, a, F, r);
  if (F > A->M[r] || (F == A->M[r] && lt(T, &A->arg[r]))){ A->M[r] = F; A->arg[r] = *T; }
  for (int d = 1; d <= F && d <= DMAXF; d++) if (A->best[d] > r) A->best[d] = r;
  if (r == R) return;
  for (int b = a + 1; b <= 3*F - 1; b++){
    int bit = b + 2; if (bit >= 240) { overflow = 1; continue; }
    U C = *T; C.w[bit >> 6] |= 1ULL << (bit & 63);
    visit(A, &C, b, fr(&C), r + 1);
  }
}
static int FL = 14;
typedef struct { U T; int a, F, r; } Nd;
static Nd *fro; static int nfro = 0, capfro = 0;
static void gen(Acc *A, const U *T, int a, int F, int r){
  if (r == FL || r == R){ if (nfro == capfro){ capfro = capfro ? 2*capfro : 1024; fro = realloc(fro, capfro * sizeof(Nd)); } fro[nfro].T = *T; fro[nfro].a = a; fro[nfro].F = F; fro[nfro].r = r; nfro++; return; }
  A->nodes[r]++; tally(A, a, F, r);
  if (F > A->M[r] || (F == A->M[r] && lt(T, &A->arg[r]))){ A->M[r] = F; A->arg[r] = *T; }
  for (int d = 1; d <= F && d <= DMAXF; d++) if (A->best[d] > r) A->best[d] = r;
  for (int b = a + 1; b <= 3*F - 1; b++){ int bit = b + 2; if (bit >= 240) { overflow = 1; continue; } U C = *T; C.w[bit >> 6] |= 1ULL << (bit & 63); gen(A, &C, b, fr(&C), r + 1); }
}
static void init(Acc *A){ memset(A, 0, sizeof *A); for (int r = 0; r <= RMAX; r++){ A->M[r] = -1; memset(&A->arg[r], 0xff, sizeof(U)); } for (int d = 0; d <= DMAXF; d++) A->best[d] = 1 << 20; }
int main(int argc, char **argv){
  if (argc < 7){ fprintf(stderr, "usage: desert605 R CKPT FL DEADLINE TOP DUMP\n"); return 1; }
  R = atoi(argv[1]); const char *ck = argv[2]; FL = atoi(argv[3]); double DL = atof(argv[4]);
  if (R > RMAX || R < FL) { fprintf(stderr, "bad R\n"); return 1; }
  Acc *top = malloc(sizeof(Acc)); init(top);
  U T0; memset(&T0, 0, sizeof T0); T0.w[0] = 3;
  double t0 = omp_get_wtime();
  gen(top, &T0, -1, fr(&T0), 0);
  char *done = calloc(nfro + 1, 1); FILE *r = fopen(ck, "r"); char line[1 << 16];
  if (r){ while (fgets(line, sizeof line, r)){ int i, R2, n2; if (sscanf(line, "S %d R %d of %d", &i, &R2, &n2) == 3 && R2 == R && n2 == nfro && i < nfro) done[i] = 1; } fclose(r); }
  FILE *cf = fopen(ck, "a"); int nd = 0; Acc *G = malloc(sizeof(Acc)); init(G); int *mine = calloc(nfro + 1, sizeof(int));
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nfro; i++){
    if (done[i] || omp_get_wtime() - t0 > DL) continue;
    Acc *A = malloc(sizeof(Acc)); init(A); visit(A, &fro[i].T, fro[i].a, fro[i].F, fro[i].r);
    #pragma omp critical
    { fprintf(cf, "S %d R %d of %d ovf %d nodes", i, R, nfro, overflow); for (int q = FL; q <= R; q++) fprintf(cf, " %lld", A->nodes[q]);
      fprintf(cf, " M"); for (int q = FL; q <= R; q++) fprintf(cf, " %d", A->M[q]);
      fprintf(cf, " arg"); for (int q = FL; q <= R; q++) fprintf(cf, " %016llx%016llx%016llx%016llx", A->arg[q].w[3], A->arg[q].w[2], A->arg[q].w[1], A->arg[q].w[0]);
      fprintf(cf, " best"); for (int d = 1; d <= DMAXF; d++) fprintf(cf, " %d", A->best[d] > R ? -1 : A->best[d]);
      fprintf(cf, "\n"); fflush(cf); nd++; mine[i] = 1;
      for (int q = 0; q <= RMAX; q++) for (int d = 0; d <= DMAXF + 1; d++){ G->NF[q][d] += A->NF[q][d]; G->NS[q][d] += A->NS[q][d]; } }
    free(A); }
  fclose(cf);
  FILE *o = fopen(argv[5], "w");
  fprintf(o, "desert574 R %d FL %d frontier %d this_run_shards %d seconds %.1f overflow %d\n", R, FL, nfro, nd, omp_get_wtime() - t0, overflow);
  for (int q = 0; q < FL; q++) fprintf(o, "L %d nodes %lld M %d arg %016llx%016llx%016llx%016llx\n", q, top->nodes[q], top->M[q], top->arg[q].w[3], top->arg[q].w[2], top->arg[q].w[1], top->arg[q].w[0]);
  fprintf(o, "best"); for (int d = 1; d <= DMAXF; d++) fprintf(o, " %d", top->best[d] > R ? -1 : top->best[d]); fprintf(o, "\n");
  fclose(o);
  FILE *D = fopen(argv[6], "w"); fprintf(D, "desert605 dump R %d FL %d frontier %d shards", R, FL, nfro);
  for (int i = 0; i < nfro; i++) if (mine[i]) fprintf(D, " %d", i); fprintf(D, "\n");
  /* levels < FL come from the generator (top accumulator), once, in the run that has shard 0 (so merged dumps count them once) */
  for (int q = 0; q <= R; q++){
    long long f = 0, s = 0; fprintf(D, "NF %d", q);
    for (int d = 1; d <= DMAXF; d++){ f += (q < FL ? (mine[0] ? top->NF[q][d] : 0) : G->NF[q][d]); fprintf(D, " %lld", f); } fprintf(D, "\n");
    fprintf(D, "NS %d", q);
    for (int d = 1; d <= DMAXF; d++){ s += (q < FL ? (mine[0] ? top->NS[q][d] : 0) : G->NS[q][d]); fprintf(D, " %lld", s); } fprintf(D, "\n"); }
  fclose(D); return overflow; }
