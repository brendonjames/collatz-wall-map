/* Build 631 Stage B2: the k-step joint (top digit, weight) window operator on every window state.
   Window state at step s: (B_s mod 8^(k+1), phase P = 9^s mod 8^(k+1)).  The k window steps use
     B32 : Q = (-B - e) mod 8, B' = (9B + e + c Q)/8, c <- 9c ;  B32P: Q = (3e - B) mod 8, B' = (9B - 3e + c Q)/8.
   Leaf q = (-B_(s+k)) mod 8, leaf weight x^(sum pop Q), x = 16/49.
   v_k(q) = sum of leaf weights ending at q, W_k = sum_q v_k(q), E_k = 8 sum (v_k(q)/W_k)^2 - 1 in [0, 7].
   Backward DP over levels j = 0..k (level j: B mod 8^(j+1), clock mod 8^(j+1)), one phase P at a time.
   Mode "mask": exact set of reachable end digits (u8 bitmask) for EVERY state; counts states whose whole window lands on
     one digit (E_k = 7 exactly), split by that digit, and prints the first witness (smallest phase index, smallest B) per digit.
   Mode "energy": exact integer vectors N_k(q) = v_k(q) 49^(3k) (u128), E_k ranked in long double; prints max E_k and min E_k with
     their states (exact recheck in Python), over all phases (stride 1) or every STRIDE-th phase.
   usage: joint631 MACH K mask|energy STRIDE */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef unsigned long long u64;
