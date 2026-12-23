/* Build 631 Stage A: exact k-step block multipliers for k = 1..6 by backward DP (one-step lookahead).
   State: carry B mod 8^k and clock c = 9^s mod 8^k.  One step with switch bit e:
     B32 : Q = (-B - e) mod 8, B' = (9B + e + c Q)/8          B32P: Q = (3e - B) mod 8, B' = (9B - 3e + c Q)/8
   V_k(B, c) = sum_e x^pop(Q) V_(k-1)(B' mod 8^(k-1), 9c mod 8^(k-1)),  V_0 = 1,  x = 16/49.
   Exact integers: N_k = V_k * 49^(3k) = sum_e 16^p 49^(3-p) N_(k-1)  (u128; 49^18 < 2^113).
   For each phase P = 9^s mod 8^6 (32,768 of them) the whole chain V_1..V_6 is built for that phase's clocks, so the
   level-j columns run over every clock 9^s mod 8^j as P does; max / min and argmax / argmin are kept per level.
   usage: kstep631 MACH(0|1) KMAX(<=6)  -> one line per k, same format as twocopy601/raw/kstep_c.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int mach, KM;
static void p128(u128 v){ char s[50]; int i = 49; s[i] = 0; if (!v){ printf("0"); return; } while (v){ s[--i] = '0' + (int)(v % 10); v /= 10; } printf("%s", s + i); }
int main(int argc, char **argv){
  mach = atoi(argv[1]); KM = atoi(argv[2]);
  u64 W1[4]; for (int p = 0; p < 4; p++){ u64 v = 1; for (int i = 0; i < p; i++) v *= 16; for (int i = 0; i < 3 - p; i++) v *= 49; W1[p] = v; }
  u64 MODK = 1; for (int i = 0; i < KM; i++) MODK *= 8;
  /* list of clocks mod 8^KM */
  u64 np = 0; { u64 v = 1; do { np++; v = v * 9 % MODK; } while (v != 1); }
  u64 *ph = malloc(sizeof(u64) * np); { u64 v = 1; for (u64 i = 0; i < np; i++){ ph[i] = v; v = v * 9 % MODK; } }
  u128 gM[8], gm[8]; u64 gMB[8], gMc[8], gmB[8], gmc[8];
  for (int k = 0; k < 8; k++){ gM[k] = 0; gm[k] = ~(u128)0; gMB[k] = gMc[k] = gmB[k] = gmc[k] = 0; }
  double t0 = omp_get_wtime();
  #pragma omp parallel
  { u128 *V[8]; u64 md[8]; md[0] = 1; for (int j = 1; j <= KM; j++) md[j] = md[j-1] * 8;
    for (int j = 0; j <= KM; j++) V[j] = malloc(sizeof(u128) * md[j]);
    u128 M[8], m[8]; u64 MB[8], Mc[8], mB[8], mc[8];
    for (int k = 0; k < 8; k++){ M[k] = 0; m[k] = ~(u128)0; MB[k] = Mc[k] = mB[k] = mc[k] = 0; }
    #pragma omp for schedule(dynamic, 16)
    for (u64 ip = 0; ip < np; ip++){
      u64 P = ph[ip];
      /* clock at level j (j steps remain, first of them uses clock c_j = 9^(KM-j) P mod 8^j) */
      V[0][0] = 1;
      for (int j = 1; j <= KM; j++){
        u64 c = P; for (int t = 0; t < KM - j; t++) c = c * 9 % MODK; c %= md[j];
        /* level j column only needs to be built once per distinct c mod 8^j; for j < KM it repeats, which is cheap */
        u64 mm = md[j], mprev = md[j-1];
        for (u64 B = 0; B < mm; B++){
          u128 acc = 0;
          for (int e = 0; e < 2; e++){
            int Q; u64 nb;
            if (!mach){ Q = (int)((16 - (int)(B & 7) - e) & 7); nb = (9 * B + (u64)e + c * (u64)Q % mm) % (8 * mm); }
            else { Q = (int)((8 + 3 * e - (int)(B & 7)) & 7); nb = (9 * B + 8 * mm - (u64)(3 * e) + c * (u64)Q % mm) % (8 * mm); }
            /* nb is 0 mod 8; nb/8 mod 8^(j-1) */
            u64 B2 = (nb / 8) % mprev;
            acc += (u128)W1[__builtin_popcount(Q)] * V[j-1][B2];
          }
          V[j][B] = acc;
          /* every (B mod 8^j, clock mod 8^j) state of level j is visited here; ties keep the smallest (B, c) */
          if (acc > M[j] || (acc == M[j] && (c < Mc[j] || (c == Mc[j] && B < MB[j])))){ M[j] = acc; MB[j] = B; Mc[j] = c; }
          if (acc < m[j] || (acc == m[j] && (c < mc[j] || (c == mc[j] && B < mB[j])))){ m[j] = acc; mB[j] = B; mc[j] = c; }
        }
      }
    }
    #pragma omp critical
    { for (int j = 1; j <= KM; j++){
        if (M[j] > gM[j] || (M[j] == gM[j] && (Mc[j] < gMc[j] || (Mc[j] == gMc[j] && MB[j] < gMB[j])))){ gM[j] = M[j]; gMB[j] = MB[j]; gMc[j] = Mc[j]; }
        if (m[j] < gm[j] || (m[j] == gm[j] && (mc[j] < gmc[j] || (mc[j] == gmc[j] && mB[j] < gmB[j])))){ gm[j] = m[j]; gmB[j] = mB[j]; gmc[j] = mc[j]; } } }
    for (int j = 0; j <= KM; j++) free(V[j]); }
  for (int k = 1; k <= KM; k++){
    u64 mk = 1; for (int i = 0; i < k; i++) mk *= 8; u64 npk = 0; { u64 v = 1; do { npk++; v = v * 9 % mk; } while (v != 1); }
    printf("mach %d k %d states %llu max_num ", mach, k, (unsigned long long)(mk * npk)); p128(gM[k]);
    printf(" at B=%llu c=%llu min_num ", (unsigned long long)gMB[k], (unsigned long long)gMc[k]); p128(gm[k]);
    printf(" at B=%llu c=%llu denom 49^%d\n", (unsigned long long)gmB[k], (unsigned long long)gmc[k], 3 * k); }
  fprintf(stderr, "mach %d KMAX %d phases %llu sec %.1f\n", mach, KM, (unsigned long long)np, omp_get_wtime() - t0);
  return 0; }
