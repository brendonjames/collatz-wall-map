/* Build 525 E1: the size clash on the a = 0 mod 1458 ray, pushed toward a <= 3e13 (k <= 2e10).
   Same equation as the 481 kernel: 2^9 (2^a - 1) = sum_{r=1..3} 3^{x_r}(3^{c_r} - 1), so N = 2^{a+9} - 512 must have
   signed ternary weight <= 6.  For each a = 1458 k we bound that weight from below by two disjoint windows:

   top window (T = 30 digits): N has n+1 ternary digits, n = floor((a+9) log3 2), f = frac((a+9) log3 2).
     X = 3^{f + T - 1} = N / 3^{n+1-T} (up to the -512, which is invisible at this scale).  Any signed representation with
     <= 6 terms splits into terms at exponent >= n+1-T (value A' * 3^{n+1-T}) and terms below (|sum| <= 6 * 3^{n-T} = 2 * 3^{n+1-T}).
     So |A' - X| <= 2 (+tiny), |A' - floor X| <= 3.  We allow |d| <= SLOP = 5, which also swallows a floating error of up
     to 2 units in floor X (the measured error is below 2^-8 units, see the selftest).  top = min_{|d|<=5} w(floor X + d).
   bottom window (44 digits): terms with exponent < 44 represent N mod 3^44, so their weight >= cost44(N mod 3^44).
   The windows are disjoint because n+1-T >= 44 for every a >= 1458.  KILLED when top + bottom >= 7.

   Speed changes against 481 (same certificate, faster):
     - f is a 192-bit fixed-point number (three limbs of floor(2^192 log3 2)), advanced by the exact constant 1458*L each k,
       so the wrap (n grows by one extra digit) is detected exactly.
     - X is advanced multiplicatively in long double (times 3^{Delta}, divided by 3 on a wrap) and re-anchored from the exact f
       with powl every ANCHOR steps, so powl runs once per 2048 k instead of once per k (the drift at each anchor is printed per block).
     - w(floor X + d) for the 11 values of d: split floor X = H * 3^8 + l; the low chunk l + d is a table lookup giving
       (weight, carry); the high part H is converted (by the same 8-digit tables) once per k for carry-in 0 and 1 (and H +- 1 on the rare spill).
   Work is handed out in blocks of BLK k by an atomic counter; each finished block is printed, so any prefix of the
   output is a certificate for the blocks it lists (a partial run under a time cap is still exact).
   usage: clash525 k0 k1 nthreads [blk]      selftest: clash525 k0 k1 0  (prints per-k values for the Python cross-check) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <pthread.h>
#include <time.h>
typedef unsigned __int128 u128;
static const uint64_t L2 = 0xa1849cc1a9a9e94eULL, L1 = 0x043eaf7791f52142ULL, L0 = 0x090a48ddb0de33c5ULL; /* floor(2^192 log3 2) */
#define T 30
#define SLOP 5
#define ANCHOR 2048
#define C8 6561
static int8_t lw[C8 + 64], lc[C8 + 64]; /* low chunk tables for values -SLOP-1 .. C8+SLOP : weight and carry out (-1,0,1) */
#define LOFF 16
typedef struct { int w; int c; } wc;
/* balanced-ternary weight of v (any sign, |v| small), digit by digit, over exactly 8 digits; returns weight and carry out */
static wc chunk8(int v){ int w = 0; for (int i = 0; i < 8; i++){ int r = ((v % 3) + 3) % 3; if (r == 1){ w++; v = (v - 1) / 3; } else if (r == 2){ w++; v = (v + 1) / 3; } else v /= 3; } wc o = { w, v }; return o; }
static int wint(int64_t v){ int w = 0; if (v < 0) v = -v;
  while (v){ int r = v % 3; if (r == 1){ w++; v = (v - 1) / 3; } else if (r == 2){ w++; v = (v + 1) / 3; } else v /= 3; } return w; }
static void init_tables(void){ for (int v = -LOFF; v < C8 + LOFF; v++){ wc o = chunk8(v); lw[v + LOFF] = o.w; lc[v + LOFF] = o.c; } }
static int wtab(int64_t v){ /* balanced-ternary weight of v >= 0 by 8-digit table chunks (same digits as wint) */
  int w = 0; while (v){ int lo = (int)(v % C8); v /= C8; w += lw[lo + LOFF]; v += lc[lo + LOFF]; } return w; }
