/* Build 481 E1: size clash on the a = 0 mod 1458 ray of 2^9 (2^a - 1) = sum_{r=1..3} 3^{x_r} (3^{c_r} - 1).
   The right side is sum_r (3^{y_r} - 3^{x_r}), y_r = x_r + c_r: a signed sum of six powers of 3.  So N = 2^{a+9} - 512
   must have signed ternary weight <= 6.  For each a = 1458 k, k = k0..k1:
     top window: N has n+1 ternary digits, n = floor((a+9) log3 2); its top T digits are A = floor(3^{f + T - 1}), f = frac((a+9) log3 2)
                 (f from a 128-bit fixed-point log3 2).  Any signed representation of weight <= 6 splits into high terms (exponent >= n+1-T)
                 whose value is A' with |A' - A| <= 4, so weight >= min_{|d| <= 4} w(A + d), w = least signed ternary weight.
     bottom window: terms with exponent < 40 must represent N mod 3^40, so their weight >= c40(N mod 3^40) (least weight of a residue class).
     The two windows are disjoint (n + 1 - T >= 40), so weight(N) >= top + bottom.  A k is KILLED when top + bottom >= 7.
   Prints a summary and every k not killed (for exact recheck in Python).
   usage: clash481 k0 k1 nthreads */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <pthread.h>
typedef unsigned __int128 u128;
static const uint64_t LH = 0xa1849cc1a9a9e94eULL, LL = 0x043eaf7791f52142ULL;   /* floor(2^128 log3 2) */
#define T 25
static const uint64_t P40 = 12157665459056928801ULL;  /* 3^40 */
static int wint(int64_t v){ /* least signed ternary weight of an integer: balanced ternary digit count */
  int w = 0; if (v < 0) v = -v;
  while (v){ int r = v % 3; if (r == 1){ w++; v = (v - 1)/3; } else if (r == 2){ w++; v = (v + 1)/3; } else v /= 3; }
  return w; }
static int cost40(uint64_t u){ /* least weight of the class u mod 3^40 (terms below 3^40; free carry out). DP over digits, carry 0/1:
     at digit value v = d + carry_in (0..3) either write v (carry 0, cost v; only v <= 2) or write v - 3 (carry 1, cost 3 - v) */
  int c0 = 0, c1 = 1000;
  for (int i = 0; i < 40; i++){ int d = u % 3; u /= 3; int n0 = 1000, n1 = 1000;
    for (int cin = 0; cin < 2; cin++){ int base = cin ? c1 : c0; if (base >= 1000) continue; int v = d + cin;
      if (v <= 2 && base + v < n0) n0 = base + v;
      if (base + 3 - v < n1) n1 = base + 3 - v; }
    c0 = n0; c1 = n1; }
  return c0 < c1 ? c0 : c1; }
