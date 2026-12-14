/* Build 373: the k-step finite-state kernel.  State: u = z_(m-k) mod 2^K, phase h = P^(m-k) mod 2^K, K = need + shift*k.
   Machines (as in coinmix343.c):
     B32  (9y+5)/8 | (9y+9)/8,  coin = least t<8 with y+t h = 3 mod 4, children t = c, c+4      need 2 shift 3
     B32P (9y+5)/8 | (9y-7)/8   same coin rule                                                    need 2 shift 3
     B52  (25y+5)/8 | (25y+1)/8 same coin rule                                                    need 2 shift 3
     B5   (5y+1)/4 | (5y+3)/4,  coin = least t<4 with y+t h odd, children t = c, c+2             need 1 shift 2
     B53  z=(125y+39)/8, then halve to odd-preserving (z+1)/2 or z/2; coin least t<16 with the 3-step oddness, children c, c+8   need 3 shift 4
     WIRE halving wire: no admissible t ever (empty kernel)
   For each u: Mnum = sum_s 2^(Smax - S(s)), Dnum = sum_s 2^(Smax-S) (1[c_m=0] - 1[c_m=3]), Xnum = sum 2^(Smax-S)(2*1[c=0]-1[c=3]),
   P0num = sum 2^(Smax-S) 1[c_m=0].  rho = 1/2 exactly (integer weights).
   mode SCAN mach k nph : phases n = 0..nph-1 (nph = 0 -> all, i.e. the multiplicative order of P mod 2^K)
   mode DUMP mach k n out : int64 arrays M,D,X,P0 (4 x 2^K) for phase n, plus the coin table for all (u, s) as int8 (2^K x 2^k)
   mode COIN mach k n u s : print the coin path */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64; typedef __int128 i128;
static int mach, need, shift, nb, half;   /* nb = bits per t (weight scale) */
static u64 MASK;
static int ok(u64 y){
  if (mach == 5) return 0;
  if (mach == 3) return (int)(y & 1);
  if (mach == 4){ if (!(y & 1)) return 0; u64 z = (5 * y + 1) >> 1; if (!(z & 1)) return 0; z = (5 * z + 1) >> 1; return (int)(z & 1); }
  return (int)(y & 3) == 3; }
static u64 step(u64 y){   /* arithmetic mod 2^64; low bits exact */
  if (mach == 0) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9 * y + 5) >> 3 : (9 * y - 7) >> 3;
  if (mach == 2) return ((y & 7) == 3) ? (25 * y + 5) >> 3 : (25 * y + 1) >> 3;
  if (mach == 4){ u64 z = (125 * y + 39) >> 3; return (z & 1) ? (z + 1) >> 1 : z >> 1; }
  return ((y & 3) == 3) ? (5 * y + 1) >> 2 : (5 * y + 3) >> 2; }
static int coin(u64 y, u64 h){ for (int t = 0; t < (2 * half); t++) if (ok(y + (u64)t * h)) return t; return -1; }
static u64 P;
static int setm(const char *n){
  half = 4; need = 2; shift = 3; nb = 3;
  if (!strcmp(n, "B32")) { mach = 0; P = 9; } else if (!strcmp(n, "B32P")) { mach = 1; P = 9; }
  else if (!strcmp(n, "B52")) { mach = 2; P = 25; } else if (!strcmp(n, "B53")) { mach = 4; P = 125; half = 8; need = 3; shift = 4; nb = 4; }
  else if (!strcmp(n, "WIRE")) { mach = 5; P = 9; }
  else { mach = 3; P = 5; half = 2; need = 1; shift = 2; nb = 2; }
  return 0; }
