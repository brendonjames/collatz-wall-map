/* Build 344 E2: exact-boundary coin-model cone DP.
   States (Kb, U, w): consumed bits, 3-adic count, weight.  The cone test Kb <= FL[U] = floor(U log2 3) is EXACT (integer table, bitlength of 3^U).
   Only the 2-adic carries are replaced by coins: a letter reading an s-bit block adds k one-bits with probability C(s,k)/2^s.
   machine B32: H (s=1, dU=0), S (s=2, dU=1), L and L' (s=3, dU=2 each).   machine C3 (3x+1 / T map): D (s=1, dU=0), U (s=1, dU=1).
   Output: N(w) = expected number of cone nodes of weight w (root counted), w = 0..W, and the cumulative N(<=K).
   usage: conedp344 B32|C3 W KBMAX PRUNE      (PRUNE: drop a state whose value is below PRUNE * (largest state of the same weight in its layer)) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef long double LD;
static int *FL; static int UMAX;
int main(int argc, char **argv){
    int mach = strcmp(argv[1], "B32") ? 1 : 0; int W = atoi(argv[2]), KB = atoi(argv[3]); LD prune = strtold(argv[4], 0);
    int nl; int SH[4], DU[4]; LD P[4][4] = {{0}};
    if (mach == 0) { nl = 3; SH[0]=1; DU[0]=0; P[0][0]=.5L; P[0][1]=.5L;
                     SH[1]=2; DU[1]=1; P[1][0]=.25L; P[1][1]=.5L; P[1][2]=.25L;
                     SH[2]=3; DU[2]=2; P[2][0]=.25L; P[2][1]=.75L; P[2][2]=.75L; P[2][3]=.25L; }   /* L and L' merged: 2 * C(3,k)/8 */
    else { nl = 2; SH[0]=1; DU[0]=0; P[0][0]=.5L; P[0][1]=.5L; SH[1]=1; DU[1]=1; P[1][0]=.5L; P[1][1]=.5L; }
    UMAX = KB + 8; FL = malloc(sizeof(int) * (UMAX + 1));
    /* FL[U] = bitlength(3^U) - 1, exact via a big-integer power table (base 2^32 limbs) */
    { int nlimb = UMAX / 20 + 4; unsigned int *p = calloc(nlimb, 4); p[0] = 1; int len = 1;
      for (int u = 0; u <= UMAX; u++){
          int top = len - 1; while (top > 0 && !p[top]) top--; FL[u] = 32 * top + 31 - __builtin_clz(p[top]);
          unsigned long long c = 0; for (int i = 0; i < len; i++){ c += (unsigned long long)p[i] * 3; p[i] = (unsigned)c; c >>= 32; } if (c) p[len++] = (unsigned)c; } }
    /* layers: ring of 4 by Kb; each layer indexed by U in [0, UMAX] lazily: store as array over U of pointer to w-array */
    int R = 4; LD **lay[4]; for (int r = 0; r < R; r++){ lay[r] = calloc(UMAX + 1, sizeof(LD*)); }
    LD *N = calloc(W + 1, sizeof(LD)); LD dropped = 0; long states = 0;
    lay[0][0] = calloc(W + 1, sizeof(LD)); lay[0][0][0] = 1;
    LD tailmass = 0;
    for (int kb = 0; kb <= KB; kb++){
        LD **L = lay[kb % R]; static LD *mx = 0; if (!mx) mx = calloc(W + 1, sizeof(LD)); for (int w = 0; w <= W; w++) mx[w] = 0;
        for (int u = 0; u <= UMAX; u++) if (L[u]) for (int w = 0; w <= W; w++) if (L[u][w] > mx[w]) mx[w] = L[u][w];
        for (int u = 0; u <= UMAX; u++){
            if (!L[u]) continue; LD *a = L[u];
            for (int w = 0; w <= W; w++){
                if (a[w] == 0) continue;
                if (a[w] < prune * mx[w]) { dropped += a[w]; continue; }
                N[w] += a[w]; states++;
                if (kb == KB) { tailmass += a[w]; continue; }
                for (int l = 0; l < nl; l++){
                    int k2 = kb + SH[l], u2 = u + DU[l]; if (k2 > KB || u2 > UMAX) continue;
                    if (k2 > FL[u2]) continue;                       /* exact cone test */
                    LD **L2 = lay[k2 % R]; if (!L2[u2]) L2[u2] = calloc(W + 1, sizeof(LD));
                    for (int k = 0; k <= SH[l] && w + k <= W; k++) if (P[l][k] > 0) L2[u2][w + k] += a[w] * P[l][k];
                }
            }
            free(L[u]); L[u] = 0;
        }
    }
    LD cum = 0, prev = 0;
    printf("# conedp344 %s W %d KBMAX %d prune %Lg  states %ld  pruned mass %Lg  mass at the KBMAX layer %Lg\n", argv[1], W, KB, prune, states, dropped, tailmass);
    for (int w = 0; w <= W; w++){ prev = cum; cum += N[w]; printf("N %d %.18Le %.18Le %.12Lf\n", w, N[w], cum, w ? cum / prev : 0.0L); }
    return 0; }
