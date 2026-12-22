/* Build 564 Stage B: the bit-desert prefix tree of Build 562, in C, past weight 28.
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
typedef struct { long long nodes[RMAX+1]; int M[RMAX+1]; U arg[RMAX+1]; int best[DMAXF+1]; } Acc;
static int R;
static void visit(Acc *A, const U *T, int a, int F, int r){
  A->nodes[r]++;
  if (F > A->M[r] || (F == A->M[r] && lt(T, &A->arg[r]))){ A->M[r] = F; A->arg[r] = *T; }
  for (int d = 1; d <= F && d <= DMAXF; d++) if (A->best[d] > r) A->best[d] = r;
  if (r == R) return;
  for (int b = a + 1; b <= 3*F - 1; b++){
    int bit = b + 2; if (bit >= 240) { overflow = 1; continue; }
    U C = *T; C.w[bit >> 6] |= 1ULL << (bit & 63);
    visit(A, &C, b, fr(&C), r + 1);
  }
}
#define FL 9
typedef struct { U T; int a, F, r; } Nd;
static Nd *fro; static int nfro = 0, capfro = 0;
static void gen(Acc *A, const U *T, int a, int F, int r){
  if (r == FL || r == R){ if (nfro == capfro){ capfro = capfro ? 2*capfro : 1024; fro = realloc(fro, capfro * sizeof(Nd)); } fro[nfro].T = *T; fro[nfro].a = a; fro[nfro].F = F; fro[nfro].r = r; nfro++; return; }
  A->nodes[r]++;
  if (F > A->M[r] || (F == A->M[r] && lt(T, &A->arg[r]))){ A->M[r] = F; A->arg[r] = *T; }
  for (int d = 1; d <= F && d <= DMAXF; d++) if (A->best[d] > r) A->best[d] = r;
  for (int b = a + 1; b <= 3*F - 1; b++){ int bit = b + 2; if (bit >= 240) { overflow = 1; continue; } U C = *T; C.w[bit >> 6] |= 1ULL << (bit & 63); gen(A, &C, b, fr(&C), r + 1); }
}
static void init(Acc *A){ memset(A, 0, sizeof *A); for (int r = 0; r <= RMAX; r++){ A->M[r] = -1; memset(&A->arg[r], 0xff, sizeof(U)); } for (int d = 0; d <= DMAXF; d++) A->best[d] = 1 << 20; }
int main(int argc, char **argv){
  R = atoi(argv[1]); if (R > RMAX || R < FL) { fprintf(stderr, "bad R\n"); return 1; }
  int nt = omp_get_max_threads(); Acc *acc = malloc(nt * sizeof(Acc)); for (int i = 0; i < nt; i++) init(&acc[i]);
  U T0; memset(&T0, 0, sizeof T0); T0.w[0] = 3;
  double t0 = omp_get_wtime();
  gen(&acc[0], &T0, -1, fr(&T0), 0);
  #pragma omp parallel for schedule(dynamic, 1)
  for (int i = 0; i < nfro; i++) visit(&acc[omp_get_thread_num()], &fro[i].T, fro[i].a, fro[i].F, fro[i].r);
  Acc *A = &acc[0];
  for (int t = 1; t < nt; t++){ Acc *B = &acc[t];
    for (int r = 0; r <= R; r++){ A->nodes[r] += B->nodes[r]; if (B->M[r] > A->M[r] || (B->M[r] == A->M[r] && B->M[r] >= 0 && lt(&B->arg[r], &A->arg[r]))){ A->M[r] = B->M[r]; A->arg[r] = B->arg[r]; } }
    for (int d = 0; d <= DMAXF; d++) if (B->best[d] < A->best[d]) A->best[d] = B->best[d]; }
  FILE *o = fopen(argv[2], "w");
  fprintf(o, "desert564 R %d threads %d frontier %d seconds %.1f overflow %d\n", R, nt, nfro, omp_get_wtime() - t0, overflow);
  int Dm = 0;
  for (int r = 0; r <= R; r++){ if (A->M[r] > Dm) Dm = A->M[r];
    fprintf(o, "L %d weight %d nodes %lld M %d Dmax %d arg %016llx%016llx%016llx%016llx\n", r, r + 2, A->nodes[r], A->M[r], Dm, A->arg[r].w[3], A->arg[r].w[2], A->arg[r].w[1], A->arg[r].w[0]); }
  for (int d = 1; d <= DMAXF; d++) if (A->best[d] <= R) fprintf(o, "TAU %d %d\n", d, A->best[d] + 2);
  fclose(o); return overflow;
}
