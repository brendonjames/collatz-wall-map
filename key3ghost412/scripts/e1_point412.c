/* Build 412 E1: exhaustive pointwise scan of the k-step landing operator N_k(h) over every residue u mod 2^(2+3k).
   Column u = the 2^(k-1) weighted paths from u (k-1 steps, tilt 2^-pop(t)) and the landing weight 2^-pop(c); L_u[b] integer, scale 2^(3k-1).
   Bulk sets: ALL, not-ghost-cylinder (G_k), not-free (F_k), not-B_gamma (M_u >= gamma m(U), gamma = 2, 1.5) [index 0..4].
   For each bulk set: max M_u, count, count with pointwise TV >= 1/18 (9 Q >= 8 M, Q = sum_b |8 L_b - M|), max pointwise TV (as Q/M ratio),
   sums of Q and M (exact), and for each subset S of the 8 buckets max and min of 16 v_S(u) - 2|S| M_u (= 8 s.a_u), giving
   Lambda(B) = max_S (max - min) / (16 m(U)).  Integer arithmetic only.  usage: e1_point412 MACH k depth */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef long long i64; typedef unsigned long long u64;
static int mach, K, k; static u64 MOD, P; static u64 HS[16];
static u64 step(u64 y){
  if (mach == 0) return (y & 7) == 3 ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return (y & 7) == 3 ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  return (y & 7) == 3 ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3; }
static void walk(u64 z, int s, int w, i64 *L){
  z &= MOD - 1; int c = (int)((3 - (z & 3)) & 3);
  if (s == k - 1){ u64 y = z + c * HS[s]; L[(y >> 2) & 7] += (i64)1 << (3 * k - 1 - w - __builtin_popcount(c)); return; }
  for (int q = 0; q < 2; q++){ int t = c + 4 * q; walk(step(z + t * HS[s]), s + 1, w + __builtin_popcount(t), L); }
}
#define NB 5
typedef struct { i64 mx[256], mn[256]; i64 Mmax, Mmin; u64 cnt, bad, b4, b8, b2; i64 gq, gm; /* max g = gq/gm */ __int128 sQ, sM; } St;
int main(int argc, char **argv){
  if (!strcmp(argv[1], "B32")) { mach = 0; P = 9; } else if (!strcmp(argv[1], "B32P")) { mach = 1; P = 9; } else { mach = 2; P = 25; }
  k = atoi(argv[2]); int depth = atoi(argv[3]); K = 2 + 3 * k; MOD = (u64)1 << K;
  u64 h = 1; for (int i = 0; i < depth; i++) h = h * P % MOD;
  HS[0] = h; for (int i = 1; i < 16; i++) HS[i] = HS[i - 1] * P % MOD;
  u64 gm = ((u64)1 << (3 * k - 1)) - 1; u64 g0, g1;
  if (mach == 0){ g0 = (u64)-5; g1 = (u64)-9; } else if (mach == 1){ g0 = 7; g1 = (u64)-5; }
  else { u64 x = 1; for (int i = 0; i < 7; i++) x = x * (2 - 17 * x); g0 = (u64)-5 * x; g1 = (u64)-1 * x; }
  g0 &= gm; g1 &= gm;
  /* m(U) scaled: sum_u M_u / 2^K; gamma thresholds compare M_u * 2^K with gamma * sum M: two passes */
  int nt = omp_get_max_threads(); i64 *Ms = calloc(MOD, sizeof(i64)); __int128 tot = 0;
  #pragma omp parallel for schedule(static) reduction(+:tot)
  for (u64 u = 0; u < MOD; u++){ i64 L[8] = {0}; walk(u, 0, 0, L); i64 m = 0; for (int b = 0; b < 8; b++) m += L[b]; Ms[u] = m; tot += m; }
  St *st = calloc((size_t)nt * NB, sizeof(St));
  for (int i = 0; i < nt * NB; i++){ for (int S = 0; S < 256; S++){ st[i].mx[S] = -(1LL << 62); st[i].mn[S] = 1LL << 62; } st[i].Mmin = 1LL << 62; st[i].gm = 1; }
  #pragma omp parallel for schedule(static)
  for (u64 u = 0; u < MOD; u++){
    St *my = st + (size_t)omp_get_thread_num() * NB;
    i64 L[8] = {0}; walk(u, 0, 0, L); i64 M = Ms[u];
    int fr = 1; u64 z = u; for (int i = 0; i < k; i++){ if ((z & 3) != 3){ fr = 0; break; } z = step(z) & (MOD - 1); }
    int gh = ((u & gm) == g0) || ((u & gm) == g1);
    int in[NB] = {1, !gh, !fr, (__int128)M * MOD < 2 * tot, (__int128)M * MOD * 2 < 3 * tot};
    i64 Q = 0; for (int b = 0; b < 8; b++){ i64 d = 8 * L[b] - M; Q += d < 0 ? -d : d; }
    i64 v[256]; v[0] = 0; for (int S = 1; S < 256; S++) v[S] = v[S & (S - 1)] + L[__builtin_ctz(S)];
    for (int j = 0; j < NB; j++){ if (!in[j]) continue; St *s = my + j;
      for (int S = 0; S < 256; S++){ i64 x = 16 * v[S] - 2 * __builtin_popcount(S) * M; if (x > s->mx[S]) s->mx[S] = x; if (x < s->mn[S]) s->mn[S] = x; }
      if (M > s->Mmax) s->Mmax = M; if (M < s->Mmin) s->Mmin = M; s->cnt++;
      if (9 * Q >= 8 * M) s->bad++; if (4 * Q >= 16 * M) s->b4++; if (8 * Q >= 16 * M) s->b2++; if (2 * Q >= 16 * M) s->b8++;
      if ((__int128)Q * s->gm > (__int128)s->gq * M){ s->gq = Q; s->gm = M; }
      s->sQ += Q; s->sM += M; }
  }
  printf("MACH %s k %d depth %d K %d h %llu sumM %lld\n", argv[1], k, depth, K, (unsigned long long)h, (long long)tot);
  const char *nm[NB] = {"all", "not_ghost", "not_free", "not_Mge2", "not_Mge1.5"};
  for (int j = 0; j < NB; j++){
    St a = st[j]; for (int i = 1; i < nt; i++){ St *s = st + (size_t)i * NB + j;
      for (int S = 0; S < 256; S++){ if (s->mx[S] > a.mx[S]) a.mx[S] = s->mx[S]; if (s->mn[S] < a.mn[S]) a.mn[S] = s->mn[S]; }
      if (s->Mmax > a.Mmax) a.Mmax = s->Mmax; if (s->Mmin < a.Mmin) a.Mmin = s->Mmin; a.cnt += s->cnt; a.bad += s->bad; a.b4 += s->b4; a.b2 += s->b2; a.b8 += s->b8;
      if ((__int128)s->gq * a.gm > (__int128)a.gq * s->gm){ a.gq = s->gq; a.gm = s->gm; } a.sQ += s->sQ; a.sM += s->sM; }
    i64 lam = 0; for (int S = 1; S < 255; S++) if (a.mx[S] - a.mn[S] > lam) lam = a.mx[S] - a.mn[S];
    printf("SET %s cnt %llu Mmax %lld Mmin %lld lamnum %lld gq %lld gm %lld bad18 %llu bad8 %llu bad4 %llu bad2 %llu sQ %lld sM %lld\n", nm[j],
      a.cnt, a.Mmax, a.Mmin, lam, a.gq, a.gm, a.bad, a.b8, a.b4, a.b2, (long long)a.sQ, (long long)a.sM);
  }
  return 0; }
