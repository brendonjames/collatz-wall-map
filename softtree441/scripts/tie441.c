// Build 441 E2: tie-tube sweep. f(z) = (9z + d)/8, d = -z mod 8 centred in {-3..4}.
// escape(z0) = first t with f^t(z0+1) - f^t(z0) >= 8 (the 397 counter). Histogram + records + max over [Z0, Z1].
// usage: tie441 Z0 Z1 TMAX
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128;
static inline i128 dlet(i128 z){ long long r = (long long)(((-z) % 8 + 8) % 8); return r > 4 ? r - 8 : r; }
static inline i128 f(i128 z){ return (9*z + dlet(z)) / 8; }
int main(int argc, char **argv){
  long long Z0 = atoll(argv[1]), Z1 = atoll(argv[2]); int TMAX = atoi(argv[3]);
  long long *hist = calloc(TMAX + 2, sizeof(long long)); int best = -1; long long cap = 0;
  for (long long z0 = Z0; z0 <= Z1; z0++){
    i128 a = z0, b = z0 + 1; int t = 0;
    while (b - a <= 7 && t < TMAX){ a = f(a); b = f(b); t++; }
    if (t >= TMAX) cap++;
    hist[t]++;
    if (t > best){ best = t; printf("record %lld %d\n", z0, t); fflush(stdout); }
  }
  for (int t = 0; t <= TMAX; t++) if (hist[t]) printf("hist %d %lld\n", t, hist[t]);
  printf("max %d capped %lld\n", best, cap);
  return 0;
}
