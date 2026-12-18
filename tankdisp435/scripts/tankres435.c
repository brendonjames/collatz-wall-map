/* P0: post-tape tank residue law for the 9/8 relay (q = 8, p = 9, allowed digits {3, 7}) and the B5 5/4 relay
   (q = 4, p = 5, allowed {1, 3}), same transducer as 383 (read-only source discrepancy383/scripts/relaydisc383.c):
   for every legal tape of B digits the tank C_B = T^B(m) is formed; we histogram C_B mod q^K (K = 5) for every B in [BMIN, BMAX],
   and also the ringdown length R of the tank (number of further legal steps on blank tape).
   Exact in unsigned __int128.  usage: tankres435 which(9|5) BMIN BMAX nthreads out_prefix
   writes out_prefix_res.bin (uint64 [B][q^K]) and prints "R B r count" lines. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
static int Q, PP, E[8], ALW[8], BMIN, BMAX, QK; static u128 LIM;
#define K 5
#define RH 64
static int inv_mod(int a, int m){ for (int x = 1; x < m; x++) if ((a * x) % m == 1) return x; return -1; }
static int ring(u128 z){ int r = 0; while (ALW[(int)(z % Q)] && r < RH - 1 && z < LIM){ z = (PP * z + E[(int)(z % Q)]) / Q; r++; } return r; }
static void dfs(int t, u128 C, u128 P, unsigned long long *res, unsigned long long (*rh)[RH]){
  if (t >= BMIN){ res[(size_t)(t - BMIN) * QK + (int)(C % QK)]++; rh[t][ring(C)]++; }
  if (t == BMAX) return;
  int Pinv = inv_mod((int)(P % Q), Q);
  for (int d = 0; d < Q; d++){ if (!ALW[d]) continue;
    int c = (int)(C % Q); int b = ((((d - c) % Q) + Q) % Q * Pinv) % Q;
    u128 v = C + P * (u128)b; dfs(t + 1, (PP * v + E[d]) / Q, P * PP, res, rh); } }
int main(int argc, char **argv){
  int which = atoi(argv[1]); BMIN = atoi(argv[2]); BMAX = atoi(argv[3]); int nth = atoi(argv[4]); char *pre = argv[5];
  memset(ALW, 0, sizeof ALW);
  if (which == 9){ Q = 8; PP = 9; for (int r = 0; r < 8; r++) E[r] = (8 - r) % 8; E[3] = 5; E[7] = 9; ALW[3] = ALW[7] = 1; }
  else { Q = 4; PP = 5; E[0] = 0; E[1] = 3; E[2] = 2; E[3] = 1; ALW[1] = ALW[3] = 1; }
  QK = 1; for (int i = 0; i < K; i++) QK *= Q; LIM = ((u128)1) << 120;
  int NB = BMAX - BMIN + 1;
  unsigned long long *RES = calloc((size_t)NB * QK, 8); static unsigned long long RHall[80][RH];
  /* frontier at depth F */
  int F = 10; if (F > BMIN) F = BMIN;
  typedef struct { u128 C, P; } st; st *cur = malloc(sizeof(st) << F), *nxt = malloc(sizeof(st) << F); int nc = 1; cur[0].C = 0; cur[0].P = 1;
  for (int t = 0; t < F; t++){ int nn = 0;
    for (int i = 0; i < nc; i++){ u128 C = cur[i].C, P = cur[i].P; int Pinv = inv_mod((int)(P % Q), Q);
      for (int d = 0; d < Q; d++) if (ALW[d]){ int c = (int)(C % Q); int b = ((((d - c) % Q) + Q) % Q * Pinv) % Q;
        u128 v = C + P * (u128)b; nxt[nn].C = (PP * v + E[d]) / Q; nxt[nn].P = P * PP; nn++; } }
    st *tmp = cur; cur = nxt; nxt = tmp; nc = nn; }
  omp_set_num_threads(nth);
  #pragma omp parallel
  { unsigned long long *res = calloc((size_t)NB * QK, 8); unsigned long long (*rh)[RH] = calloc(80, sizeof *rh);
    #pragma omp for schedule(dynamic, 1)
    for (int i = 0; i < nc; i++) dfs(F, cur[i].C, cur[i].P, res, rh);
    #pragma omp critical
    { for (size_t j = 0; j < (size_t)NB * QK; j++) RES[j] += res[j]; for (int t = 0; t < 80; t++) for (int r = 0; r < RH; r++) RHall[t][r] += rh[t][r]; }
    free(res); free(rh); }
  char fn[512]; snprintf(fn, sizeof fn, "%s_res.bin", pre); FILE *f = fopen(fn, "wb"); fwrite(RES, 8, (size_t)NB * QK, f); fclose(f);
  for (int B = BMIN; B <= BMAX; B++) for (int r = 0; r < RH; r++) if (RHall[B][r]) printf("R %d %d %llu\n", B, r, RHall[B][r]);
  return 0; }
