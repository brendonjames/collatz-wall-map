#ifndef FASTS3
#define FASTS3 1
#endif
#ifndef NORMALFORM
#define NORMALFORM 1
#endif
/* BUILD 578 COPY of wt54batchA_577 fastlift577.c = BUILD 577 COPY of floors54_c_549/scripts/fastlift549.c (verbatim apart from this line). BUILD 549 COPY of fastlift482.c with an EARLY EXIT digit sum (see s3_192_cap; EARLY=0 restores 482 exactly).
   Build 482 fast lift engine = Build 405 cold lift engine with (FASTS3=1) the base-3 digit sum replaced by s3_192_fast and
   (NORMALFORM=1) the running power kept in normal form (y <- montmul(y, g*R) = y*g), which removes one Montgomery multiply per lift.
   Build 405 header (unchanged semantics below):
   For each kept residue (b, c, n0 mod Mod), split n by n mod NewMod = lcm(Mod, o_L) (F = NewMod/Mod lifts) and add the
   modulus 3^L - 1 carry-drop floor: wt(K_c) + S3(rep of 2^n - K_c in [1, 3^L - 1]), K_c = 2^c mod 3^13.
   2^n mod 3^L-1 = 2^v * (2^(n-v) mod Mo), Mo the odd part, v = v2(3^L-1)  (n >= v always: n >= Mod).
   usage: fastlift482 L o_L Mod T infile outfile [minfile]     (infile lines: b c n0; minfile gets each input line's minimum joint bound)
   prints the histogram of per-residue minimum joint bounds and writes survivors (joint < T) as "j c n". */
#include <stdio.h>
#include <stdlib.h>
#include "fast482_copy.h"   /* byte-for-byte copy of 482's fast482.h */
#ifndef EARLY
#define EARLY 1
#endif
/* Build 549 EARLY EXIT.  s3_192_fast peels base-3^36 chunks off the LOW end; every chunk digit sum is >= 0, so the running sum is a lower
   bound for the full digit sum.  The joint bound is j = max(B, wk + S3(Y)) and a lift is a survivor iff j < T.  So the moment
   wk + (partial sum) >= T the lift is certainly not a survivor and the remaining chunks are skipped.  Survivors are therefore EXACT.
   The per-residue minimum is exact whenever it is < T; when the true minimum is >= T it is reported as T (a capped value). */
static int s3_192_cap(const u192 *a, int cap){
  uint64_t w2 = a->w[2], w1 = a->w[1], w0 = a->w[0]; int s = 0;
  while (w2 | w1 | w0){ uint64_t r = 0;
    if (w2) w2 = div128_64(0, w2, P36, &r);
    w1 = div128_64(r, w1, P36, &r);
    w0 = div128_64(r, w0, P36, &r);
    s += s3_chunk36(r); if (s >= cap) return cap; }
  return s; }
