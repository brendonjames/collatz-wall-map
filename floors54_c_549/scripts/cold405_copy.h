/* Build 405 cold arithmetic, written from scratch: 3-limb (192-bit) Montgomery arithmetic modulo the odd part Mo of 3^L - 1
   (L <= 120, 3^120 < 2^191), and a base-3 digit sum of any 192-bit number by repeated limb division by 3^40 (< 2^64). */
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
typedef struct { uint64_t w[3]; } u192;
static int cmp192(const u192 *a, const u192 *b){ for (int i = 2; i >= 0; i--){ if (a->w[i] != b->w[i]) return a->w[i] < b->w[i] ? -1 : 1; } return 0; }
static int iszero192(const u192 *a){ return !(a->w[0] | a->w[1] | a->w[2]); }
static uint64_t sub192(u192 *r, const u192 *a, const u192 *b){ uint64_t br = 0;
  for (int i = 0; i < 3; i++){ u128 t = (u128)a->w[i] - b->w[i] - br; r->w[i] = (uint64_t)t; br = (t >> 64) ? 1 : 0; } return br; }
static uint64_t add192(u192 *r, const u192 *a, const u192 *b){ u128 c = 0;
  for (int i = 0; i < 3; i++){ c += (u128)a->w[i] + b->w[i]; r->w[i] = (uint64_t)c; c >>= 64; } return (uint64_t)c; }
typedef struct { u192 m; uint64_t ninv; u192 r2; u192 one_m; } mont;
/* r = a*b*2^-192 mod m (CIOS) */
static void montmul(const mont *M, u192 *r, const u192 *a, const u192 *b){
  uint64_t t[5] = {0, 0, 0, 0, 0};
  for (int i = 0; i < 3; i++){
    u128 c = 0;
    for (int j = 0; j < 3; j++){ c += (u128)a->w[j] * b->w[i] + t[j]; t[j] = (uint64_t)c; c >>= 64; }
    c += t[3]; t[3] = (uint64_t)c; t[4] = (uint64_t)(c >> 64);
    uint64_t q = t[0] * M->ninv; c = (u128)q * M->m.w[0] + t[0]; c >>= 64;
    for (int j = 1; j < 3; j++){ c += (u128)q * M->m.w[j] + t[j]; t[j - 1] = (uint64_t)c; c >>= 64; }
    c += t[3]; t[2] = (uint64_t)c; c >>= 64; t[3] = t[4] + (uint64_t)c; }
  u192 res = {{t[0], t[1], t[2]}};
  if (t[3] || cmp192(&res, &M->m) >= 0){ u192 x; sub192(&x, &res, &M->m); res = x; }
  *r = res; }
/* x mod m for x < 2^192, by shift-subtract (setup only) */
static void mod192(u192 *x, const u192 *m){
  /* binary long division */
  u192 r = {{0, 0, 0}};
  for (int bit = 191; bit >= 0; bit--){
    uint64_t top = r.w[2] >> 63;
    r.w[2] = (r.w[2] << 1) | (r.w[1] >> 63); r.w[1] = (r.w[1] << 1) | (r.w[0] >> 63); r.w[0] = (r.w[0] << 1) | ((x->w[bit / 64] >> (bit % 64)) & 1);
    if (top || cmp192(&r, m) >= 0){ u192 t; sub192(&t, &r, m); r = t; } }
  *x = r; }
static void mont_setup(mont *M, const u192 *m){
  M->m = *m; uint64_t inv = 1; for (int i = 0; i < 7; i++) inv *= 2 - m->w[0] * inv; M->ninv = (uint64_t)0 - inv;
  /* 2^192 mod m and 2^384 mod m by doubling */
  u192 x = {{1, 0, 0}}; for (int i = 0; i < 192; i++){ uint64_t c = add192(&x, &x, &x); if (c || cmp192(&x, m) >= 0){ u192 t; sub192(&t, &x, m); x = t; } }
  M->one_m = x; u192 y = x; for (int i = 0; i < 192; i++){ uint64_t c = add192(&y, &y, &y); if (c || cmp192(&y, m) >= 0){ u192 t; sub192(&t, &y, m); y = t; } }
  M->r2 = y; }
static void to_mont(const mont *M, u192 *r, const u192 *a){ montmul(M, r, a, &M->r2); }
static void from_mont(const mont *M, u192 *r, const u192 *a){ u192 one = {{1, 0, 0}}; montmul(M, r, a, &one); }
/* 2^e mod m (Montgomery form result), e < 2^128 */
static void pow2_mont(const mont *M, u192 *r, u128 e){
  u192 base = {{2, 0, 0}}, b, acc = M->one_m; to_mont(M, &b, &base);
  while (e){ if (e & 1) montmul(M, &acc, &acc, &b); montmul(M, &b, &b, &b); e >>= 1; } *r = acc; }
/* digit sum base 3 */
static unsigned char TB10[59049];
static void s3_init(void){ for (int r = 0; r < 59049; r++){ int s = 0, x = r; while (x){ s += x % 3; x /= 3; } TB10[r] = s; } }
static const uint64_t P40 = 12157665459056928801ULL; /* 3^40 */
static int s3_64(uint64_t x){ int s = 0; while (x){ s += TB10[x % 59049]; x /= 59049; } return s; }
static int s3_192(const u192 *a){
  u192 x = *a; int s = 0;
  while (!iszero192(&x)){ u128 rem = 0;
    for (int i = 2; i >= 0; i--){ u128 cur = (rem << 64) | x.w[i]; x.w[i] = (uint64_t)(cur / P40); rem = cur % P40; }
    s += s3_64((uint64_t)rem); }
  return s; }