static int top_bound(int64_t A){ /* min over |d| <= SLOP of w(A + d) */
  int64_t H = A / C8; int l = (int)(A - H * C8); int wh[3][3]; int have[3] = {0,0,0};
  int best = 1000;
  for (int d = -SLOP; d <= SLOP; d++){ int v = l + d; int idx = 1; /* high part H + spill */
    if (v < 0){ v += C8; idx = 0; } else if (v >= C8){ v -= C8; idx = 2; }
    int w = lw[v + LOFF], c = lc[v + LOFF]; /* c in {0, 1} for v in [0, C8) */
    if (!have[idx]){ int64_t h = H + idx - 1; wh[idx][0] = wtab(h); wh[idx][1] = wtab(h + 1); have[idx] = 1; }
    int tot = w + wh[idx][c]; if (tot < best) best = tot; }
  return best; }
/* ---- bottom window mod 3^44 (> 2^64): 128-bit arithmetic with split multiplication ---- */
static u128 P44;
static u128 mulmod44(u128 a, u128 b){ /* a, b < 3^44 < 2^70 */
  u128 bl = b & ((((u128)1) << 35) - 1), bh = b >> 35;           /* b = bh 2^35 + bl, bh < 2^35 */
  u128 t = (a * bh) % P44; t = (t << 35) % P44; return (t + (a * bl) % P44) % P44; }
static u128 powmod44(u128 b, u128 e){ u128 r = 1; b %= P44; while (e){ if (e & 1) r = mulmod44(r, b); b = mulmod44(b, b); e >>= 1; } return r; }
static int cost44(u128 u){ int c0 = 0, c1 = 1000;
  for (int i = 0; i < 44; i++){ int d = (int)(u % 3); u /= 3; int n0 = 1000, n1 = 1000;
    for (int cin = 0; cin < 2; cin++){ int base = cin ? c1 : c0; if (base >= 1000) continue; int v = d + cin;
      if (v <= 2 && base + v < n0) n0 = base + v; if (base + 3 - v < n1) n1 = base + 3 - v; }
    c0 = n0; c1 = n1; }
  return c0 < c1 ? c0 : c1; }
static u128 ORD44; /* 2 * 3^43 = order of 2 mod 3^44 */
static int bottom(uint64_t a){ u128 p = powmod44(2, (u128)a % ORD44); u128 N = mulmod44(512, (p + P44 - 1) % P44); return cost44(N); }
/* ---- exact 192-bit fractional part of m * L ---- */
typedef struct { uint64_t h, m, l; } f192;   /* value / 2^192 */
static f192 mulL(uint64_t m){ /* (m * L) mod 2^192 */
  u128 p0 = (u128)m * L0, p1 = (u128)m * L1, p2 = (u128)m * L2; f192 r; r.l = (uint64_t)p0;
  u128 s = (p0 >> 64) + (uint64_t)p1; r.m = (uint64_t)s; s = (s >> 64) + (p1 >> 64) + (uint64_t)p2; r.h = (uint64_t)s; return r; }
static int add192(f192 *x, const f192 *y){ /* x += y mod 2^192, returns the carry out (= wrap of the fractional part) */
  u128 s = (u128)x->l + y->l; x->l = (uint64_t)s; s = (s >> 64) + x->m + y->m; x->m = (uint64_t)s; s = (s >> 64) + x->h + y->h; x->h = (uint64_t)s; return (int)(s >> 64); }
static long double Xof(const f192 *f){ long double fr = (long double)f->h / 18446744073709551616.0L + (long double)f->m / 340282366920938463463374607431768211456.0L;
  return powl(3.0L, fr + (T - 1)); }
