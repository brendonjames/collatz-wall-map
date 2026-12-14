/* Build 371 COLD lift (from scratch, no shared code with the hot Python lifts).
   Input: lines "cell c C t T Bw W ..." from cold371 (every L = 72 cell with weight bound <= 46).  For each cell, n0 = c + o72 + g t.
   Stage 1: n = n0 + o72 j, j = 0..24927 (all residues mod lcm(o72, o48, o54)); joint1 = wt(K) + max(S_18, S_24, S_36, S_72 (fixed), S_48(n), S_54(n)).
   Stage 2 (joint1 < 48): n' = n + MOD1 k, k = 1..22607 (all residues mod lcm(MOD1, o78)); joint2 = max(joint1, wt(K) + S_78(n')).
   S_L(n) = S3(rep_L(2^n - K)), rep in [1, 3^L - 1].  Prints the floor and the count of cells left at each value below 48.                 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef unsigned __int128 u128;
static uint8_t T9[19683];
static inline int s3_64(uint64_t x) { int s = 0; while (x) { s += T9[x % 19683]; x /= 19683; } return s; }
static u128 P36;
static inline int s3(u128 v) { int s = 0; while (v >> 64) { s += s3_64((uint64_t)(v % P36)); v /= P36; } return s + s3_64((uint64_t)v); }   /* v < 3^78 can exceed 2^64 after one split: loop */
static inline u128 addm(u128 a, u128 b, u128 M) { u128 r = a + b; if (r >= M) r -= M; return r; }
static inline u128 mulm(u128 a, u128 b, u128 M) { u128 r = 0; for (int i = 127; i >= 0; i--) { r = addm(r, r, M); if ((b >> i) & 1) r = addm(r, a, M); } return r; }
static u128 powm(uint64_t e, u128 M) { u128 r = 1 % M, b = 2 % M; while (e) { if (e & 1) r = mulm(r, b, M); b = mulm(b, b, M); e >>= 1; } return r; }
static u128 powm128(u128 base, uint64_t e, u128 M) { u128 r = 1 % M, b = base; while (e) { if (e & 1) r = mulm(r, b, M); b = mulm(b, b, M); e >>= 1; } return r; }
static u128 p3(int L) { u128 v = 1; for (int i = 0; i < L; i++) v *= 3; return v; }
static inline int SL(u128 X, u128 K, u128 M, int L) { u128 Y = (X >= K % M) ? X - K % M : X + M - K % M; return Y == 0 ? 2 * L : s3(Y); }
int main(int argc, char **argv) {
    for (int i = 0; i < 19683; i++) { int x = i, s = 0; while (x) { s += x % 3; x /= 3; } T9[i] = s; }
    P36 = p3(36);
    const uint64_t o72 = 70607251260ULL, o48 = 51840, o54 = 53003160, o78 = 27032094180ULL, g = 1062882;
    const uint64_t MOD1 = 1760097559409280ULL;   /* lcm(o72, o48, o54), checked below */
    { uint64_t a = o72, b; uint64_t l = o72; uint64_t xs[2] = {o48, o54};
      for (int i = 0; i < 2; i++) { a = l; b = xs[i]; while (b) { uint64_t t = a % b; a = b; b = t; } l = l / a * xs[i]; }
      if (l != MOD1) { fprintf(stderr, "lcm mismatch %llu\n", (unsigned long long)l); return 1; } }
    int NJ = (int)(MOD1 / o72), NK = 22607;
    u128 M18 = p3(18) - 1, M24 = p3(24) - 1, M36 = p3(36) - 1, M48 = p3(48) - 1, M54 = p3(54) - 1, M72 = p3(72) - 1, M78 = p3(78) - 1;
    int c[4096], t[4096], n = 0; char line[256];
    FILE *f = fopen(argv[1], "r");
    while (fgets(line, sizeof line, f)) { int cc, bw; long tt; if (sscanf(line, "cell c %d t %ld Bw %d", &cc, &tt, &bw) == 3 && bw <= 46) { c[n] = cc; t[n] = (int)tt; n++; } }
    long cnt1[200] = {0}, cnt2[200] = {0}; int floor2 = 1000;
    #pragma omp parallel for schedule(dynamic, 1)
    for (int i = 0; i < n; i++) {
        uint64_t n0 = (uint64_t)c[i] + o72 + g * (uint64_t)t[i];
        u128 K = 1; for (int k = 0; k < c[i]; k++) K = K * 2 % p3(13);
        int wk = 0; { u128 x = K; while (x) { wk += (int)(x % 3); x /= 3; } }
        int fixed = SL(powm(n0, M18), K, M18, 18); int s;
        s = SL(powm(n0, M24), K, M24, 24); if (s > fixed) fixed = s;
        s = SL(powm(n0, M36), K, M36, 36); if (s > fixed) fixed = s;
        s = SL(powm(n0, M72), K, M72, 72); if (s > fixed) fixed = s;
        u128 X48 = powm(n0, M48), X54 = powm(n0, M54), st48 = powm(o72, M48), st54 = powm(o72, M54);
        u128 st78 = powm(MOD1, M78);
        long l1[200] = {0}, l2[200] = {0}; int f2 = 1000;
        for (int j = 0; j < NJ; j++) {
            uint64_t nj = n0 + o72 * (uint64_t)j;
            int a = SL(X48, K, M48, 48), b = SL(X54, K, M54, 54), j1 = fixed;
            if (a > j1) j1 = a; if (b > j1) j1 = b; j1 += wk; l1[j1]++;
            if (j1 < 48) {
                u128 X78 = mulm(powm(nj, M78), st78, M78);
                for (int k = 0; k < NK; k++) {
                    int j2 = wk + SL(X78, K, M78, 78); if (j2 < j1) j2 = j1;
                    if (j2 < f2) f2 = j2; if (j2 < 48) l2[j2]++;
                    X78 = mulm(X78, st78, M78);
                }
            } else if (j1 < f2) f2 = j1;
            X48 = mulm(X48, st48, M48); X54 = mulm(X54, st54, M54);
        }
        #pragma omp critical
        { for (int k = 0; k < 200; k++) { cnt1[k] += l1[k]; cnt2[k] += l2[k]; } if (f2 < floor2) floor2 = f2; }
    }
    printf("cells %d, stage-1 lifts each %d, stage-2 lifts %d\nstage-1 joint histogram:", n, NJ, NK);
    for (int k = 0; k < 200; k++) if (cnt1[k]) printf(" %d:%ld", k, cnt1[k]);
    printf("\nstage-2 cells left below 48:"); for (int k = 0; k < 48; k++) if (cnt2[k]) printf(" %d:%ld", k, cnt2[k]);
    printf("\nCOLD FLOOR after lifts (cells with L = 72 bound >= 48 untouched): %d\n", floor2 < 48 ? floor2 : 48);
    return 0;
}
