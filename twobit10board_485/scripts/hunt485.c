/* Build 485 P0: deeper board primes for the weight-10 state period L = 124,416 = 2^9 * 3^5.
   Want odd primes p < PMAX with 2^10 | ord_p(3) (so p = 1 mod 1024) and ord_p(2) | N, N = 2^9 3^6 * f, f in {1, 5, 17, 85}.
   Scan p = 1 + 1024 k; keep p with 2^(2^9 3^6 85) = 1 mod p (one modexp), then Miller-Rabin (deterministic bases for p < 3.3e24),
   then report ord_p(2) (by stripping prime factors of N), ord_p(3) and its 2-part, and the t-period ord_p(3)/gcd(ord_p(3), 124416).
   usage: hunt485 PMAX nthreads */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <pthread.h>
typedef unsigned __int128 u128;
static inline uint64_t mulm(uint64_t a, uint64_t b, uint64_t m){ return (uint64_t)((u128)a * b % m); }
static uint64_t powm(uint64_t b, uint64_t e, uint64_t m){ uint64_t r = 1 % m; b %= m; while (e){ if (e & 1) r = mulm(r, b, m); b = mulm(b, b, m); e >>= 1; } return r; }
static int isprime(uint64_t n){ if (n < 2) return 0; static const uint64_t B[] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
  for (int i = 0; i < 12; i++){ if (n % B[i] == 0) return n == B[i]; }
  uint64_t d = n - 1; int s = 0; while (!(d & 1)){ d >>= 1; s++; }
  for (int i = 0; i < 12; i++){ uint64_t x = powm(B[i], d, n); if (x == 1 || x == n - 1) continue; int ok = 0;
    for (int r = 1; r < s; r++){ x = mulm(x, x, n); if (x == n - 1){ ok = 1; break; } } if (!ok) return 0; } return 1; }
static const uint64_t NBIG = 512ULL * 729 * 85;   /* 2^9 3^6 5 17 */
static uint64_t ordm(uint64_t g, uint64_t p, uint64_t mult){ /* order of g mod p given g^mult = 1, mult's primes in {2,3,5,17} or full p-1 */
  uint64_t o = mult; uint64_t pr[64]; int np = 0; uint64_t x = mult;
  for (uint64_t q = 2; q * q <= x; q++) if (x % q == 0){ pr[np++] = q; while (x % q == 0) x /= q; } if (x > 1) pr[np++] = x;
  for (int i = 0; i < np; i++) while (o % pr[i] == 0 && powm(g, o / pr[i], p) == 1) o /= pr[i];
  return o; }
static uint64_t gcdu(uint64_t a, uint64_t b){ while (b){ uint64_t t = a % b; a = b; b = t; } return a; }
typedef struct { uint64_t k0, k1; } job;
static pthread_mutex_t mx = PTHREAD_MUTEX_INITIALIZER;
static void *run(void *v){ job *J = v;
  for (uint64_t k = J->k0; k < J->k1; k++){ uint64_t p = 1 + 1024 * k; if (powm(2, NBIG, p) != 1) continue; if (!isprime(p)) continue;
    uint64_t o2 = ordm(2, p, NBIG), o3 = ordm(3, p, p - 1); int v2 = 0; uint64_t t = o3; while (!(t & 1)){ t >>= 1; v2++; }
    pthread_mutex_lock(&mx); printf("p %lu ord2 %lu ord3 %lu v2(ord3) %d tperiod %lu %s\n", p, o2, o3, v2, o3 / gcdu(o3, 124416), v2 >= 10 ? "DEEP" : "shallow"); fflush(stdout); pthread_mutex_unlock(&mx); }
  return 0; }
int main(int argc, char **argv){ uint64_t PMAX = strtoull(argv[1], 0, 10); int nt = atoi(argv[2]); uint64_t K = PMAX / 1024; pthread_t th[64]; job J[64];
  for (int i = 0; i < nt; i++){ J[i].k0 = 1 + K * i / nt; J[i].k1 = 1 + K * (i + 1) / nt; pthread_create(&th[i], 0, run, &J[i]); }
  for (int i = 0; i < nt; i++) pthread_join(th[i], 0); fprintf(stderr, "scanned p = 1 mod 1024 below %lu\n", PMAX); return 0; }