/* ---- threaded driver ---- */
static uint64_t gk0, gk1, BLK; static uint64_t next_blk = 0; static pthread_mutex_t mx = PTHREAD_MUTEX_INITIALIZER;
static uint64_t gkill, gsurv, gtop, gbot; static uint64_t ghist[64]; static int gmin = 1000; static uint64_t gmink; static long double gmaxdrift = 0;
static void *run(void *vp){ (void)vp; f192 D = mulL(1458); long double M = powl(3.0L, (long double)D.h / 18446744073709551616.0L + (long double)D.m / 340282366920938463463374607431768211456.0L);
  for (;;){ pthread_mutex_lock(&mx); uint64_t b = next_blk++; pthread_mutex_unlock(&mx);
    uint64_t k0 = gk0 + b * BLK; if (k0 > gk1 || k0 < gk0) break; uint64_t k1 = k0 + BLK - 1; if (k1 > gk1) k1 = gk1;
    uint64_t kill = 0, surv = 0, top7 = 0, botn = 0, hist[64] = {0}; int mn = 1000; uint64_t mnk = 0; long double drift = 0;
    f192 f; long double X = 0;
    for (uint64_t k = k0; k <= k1; k++){
      if (k == k0){ f = mulL(1458ULL * k + 9); X = Xof(&f); }
      else { int wrap = add192(&f, &D); X *= M; if (wrap) X /= 3.0L;
        if ((k - k0) % ANCHOR == 0){ f192 g = mulL(1458ULL * k + 9);   /* re-anchor; record how far the incremental X had drifted */
          if (g.h != f.h || g.m != f.m || g.l != f.l){ fprintf(stderr, "FIXED-POINT MISMATCH at k %llu\n", (unsigned long long)k); exit(3); }
          long double Xa = Xof(&g); long double dd = fabsl(Xa - X); if (dd > drift) drift = dd; X = Xa; } }
      int64_t A = (int64_t)floorl(X); int top = top_bound(A); if (top < 64) hist[top]++;
      if (top >= 7){ kill++; top7++; if (top < mn){ mn = top; mnk = k; } continue; }
      botn++; uint64_t a = 1458ULL * k; int bot = bottom(a);
      if (top + bot >= 7){ kill++; if (top + bot < mn){ mn = top + bot; mnk = k; } }
      else { surv++; pthread_mutex_lock(&mx); printf("SURVIVOR k %llu a %llu top %d bot %d\n", (unsigned long long)k, (unsigned long long)a, top, bot); fflush(stdout); pthread_mutex_unlock(&mx); }
    }
    pthread_mutex_lock(&mx); gkill += kill; gsurv += surv; gtop += top7; gbot += botn; for (int j = 0; j < 64; j++) ghist[j] += hist[j];
    if (mn < gmin){ gmin = mn; gmink = mnk; } if (drift > gmaxdrift) gmaxdrift = drift;
    printf("BLOCK k %llu..%llu killed %llu survivors %llu topkills %llu bottom %llu least %d (k %llu) drift %.3Le t %ld\n", (unsigned long long)k0, (unsigned long long)k1,
      (unsigned long long)kill, (unsigned long long)surv, (unsigned long long)top7, (unsigned long long)botn, mn, (unsigned long long)mnk, drift, (long)time(0)); fflush(stdout);
    pthread_mutex_unlock(&mx); }
  return 0; }
int main(int argc, char **argv){
  init_tables(); P44 = 1; for (int i = 0; i < 44; i++) P44 *= 3; ORD44 = 2; for (int i = 0; i < 43; i++) ORD44 *= 3;
  gk0 = strtoull(argv[1], 0, 10); gk1 = strtoull(argv[2], 0, 10); int nt = atoi(argv[3]); BLK = argc > 4 ? strtoull(argv[4], 0, 10) : 100000000ULL;
  if (nt == 0){ /* selftest rows: k A top N44(hi, lo as decimal pieces) bottom, plus the incremental X vs direct powl */
    f192 D = mulL(1458); long double M = powl(3.0L, (long double)D.h / 18446744073709551616.0L + (long double)D.m / 340282366920938463463374607431768211456.0L);
    f192 f = mulL(1458ULL * gk0 + 9); long double X = Xof(&f);
    for (uint64_t k = gk0; k <= gk1; k++){ if (k > gk0){ int wrap = add192(&f, &D); X *= M; if (wrap) X /= 3.0L; }
      f192 g = mulL(1458ULL * k + 9); long double Xd = Xof(&g); int64_t A = (int64_t)floorl(Xd), Ai = (int64_t)floorl(X);
      u128 p = powmod44(2, (u128)(1458ULL * k) % ORD44); u128 N = mulmod44(512, (p + P44 - 1) % P44);
      printf("%llu %lld %lld %d %llu %llu %d %.6Le\n", (unsigned long long)k, (long long)A, (long long)Ai, top_bound(A), (unsigned long long)(N >> 64), (unsigned long long)N, cost44(N), fabsl(Xd - X)); }
    return 0; }
  pthread_t th[64]; for (int i = 0; i < nt; i++) pthread_create(&th[i], 0, run, 0); for (int i = 0; i < nt; i++) pthread_join(th[i], 0);
  printf("RANGE k %llu..%llu (a = 1458k, a <= %llu) killed %llu survivors %llu  top-window kills %llu  bottom window needed %llu  least lower bound %d (k %llu) max anchor drift %.3Le\n",
    (unsigned long long)gk0, (unsigned long long)gk1, (unsigned long long)(1458ULL * gk1), (unsigned long long)gkill, (unsigned long long)gsurv, (unsigned long long)gtop, (unsigned long long)gbot, gmin, (unsigned long long)gmink, gmaxdrift);
  printf("TOPHIST"); for (int j = 0; j < 40; j++) printf(" %llu", (unsigned long long)ghist[j]); printf("\n");
  return 0; }
