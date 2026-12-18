/* Build 482: Build 405 cold arithmetic (copied unchanged): 3-limb (192-bit) Montgomery arithmetic modulo the odd part Mo of 3^L - 1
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

/* ---- Build 482 fast base-3 digit sum ----
   A 192-bit Y < 3^120 is cut into base-3^36 chunks by schoolbook division with the hardware 128/64 divide (quotient always fits),
   then each chunk (< 3^36 < 2^58) is cut into three 3^12 pieces by constant division (the compiler turns these into multiplies)
   and summed with a 531441-entry byte table. */
static unsigned char TB12[531441];
static const uint64_t P12 = 531441ULL, P36 = 150094635296999121ULL;   /* 3^12, 3^36 */
static void s3_init_fast(void){ for (int r = 0; r < 531441; r++){ int s = 0, x = r; while (x){ s += x % 3; x /= 3; } TB12[r] = (unsigned char)s; } }
static inline uint64_t div128_64(uint64_t hi, uint64_t lo, uint64_t d, uint64_t *rem){ uint64_t q, r;
  __asm__("divq %4" : "=a"(q), "=d"(r) : "a"(lo), "d"(hi), "rm"(d)); *rem = r; return q; }
static inline int s3_chunk36(uint64_t x){ uint64_t a = x % P12, y = x / P12, b = y % P12, c = y / P12; return TB12[a] + TB12[b] + TB12[c]; }
static int s3_192_fast(const u192 *a){
  uint64_t w2 = a->w[2], w1 = a->w[1], w0 = a->w[0]; int s = 0;
  while (w2 | w1 | w0){ uint64_t r = 0;
    if (w2) w2 = div128_64(0, w2, P36, &r);
    w1 = div128_64(r, w1, P36, &r);
    w0 = div128_64(r, w0, P36, &r);
    s += s3_chunk36(r); }
  return s; }