static uint64_t mulmod(uint64_t a, uint64_t b, uint64_t m){ return (uint64_t)((u128)a * b % m); }
static uint64_t powmod(uint64_t b, uint64_t e, uint64_t m){ uint64_t r = 1 % m; b %= m; while (e){ if (e & 1) r = mulmod(r, b, m); b = mulmod(b, b, m); e >>= 1; } return r; }
typedef struct { uint64_t k0, k1; uint64_t killed, survivors, topkill, botneeded; int histtop[40]; int minsum; uint64_t minsum_k; FILE *out; } job;
static pthread_mutex_t mx = PTHREAD_MUTEX_INITIALIZER;
static void *run(void *vp){ job *J = vp; const u128 L = ((u128)LH << 64) | LL; uint64_t ord = 2 * 4052555153018976267ULL; /* 2*3^39 = order of 2 mod 3^40 */
  J->minsum = 1000;
  for (uint64_t k = J->k0; k <= J->k1; k++){
    uint64_t a = 1458ULL * k, m = a + 9;
    u128 lo = (u128)m * LL; u128 hi = (u128)m * LH;                     /* m * L = hi * 2^64 + lo */
    u128 frac = (hi << 64) + lo;                                          /* mod 2^128 */
    long double f = (long double)(uint64_t)(frac >> 64) / 18446744073709551616.0L;
    long double v = powl(3.0L, f + (T - 1));
    int64_t A = (int64_t)floorl(v);
    int top = 1000; for (int d = -4; d <= 4; d++){ int w = wint(A + d); if (w < top) top = w; }
    if (top < 40) J->histtop[top]++;
    if (top >= 7){ J->killed++; J->topkill++; if (top < J->minsum){ J->minsum = top; J->minsum_k = k; } continue; }
    J->botneeded++;
    uint64_t N = (mulmod(512, (uint64_t)(((u128)powmod(2, a % ord, P40) + (P40 - 1)) % P40), P40));
    int bot = cost40(N);
    if (top + bot >= 7){ J->killed++; if (top + bot < J->minsum){ J->minsum = top + bot; J->minsum_k = k; } }
    else { J->survivors++; pthread_mutex_lock(&mx); fprintf(J->out, "SURVIVOR k %llu a %llu top %d bot %d\n", (unsigned long long)k, (unsigned long long)a, top, bot); fflush(J->out); pthread_mutex_unlock(&mx); }
  }
  return 0; }
int main(int argc, char **argv){
  uint64_t k0 = strtoull(argv[1], 0, 10), k1 = strtoull(argv[2], 0, 10); int nt = atoi(argv[3]);
  if (nt == 0){ /* debug: per-k top-window value A, top bound, bottom residue and bound */
    const u128 L = ((u128)LH << 64) | LL; uint64_t ord = 2 * 4052555153018976267ULL;
    for (uint64_t k = k0; k <= k1; k++){ uint64_t a = 1458ULL * k, m = a + 9; u128 fr = (((u128)m * LH) << 64) + (u128)m * LL;
      long double f = (long double)(uint64_t)(fr >> 64) / 18446744073709551616.0L; int64_t A = (int64_t)floorl(powl(3.0L, f + (T - 1)));
      int top = 1000; for (int d = -4; d <= 4; d++){ int w = wint(A + d); if (w < top) top = w; }
      uint64_t N = mulmod(512, (uint64_t)(((u128)powmod(2, a % ord, P40) + (P40 - 1)) % P40), P40);
      printf("%llu %lld %d %llu %d\n", (unsigned long long)k, (long long)A, top, (unsigned long long)N, cost40(N)); }
    return 0; }
  job *J = calloc(nt, sizeof(job)); pthread_t th[64]; uint64_t span = (k1 - k0 + 1 + nt - 1) / nt;
  for (int i = 0; i < nt; i++){ J[i].k0 = k0 + i * span; J[i].k1 = k0 + (i + 1) * span - 1; if (J[i].k1 > k1) J[i].k1 = k1; J[i].out = stdout; pthread_create(&th[i], 0, run, &J[i]); }
  uint64_t K = 0, S = 0, TK = 0, BN = 0; int hist[40] = {0}; int ms = 1000; uint64_t mk = 0;
  for (int i = 0; i < nt; i++){ pthread_join(th[i], 0); K += J[i].killed; S += J[i].survivors; TK += J[i].topkill; BN += J[i].botneeded;
    for (int j = 0; j < 40; j++) hist[j] += J[i].histtop[j]; if (J[i].minsum < ms){ ms = J[i].minsum; mk = J[i].minsum_k; } }
  printf("RANGE k %llu..%llu (a = 1458k, a <= %llu) killed %llu survivors %llu  top-window kills %llu  bottom window needed %llu  least lower bound %d (k %llu)\n",
    (unsigned long long)k0, (unsigned long long)k1, (unsigned long long)(1458ULL * k1), (unsigned long long)K, (unsigned long long)S, (unsigned long long)TK, (unsigned long long)BN, ms, (unsigned long long)mk);
  printf("TOPHIST"); for (int j = 0; j < 30; j++) printf(" %d", hist[j]); printf("\n");
  return 0; }