typedef struct { i128 M, D, X, P0; } Acc;
static int K, k;
/* DFS: at level j (0..k-1) node image y (exact mod 2^(K - shift*j)), h_j = h P^j; weight exponent S */
static void dfs(u64 y, u64 h, int j, int S, Acc *a, int *path, int s, signed char *ct, unsigned sidx){
  int c = coin(y, h);
  if (c < 0) return;
  if (j == k){ i128 w = (i128)1 << (nb * k - S); a->M += w; a->D += w * ((c == 0) - (c == 3)); a->X += w * (2 * (c == 0) - (c == 3)); a->P0 += w * (c == 0);
    if (ct) ct[sidx] = (signed char)c; return; }
  for (int q = 0; q < 2; q++){ int t = c + q * half; u64 yy = y + (u64)t * h; if (!ok(yy)) continue;
    dfs(step(yy), h * P, j + 1, S + __builtin_popcount(t), a, path, s, ct, sidx | ((unsigned)q << j)); }
}
static u64 powm(u64 b, u64 e){ u64 r = 1; while (e){ if (e & 1) r *= b; b *= b; e >>= 1; } return r; }
int main(int argc, char **argv){
  setm(argv[2]); k = atoi(argv[3]); K = need + shift * k; MASK = (K == 64) ? ~0ULL : ((1ULL << K) - 1);
  u64 N = 1ULL << K;
  u64 ord = 1; { u64 x = P & MASK; while (x != 1){ x = (x * P) & MASK; ord++; } }
  if (!strcmp(argv[1], "COIN")){
    u64 n = strtoull(argv[4], 0, 10), u = strtoull(argv[5], 0, 10); unsigned s = atoi(argv[6]); u64 h = powm(P, n);
    u64 y = u; for (int j = 0; j <= k; j++){ int c = coin(y, h); printf("level %d y_mod %llu coin %d\n", j, (unsigned long long)(y & ((1ULL << (K - shift * j)) - 1)), c); if (j == k || c < 0) break;
      int q = (s >> j) & 1; int t = c + q * half; y = step(y + (u64)t * h); h *= P; }
    return 0; }
  if (!strcmp(argv[1], "GHOST")){   /* GHOST mach k nph seed : u in {-5,-9,7}; phases n = 0..nph-1 if nph <= ord, else nph random phases */
    u64 nph = strtoull(argv[4], 0, 10); u64 gh[3] = {(u64)-5 & MASK, (u64)-9 & MASK, 7};
    if (argc >= 8){ for (int g = 0; g < 3; g++) gh[g] = strtoull(argv[5 + g], 0, 10) & MASK; }   /* optional 2-adic points given mod 2^64 */
    double sc = (double)((i128)1 << (nb * k));
    double sM[3] = {0}, sD[3] = {0}, sX[3] = {0}, sR[3] = {0}, sRX[3] = {0}, mnD[3], mxD[3], mnX[3], mxX[3]; for (int g = 0; g < 3; g++){ mnD[g] = mnX[g] = 1e9; mxD[g] = mxX[g] = -1e9; }
    u64 cnt = 0, rs = 0x9E3779B97F4A7C15ULL; long long badD[3] = {0}, badX[3] = {0};
    for (u64 i = 0; i < nph; i++){ u64 n = i; if (nph > ord){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; n = rs % ord; } else if (i >= ord) break;
      u64 h = powm(P, n); cnt++;
      for (int g = 0; g < 3; g++){ Acc a = {0, 0, 0, 0}; dfs(gh[g], h, 0, 0, &a, 0, 0, 0, 0); double M = (double)a.M / sc, D = (double)a.D / sc, X = (double)a.X / sc;
        sM[g] += M; sD[g] += D; sX[g] += X; sR[g] += D / M; sRX[g] += X / M; if (D / M < mnD[g]) mnD[g] = D / M; if (D / M > mxD[g]) mxD[g] = D / M; if (X / M < mnX[g]) mnX[g] = X / M; if (X / M > mxX[g]) mxX[g] = X / M;
        if (9 * a.D >= a.M) badD[g]++; if (3 * a.X >= 2 * a.M) badX[g]++; } }
    const char *gn[3] = {"-5", "-9", "7"}; if (argc >= 8){ gn[0] = argv[5]; gn[1] = argv[6]; gn[2] = argv[7]; }
    for (int g = 0; g < 3; g++) printf("%s k=%d u=%s phases=%llu  mean M %.6f  mean D %.6f  mean X %.6f  mean D/M %.6f [%.4f, %.4f]  mean X/M %.6f [%.4f, %.4f]  frac D/M>=1/9 %.4f  frac X/M>=2/3 %.4f\n",
      argv[2], k, gn[g], (unsigned long long)cnt, sM[g] / cnt, sD[g] / cnt, sX[g] / cnt, sR[g] / cnt, mnD[g], mxD[g], sRX[g] / cnt, mnX[g], mxX[g], (double)badD[g] / cnt, (double)badX[g] / cnt);
    return 0; }
  if (!strcmp(argv[1], "DUMP")){
    u64 n = strtoull(argv[4], 0, 10); u64 h = powm(P, n);
    long long *arr = malloc(sizeof(long long) * 4 * N); signed char *ct = malloc(N << k);
    #pragma omp parallel for schedule(static)
    for (u64 u = 0; u < N; u++){ Acc a = {0, 0, 0, 0}; dfs(u, h, 0, 0, &a, 0, 0, ct + (u << k), 0);
      arr[u] = (long long)a.M; arr[N + u] = (long long)a.D; arr[2 * N + u] = (long long)a.X; arr[3 * N + u] = (long long)a.P0; }
    FILE *f = fopen(argv[5], "wb"); fwrite(arr, sizeof(long long), 4 * N, f); fwrite(ct, 1, N << k, f); fclose(f);
    printf("dumped K=%d N=%llu order=%llu\n", K, (unsigned long long)N, (unsigned long long)ord); return 0; }
  /* SCAN */
  u64 nph = strtoull(argv[4], 0, 10); if (nph == 0 || nph > ord) nph = ord;
  u64 gh[3] = {(u64)-5 & MASK, (u64)-9 & MASK, 7};
  /* global extremes */
  i128 bD_n = -1, bD_d = 1; u64 bD_u = 0, bD_ph = 0; i128 bX_n = -1, bX_d = 1; u64 bX_u = 0, bX_ph = 0;
  i128 bP_n = -1, bP_d = 1; u64 bP_u = 0, bP_ph = 0;
  i128 minM = -1, maxM = 0; u64 badD_max = 0, badD_min = ~0ULL, badX_max = 0, badX_min = ~0ULL, badXh_max = 0;
  double ghD[3][2], ghX[3][2]; for (int g = 0; g < 3; g++){ ghD[g][0] = ghX[g][0] = 1e9; ghD[g][1] = ghX[g][1] = -1e9; }
  long long *cntD = calloc(nph, 8), *cntX = calloc(nph, 8), *cntXh = calloc(nph, 8);
  int nt = omp_get_max_threads();
  for (u64 n = 0; n < nph; n++){
    u64 h = powm(P, n);
    i128 tD_n[64], tD_d[64], tX_n[64], tX_d[64], tP_n[64], tP_d[64], tminM[64], tmaxM[64]; u64 tDu[64], tXu[64], tPu[64]; long long cD[64], cX[64], cXh[64];
    for (int i = 0; i < nt; i++){ tD_n[i] = tX_n[i] = tP_n[i] = -1; tD_d[i] = tX_d[i] = tP_d[i] = 1; tminM[i] = -1; tmaxM[i] = 0; cD[i] = cX[i] = cXh[i] = 0; }
    #pragma omp parallel for schedule(static)
    for (u64 u = 0; u < N; u++){ int id = omp_get_thread_num(); Acc a = {0, 0, 0, 0}; dfs(u, h, 0, 0, &a, 0, 0, 0, 0);
      if (a.M == 0) continue;
      if (a.D * tD_d[id] > tD_n[id] * a.M){ tD_n[id] = a.D; tD_d[id] = a.M; tDu[id] = u; }
      if (a.X * tX_d[id] > tX_n[id] * a.M){ tX_n[id] = a.X; tX_d[id] = a.M; tXu[id] = u; }
      if (a.P0 * tP_d[id] > tP_n[id] * a.M){ tP_n[id] = a.P0; tP_d[id] = a.M; tPu[id] = u; }
      if (tminM[id] < 0 || a.M < tminM[id]) tminM[id] = a.M; if (a.M > tmaxM[id]) tmaxM[id] = a.M;
      if (9 * a.D >= a.M) cD[id]++; if (3 * a.X >= 2 * a.M) cX[id]++; if (2 * a.X >= a.M) cXh[id]++; }
    long long sD = 0, sX = 0, sXh = 0;
    for (int i = 0; i < nt; i++){
      if (tD_n[i] * bD_d > bD_n * tD_d[i]){ bD_n = tD_n[i]; bD_d = tD_d[i]; bD_u = tDu[i]; bD_ph = n; }
      if (tX_n[i] * bX_d > bX_n * tX_d[i]){ bX_n = tX_n[i]; bX_d = tX_d[i]; bX_u = tXu[i]; bX_ph = n; }
      if (tP_n[i] * bP_d > bP_n * tP_d[i]){ bP_n = tP_n[i]; bP_d = tP_d[i]; bP_u = tPu[i]; bP_ph = n; }
      if (tminM[i] >= 0 && (minM < 0 || tminM[i] < minM)) minM = tminM[i]; if (tmaxM[i] > maxM) maxM = tmaxM[i];
      sD += cD[i]; sX += cX[i]; sXh += cXh[i]; }
    cntD[n] = sD; cntX[n] = sX; cntXh[n] = sXh;
    if ((u64)sD > badD_max) badD_max = sD; if ((u64)sD < badD_min) badD_min = sD; if ((u64)sX > badX_max) badX_max = sX; if ((u64)sX < badX_min) badX_min = sX; if ((u64)sXh > badXh_max) badXh_max = sXh;
    for (int g = 0; g < 3; g++){ Acc a = {0, 0, 0, 0}; dfs(gh[g], h, 0, 0, &a, 0, 0, 0, 0); if (a.M == 0) continue;
      double rd = (double)a.D / (double)a.M, rx = (double)a.X / (double)a.M;
      if (rd < ghD[g][0]) ghD[g][0] = rd; if (rd > ghD[g][1]) ghD[g][1] = rd; if (rx < ghX[g][0]) ghX[g][0] = rx; if (rx > ghX[g][1]) ghX[g][1] = rx; }
  }
  double sc = (double)((i128)1 << (nb * k));
  printf("mach %s k %d K %d residues %llu phases %llu/%llu\n", argv[2], k, K, (unsigned long long)N, (unsigned long long)nph, (unsigned long long)ord);
  printf("maxD/M %.10f = %lld/%lld at u=%llu phase n=%llu\n", (double)bD_n / (double)bD_d, (long long)bD_n, (long long)bD_d, (unsigned long long)bD_u, (unsigned long long)bD_ph);
  printf("maxX/M %.10f = %lld/%lld at u=%llu phase n=%llu\n", (double)bX_n / (double)bX_d, (long long)bX_n, (long long)bX_d, (unsigned long long)bX_u, (unsigned long long)bX_ph);
  printf("maxP0/M %.10f at u=%llu phase n=%llu\n", (double)bP_n / (double)bP_d, (unsigned long long)bP_u, (unsigned long long)bP_ph);
  printf("M range [%.10f, %.10f] (rho=1/2 units)\n", (double)minM / sc, (double)maxM / sc);
  printf("bad count D/M>=1/9: min %llu max %llu (fraction max %.6e)\n", (unsigned long long)badD_min, (unsigned long long)badD_max, (double)badD_max / (double)N);
  printf("bad count X/M>=2/3: min %llu max %llu (fraction max %.6e); X/M>=1/2: max %llu (%.6e)\n", (unsigned long long)badX_min, (unsigned long long)badX_max, (double)badX_max / (double)N, (unsigned long long)badXh_max, (double)badXh_max / (double)N);
  const char *gn[3] = {"-5", "-9", "7"};
  for (int g = 0; g < 3; g++) printf("ghost u=%s: D/M in [%.10f, %.10f]  X/M in [%.10f, %.10f]\n", gn[g], ghD[g][0], ghD[g][1], ghX[g][0], ghX[g][1]);
  return 0; }
