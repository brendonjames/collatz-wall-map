/* ghost550.c -- Build 550: deep-2 ghost killer for ONE, TWO or THREE free bits (486's ghost486.py handled one or two, in Python).
   A state is (e_1, e_2 mod MA, x_1..x_m mod MX), m <= 3, for  3^e_1 + 3^e_2 - E = 2^x_1 + ... + 2^x_m.  For each prime p (applied in order):
   lift every e_t by fA = lcm(MA, ord_p 3)/MA and every x_i by fX = lcm(MX, ord_p 2)/MX; keep the lifts that satisfy the equation mod p.
   The x side is a meet in the middle: a hash of the fX values of 2^x_3, probed by the fX^2 pairs (x_1, x_2).
   Exact integer arithmetic throughout (p < 2^31, products < 2^62).
   usage: ghost550 STATESFILE p1 [p2 ...]      lines: 'F<fixed bits joined by _> STATE e=a,b modA=MA x=x1[,x2[,x3]] modX=MX'
          (a line 'PLANT ...' with the same format is a control that must survive)                                         */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef uint64_t u64;
static u64 pw(u64 b, u64 e, u64 m){ u64 r = 1 % m; b %= m; while (e){ if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
static u64 gcdu(u64 a, u64 b){ while (b){ u64 t = a % b; a = b; b = t; } return a; }
static u64 ordr(u64 g, u64 p){ /* order of g mod p via factoring p - 1 */
  u64 n = p - 1, o = n, m = n; for (u64 q = 2; q * q <= m; q++) if (m % q == 0){ while (m % q == 0) m /= q; while (o % q == 0 && pw(g, o / q, p) == 1) o /= q; }
  if (m > 1) while (o % m == 0 && pw(g, o / m, p) == 1) o /= m; return o; }
typedef struct { u64 e[2]; u64 MA; u64 x[3]; u64 MX; int nx; } St;
typedef struct { St *v; long n, cap; } SV;
static void spush(SV *S, const St *s){ if (S->n == S->cap){ S->cap = S->cap ? 2 * S->cap : 64; S->v = realloc(S->v, S->cap * sizeof(St)); } S->v[S->n++] = *s; }
static int NP; static u64 PRM[16], O3[16], O2[16];
/* one prime step on one state; appends survivors to OUT */
static void step(const St *s, u64 E, int ip, SV *OUT){
  u64 p = PRM[ip], o3 = O3[ip], o2 = O2[ip];
  u64 fA = (s->MA / gcdu(s->MA, o3) * o3) / s->MA, fX = (s->MX / gcdu(s->MX, o2) * o2) / s->MX;
  u64 MA2 = s->MA * fA, MX2 = s->MX * fX;
  u64 gX = pw(2, s->MX, p);           /* 2^x lifted by MX multiplies by gX */
  int NX = s->nx; u64 *v2 = malloc(8 * fX); { u64 v = pw(2, s->x[NX - 1], p); for (u64 u = 0; u < fX; u++){ v2[u] = v; v = v * gX % p; } }
  /* hash of v2 */
  u64 HS = 1; while (HS < 2 * fX) HS <<= 1; int64_t *HK = malloc(8 * HS); for (u64 t = 0; t < HS; t++) HK[t] = -1;
  for (u64 u = 0; u < fX; u++){ u64 h = (v2[u] * 0x9E3779B97F4A7C15ULL) >> 20 & (HS - 1); while (HK[h] >= 0) h = (h + 1) & (HS - 1); HK[h] = (int64_t)u; }
  u64 gA = pw(3, s->MA, p);
  for (u64 a0 = 0; a0 < fA; a0++) for (u64 a1 = 0; a1 < fA; a1++){
    u64 e0 = s->e[0] + s->MA * a0, e1 = s->e[1] + s->MA * a1;
    u64 r = (pw(3, e0, p) + pw(3, e1, p) + p - E % p) % p;
    u64 F0 = NX >= 3 ? fX : 1;                 /* x_1 loop only when three free bits */
    u64 v0 = NX >= 3 ? pw(2, s->x[0], p) : 0;
    for (u64 u0 = 0; u0 < F0; u0++, v0 = v0 * gX % p){
      /* when x_1 = x_2 (same residue, same modulus) the pair is unordered: u1 >= u0 covers every multiset once */
      int i1 = NX - 2;                           /* index of the middle loop exponent (x_2 of three, x_1 of two) */
      u64 ust = (NX >= 3 && s->x[0] == s->x[1]) ? u0 : 0, F1 = NX >= 2 ? fX : 1;
      u64 v1 = NX >= 2 ? pw(2, s->x[i1] + s->MX * ust, p) : 0;
      for (u64 u1 = ust; u1 < F1; u1++, v1 = v1 * gX % p){
        u64 need = (r + 2 * p - v0 - v1) % p; u64 h = (need * 0x9E3779B97F4A7C15ULL) >> 20 & (HS - 1);
        while (HK[h] >= 0){ if (v2[HK[h]] == need){ St t; t.e[0] = e0; t.e[1] = e1; t.MA = MA2; t.nx = NX; t.MX = MX2;
            if (NX == 3){ t.x[0] = s->x[0] + s->MX * u0; t.x[1] = s->x[1] + s->MX * u1; }
            else if (NX == 2) t.x[0] = s->x[0] + s->MX * u1;
            t.x[NX - 1] = s->x[NX - 1] + s->MX * (u64)HK[h]; spush(OUT, &t); } h = (h + 1) & (HS - 1); } } } }
  (void)gA; free(v2); free(HK); }
int main(int argc, char **argv){
  NP = argc - 2; for (int i = 0; i < NP; i++){ PRM[i] = strtoull(argv[2 + i], 0, 10); O3[i] = ordr(3, PRM[i]); O2[i] = ordr(2, PRM[i]);
    printf("prime %llu: 3-clock %llu, 2-clock %llu\n", (unsigned long long)PRM[i], (unsigned long long)O3[i], (unsigned long long)O2[i]); }
  FILE *f = fopen(argv[1], "r"); char line[512]; St *in = malloc(sizeof(St) * 100000); u64 *EE = malloc(8 * 100000); int *plant = malloc(4 * 100000); char (*tag)[64] = malloc(64 * 100000); int n = 0, ndup = 0;
  while (fgets(line, sizeof line, f)){
    char tg[64], xs[128]; unsigned long long a, b, MA, x0 = 0, x1 = 0, x2 = 0, MX; int pl = !strncmp(line, "PLANT ", 6); char *L = pl ? line + 6 : line;
    if (sscanf(L, "%63s STATE e=%llu,%llu modA=%llu x=%127s modX=%llu", tg, &a, &b, &MA, xs, &MX) != 6) continue;
    int nxv = sscanf(xs, "%llu,%llu,%llu", &x0, &x1, &x2); if (nxv < 1 || nxv > 3) continue;
    u64 E = 0; char *q = tg + 1; while (*q){ E += 1ULL << strtoul(q, &q, 10); if (*q == '_') q++; }
    if (nxv == 3 && x1 == x2 && x0 != x1){ unsigned long long t = x0; x0 = x2; x2 = t; }   /* put a repeated residue first */
    if (a > b){ unsigned long long t = a; a = b; b = t; }
    { int dup = 0; for (int j = 0; j < n; j++) if (in[j].e[0] == a && in[j].e[1] == b && in[j].x[0] == x0 && in[j].x[1] == x1 && in[j].x[2] == x2 && in[j].nx == nxv && plant[j] == pl && !strcmp(tag[j], tg)) dup = 1;
      if (dup){ ndup++; continue; } }
    in[n].e[0] = a; in[n].e[1] = b; in[n].MA = MA; in[n].x[0] = x0; in[n].x[1] = x1; in[n].x[2] = x2; in[n].nx = nxv; in[n].MX = MX; EE[n] = E; plant[n] = pl; strcpy(tag[n], tg); n++; }
  printf("ghost550: %d distinct states (%d duplicate lines: same trits in the other order)\n", n, ndup); fflush(stdout);
  long alive = 0, palive = 0, nplant = 0; double t0 = omp_get_wtime();
  #pragma omp parallel for schedule(dynamic, 1) reduction(+:alive, palive, nplant)
  for (int k = 0; k < n; k++){
    SV S = {0}; spush(&S, &in[k]); char trail[512] = ""; int used = 0;
    for (int i = 0; i < NP && S.n; i++){ SV T = {0}; for (long q = 0; q < S.n; q++) step(&S.v[q], EE[k], i, &T); free(S.v); S = T; used = i + 1;
      char b[48]; snprintf(b, sizeof b, " %llu:%ld", (unsigned long long)PRM[i], S.n); strncat(trail, b, sizeof trail - strlen(trail) - 1); }
    if (plant[k]){ nplant++; palive += S.n > 0; } else alive += S.n > 0;
    #pragma omp critical
    { char xb[96]; if (in[k].nx == 3) snprintf(xb, sizeof xb, "%llu,%llu,%llu", (unsigned long long)in[k].x[0], (unsigned long long)in[k].x[1], (unsigned long long)in[k].x[2]);
      else if (in[k].nx == 2) snprintf(xb, sizeof xb, "%llu,%llu", (unsigned long long)in[k].x[0], (unsigned long long)in[k].x[1]); else snprintf(xb, sizeof xb, "%llu", (unsigned long long)in[k].x[0]);
      printf("%s%s e=%llu,%llu x=%s: %s after %d primes; trail%s\n", plant[k] ? "PLANT " : "", tag[k], (unsigned long long)in[k].e[0], (unsigned long long)in[k].e[1], xb, S.n ? "ALIVE" : "DEAD", used, trail); fflush(stdout); }
    free(S.v); }
  printf("ghost states %d, alive %ld; plants %ld, alive %ld; %.1f s\nALL GHOSTS DEAD: %s\n", n - (int)nplant, alive, nplant, palive, omp_get_wtime() - t0, alive == 0 ? "True" : "False");
  return 0; }