int main(int argc, char **argv){
  int mach = atoi(argv[1]), K = atoi(argv[2]); int emode = !strcmp(argv[3], "energy"); u64 stride = strtoull(argv[4], 0, 10);
  u64 md[10]; md[0] = 8; for (int j = 1; j <= K; j++) md[j] = md[j-1] * 8;      /* level j works mod 8^(j+1) */
  u64 MODT = md[K]; u64 np = 0; { u64 v = 1; do { np++; v = v * 9 % MODT; } while (v != 1); }
  u64 W1[4]; for (int p = 0; p < 4; p++){ u64 v = 1; for (int i = 0; i < p; i++) v *= 16; for (int i = 0; i < 3 - p; i++) v *= 49; W1[p] = v; }
  u64 cnt[8] = {0}, total = 0; u64 witB[8], witP[8], witI[8]; for (int q = 0; q < 8; q++) witI[q] = ~0ULL;
  long double gmax = -1, gmin = 99; u64 maxB = 0, maxP = 0, minB = 0, minP = 0;
  double t0 = omp_get_wtime();
  #pragma omp parallel
  { unsigned char *Mk[10]; u128 *Vk[10];
    for (int j = 0; j <= K; j++){ if (!emode) Mk[j] = malloc(md[j]); else Vk[j] = malloc(sizeof(u128) * 8 * md[j]); }
    u64 lc[8] = {0}, lt = 0; u64 lwB[8], lwP[8], lwI[8]; for (int q = 0; q < 8; q++) lwI[q] = ~0ULL;
    long double lmax = -1, lmin = 99; u64 lmaxB = 0, lmaxP = 0, lminB = 0, lminP = 0;
    #pragma omp for schedule(dynamic, 8)
    for (u64 ip = 0; ip < np; ip += stride){
      u64 P = 1; { /* P = 9^ip mod MODT */ u64 b = 9, e = ip; while (e){ if (e & 1) P = (u128)P * b % MODT; b = (u128)b * b % MODT; e >>= 1; } }
      for (int j = 0; j <= K; j++){
        u64 mm = md[j];
        if (j == 0){ for (u64 B = 0; B < 8; B++){ int q = (int)((8 - B) & 7); if (!emode) Mk[0][B] = (unsigned char)(1u << q); else { for (int r = 0; r < 8; r++) Vk[0][B*8+r] = 0; Vk[0][B*8+q] = 1; } } continue; }
        u64 c = P; for (int t = 0; t < K - j; t++) c = c * 9 % MODT; c %= mm;
        u64 mprev = md[j-1];
        for (u64 B = 0; B < mm; B++){
          unsigned char acc = 0; u128 av[8]; if (emode) for (int r = 0; r < 8; r++) av[r] = 0;
          for (int e = 0; e < 2; e++){
            int Q; u64 nb;
            if (!mach){ Q = (int)((16 - (int)(B & 7) - e) & 7); nb = (9 * B + (u64)e + (u128)c * (u64)Q % mm) % mm; }
            else { Q = (int)((8 + 3 * e - (int)(B & 7)) & 7); nb = (9 * B + mm - (u64)(3 * e) + (u128)c * (u64)Q % mm) % mm; }
            u64 B2 = (nb / 8) % mprev;
            if (!emode) acc |= Mk[j-1][B2];
            else { u64 w = W1[__builtin_popcount(Q)]; for (int r = 0; r < 8; r++) av[r] += (u128)w * Vk[j-1][B2*8+r]; }
          }
          if (!emode) Mk[j][B] = acc; else for (int r = 0; r < 8; r++) Vk[j][B*8+r] = av[r];
        }
      }
      /* top level K: every B mod 8^(K+1) at phase P */
      for (u64 B = 0; B < md[K]; B++){
        lt++;
        if (!emode){ unsigned char a = Mk[K][B]; if (__builtin_popcount(a) == 1){ int q = __builtin_ctz(a); lc[q]++;
            if (ip < lwI[q] || (ip == lwI[q] && B < lwB[q])){ lwI[q] = ip; lwB[q] = B; lwP[q] = P; } } }
        else { long double W = 0, S2 = 0; for (int r = 0; r < 8; r++){ long double v = (long double)Vk[K][B*8+r]; W += v; S2 += v * v; }
          long double E = 8 * S2 / (W * W) - 1;
          if (E > lmax){ lmax = E; lmaxB = B; lmaxP = P; } if (E < lmin){ lmin = E; lminB = B; lminP = P; } }
      }
    }
    #pragma omp critical
    { total += lt; for (int q = 0; q < 8; q++){ cnt[q] += lc[q]; if (lwI[q] < witI[q] || (lwI[q] == witI[q] && lwB[q] < witB[q])){ witI[q] = lwI[q]; witB[q] = lwB[q]; witP[q] = lwP[q]; } }
      if (lmax > gmax){ gmax = lmax; maxB = lmaxB; maxP = lmaxP; } if (lmin < gmin){ gmin = lmin; minB = lminB; minP = lminP; } }
    for (int j = 0; j <= K; j++){ if (!emode) free(Mk[j]); else free(Vk[j]); } }
  if (!emode){
    u64 all = 0; for (int q = 0; q < 8; q++) all += cnt[q];
    printf("mask mach %d k %d mod 8^%d phases %llu stride %llu states %llu one_digit_states %llu by_q", mach, K, K + 1, (unsigned long long)np, (unsigned long long)stride, (unsigned long long)total, (unsigned long long)all);
    for (int q = 0; q < 8; q++) printf(" %llu", (unsigned long long)cnt[q]);
    printf(" witnesses"); for (int q = 0; q < 8; q++) if (witI[q] != ~0ULL) printf(" q%d:(P=%llu,B=%llu)", q, (unsigned long long)witP[q], (unsigned long long)witB[q]);
    printf("\n");
  } else {
    printf("energy mach %d k %d mod 8^%d phases %llu stride %llu states %llu maxE %.15Lf at (P=%llu,B=%llu) minE %.15Lf at (P=%llu,B=%llu)\n", mach, K, K + 1,
      (unsigned long long)np, (unsigned long long)stride, (unsigned long long)total, gmax, (unsigned long long)maxP, (unsigned long long)maxB, gmin, (unsigned long long)minP, (unsigned long long)minB);
  }
  fprintf(stderr, "sec %.1f\n", omp_get_wtime() - t0);
  return 0; }