static u128 parse128(const char *s){ u128 x = 0; for (; *s; s++) x = x * 10 + (unsigned)(*s - '0'); return x; }
static void print128(FILE *f, u128 x){ char b[50]; int i = 49; b[i] = 0; if (!x) b[--i] = '0'; while (x){ b[--i] = '0' + (int)(x % 10); x /= 10; } fputs(b + i, f); }
static u128 gcd128(u128 a, u128 b){ while (b){ u128 t = a % b; a = b; b = t; } return a; }
int main(int argc, char **argv){
  int L = atoi(argv[1]); u128 oL = parse128(argv[2]), Mod = parse128(argv[3]); int T = atoi(argv[4]);
  s3_init(); s3_init_fast();
  /* M = 3^L - 1 as u192, odd part */
  u192 M = {{1, 0, 0}};
  for (int i = 0; i < L; i++){ u192 t; add192(&t, &M, &M); add192(&M, &t, &M); }
  u192 one = {{1, 0, 0}}; sub192(&M, &M, &one);
  int v = 0; u192 Mo = M; while (!(Mo.w[0] & 1)){ Mo.w[0] = (Mo.w[0] >> 1) | (Mo.w[1] << 63); Mo.w[1] = (Mo.w[1] >> 1) | (Mo.w[2] << 63); Mo.w[2] >>= 1; v++; }
  mont MT; mont_setup(&MT, &Mo);
  /* exact order check of 2 mod Mo is done in Python (P0); here only 2^oL == 1 */
  { u192 r, x; pow2_mont(&MT, &r, oL); from_mont(&MT, &x, &r); if (!(x.w[0] == 1 && !x.w[1] && !x.w[2])){ fprintf(stderr, "2^o_L != 1 mod Mo\n"); return 1; } }
  u128 NewMod = Mod / gcd128(Mod, oL) * oL; u128 F = NewMod / Mod;
  FILE *fi = fopen(argv[5], "r"); long cap = 1 << 20, n = 0; long *B = malloc(sizeof(long) * cap), *C = malloc(sizeof(long) * cap); u128 *N0 = malloc(sizeof(u128) * cap);
  char s1[64]; long bb, cc; while (fscanf(fi, "%ld %ld %63s", &bb, &cc, s1) == 3){ if (n == cap){ cap *= 2; B = realloc(B, sizeof(long) * cap); C = realloc(C, sizeof(long) * cap); N0 = realloc(N0, sizeof(u128) * cap); } B[n] = bb; C[n] = cc; N0[n] = parse128(s1); n++; } fclose(fi);
  FILE *fo = fopen(argv[6], "w"); long hist[400] = {0}; long nsurv = 0; int *MINS = calloc(n, sizeof(int));
  u192 stm; pow2_mont(&MT, &stm, Mod);
  #pragma omp parallel for schedule(dynamic, 1)
  for (long it = 0; it < n; it++){
    uint64_t P13 = 1594323, K = 1, base = 2; long e = C[it]; while (e){ if (e & 1) K = K * base % P13; base = base * base % P13; e >>= 1; }
    int wk = s3_64(K); u192 Ku = {{K, 0, 0}};
    u192 y; pow2_mont(&MT, &y, N0[it] + Mod - v);
#if NORMALFORM
    { u192 t; from_mont(&MT, &t, &y); y = t; }   /* keep y = 2^(n - v) mod Mo in NORMAL form; multiplying by the Montgomery form of g keeps it normal */
#endif
    int mn = 1 << 30; long ls = 0; u128 nn = N0[it] % NewMod;
    char *buf = NULL; size_t bl = 0; FILE *mem = open_memstream(&buf, &bl);
    for (u128 k = 0; k < F; k++){
      u192 x, r;
#if NORMALFORM
      x = y;
#else
      from_mont(&MT, &x, &y);
#endif
      /* r = 2^v x  (< M) */
      r = x; for (int i = 0; i < v; i++){ u192 t; add192(&t, &r, &r); r = t; }
      int s;
      if (cmp192(&r, &Ku) == 0) s = 2 * L;
      else { u192 Y; if (cmp192(&r, &Ku) > 0) sub192(&Y, &r, &Ku); else { u192 t; add192(&t, &r, &M); sub192(&Y, &t, &Ku); } s = EARLY ? s3_192_cap(&Y, T - wk > 0 ? T - wk : 0) : (FASTS3 ? s3_192_fast(&Y) : s3_192(&Y)); }
      int j = wk + s; if (B[it] > j) j = (int)B[it];
#if EARLY
      if (j > T) j = T;   /* capped report: with the early exit only values < T are exact */
#endif
      if (j < mn) mn = j;
      nn += Mod; if (nn >= NewMod) nn -= NewMod;
      if (j < T){ fprintf(mem, "%d %ld ", j, C[it]); print128(mem, nn); fputc('\n', mem); ls++; }
      montmul(&MT, &y, &y, &stm); }
    fclose(mem);
    #pragma omp critical
    { hist[mn < 400 ? mn : 399]++; nsurv += ls; fputs(buf, fo); MINS[it] = mn; }
    free(buf); }
  fclose(fo);
  if (argc > 7){ FILE *fm = fopen(argv[7], "w"); for (long i = 0; i < n; i++) fprintf(fm, "%d\n", MINS[i]); fclose(fm); }
  printf("L %d v2 %d lifts per residue ", L, v); print128(stdout, F); printf(" residues %ld cells ", n); print128(stdout, F * (u128)n);
  printf("\n per-residue min joint bound:"); for (int i = 0; i < 400; i++) if (hist[i]) printf(" %d:%ld", i, hist[i]);
  printf("\n survivors below %d: %ld   NewMod ", T, nsurv); print128(stdout, NewMod); printf("\n"); return 0; }
