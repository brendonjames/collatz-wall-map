/* relaytree410.c (Build 410): exact branch tree of the pinned B_{3,2} relay in y-coordinates,
   letters y = 3 mod 8 -> (9y+5)/8 and y = 7 mod 8 -> (9y+9)/8, to depth MMAX (<= 25).
   A depth-m branch w is the residue class y0 = r_w (mod 8^m), r_w < 8^m, and its image class y_m = R_w + 9^m t
   (lift law). Per depth it prints:
     tau      = min_w S2(r_w)                       (Build 400's carry tax tau_m*, reproduced)
     symY0    = min_w S2(r_w) + S2(R_w)             (two-time carry cost at t = 0, y-coordinates)
     symZ0    = min_w S2(r_w + 7) + S2(R_w + 7)     (same at t = 0 in the brief's z = y + 7 coordinates)
     mu12     = min over branches whose inner cost mu_w = min_t S2(t) + S2(R_w + 9^m t) is 1 or 2 of S2(r_w) + mu_w
                (mu_w = 1 iff R_w is a power of 2; mu_w = 2 iff S2(R_w) = 2 or oddpart(R_w) + 9^m is a power of 2; PROVED in build410.md)
     lb3      = min over the other branches of S2(r_w) + 3   (they have mu_w >= 3)
   and it lists branches with S2(r_w) <= tau + 2 (cap 400 per depth) for the t-search in e2_sym410.py.
   usage: rt MMAX > out */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
static int MMAX;
static u128 P8[40], P9[40];
static int tau[40], symY[40], symZ[40], mu12[40], lb3[40]; static long cnt[40], listed[40];
static FILE *LF;
static int pc(u128 x) { return __builtin_popcountll((unsigned long long)x) + __builtin_popcountll((unsigned long long)(x >> 64)); }
static int ispow2(u128 x) { return x && !(x & (x - 1)); }
static void hex(FILE *f, u128 x) { unsigned long long hi = x >> 64, lo = x; if (hi) fprintf(f, "%llx%016llx", hi, lo); else fprintf(f, "%llx", lo); }
static int *sr_store[40];
static void visit(int m, u128 r, u128 R) {
    int sr = pc(r), sR = pc(R);
    if (sr < tau[m]) { tau[m] = sr; cnt[m] = 0; }
    if (sr == tau[m]) cnt[m]++;
    if (sr + sR < symY[m]) symY[m] = sr + sR;
    int sz = pc(r + 7) + pc(R + 7); if (sz < symZ[m]) symZ[m] = sz;
    int mu = 99;
    if (ispow2(R)) mu = 1;
    else { u128 o = R; while (!(o & 1)) o >>= 1; if (sR == 2 || ispow2(o + P9[m])) mu = 2; }
    if (mu <= 2) { if (sr + mu < mu12[m]) mu12[m] = sr + mu; }
    else if (sr + 3 < lb3[m]) lb3[m] = sr + 3;
    if (m == MMAX) return;
    for (int c = 3; c <= 7; c += 4) {
        u128 j = (u128)((c - (int)(R & 7) + 16) & 7);
        u128 y = R + P9[m] * j;
        u128 Rn = (c == 3) ? (9 * y + 5) / 8 : (9 * y + 9) / 8;
        visit(m + 1, r + P8[m] * j, Rn);
    }
}
/* second pass: list low-weight branches */
static void visit2(int m, u128 r, u128 R) {
    if (m >= 1 && pc(r) <= tau[m] + 2 && listed[m] < 400) { fprintf(LF, "L %d ", m); hex(LF, r); fputc(' ', LF); hex(LF, R); fputc('\n', LF); listed[m]++; }
    if (m == MMAX) return;
    for (int c = 3; c <= 7; c += 4) {
        u128 j = (u128)((c - (int)(R & 7) + 16) & 7);
        u128 y = R + P9[m] * j;
        u128 Rn = (c == 3) ? (9 * y + 5) / 8 : (9 * y + 9) / 8;
        visit2(m + 1, r + P8[m] * j, Rn);
    }
}
int main(int argc, char **argv) {
    MMAX = atoi(argv[1]); LF = stdout;
    P8[0] = P9[0] = 1; for (int i = 1; i < 40; i++) { P8[i] = P8[i - 1] * 8; P9[i] = P9[i - 1] * 9; }
    for (int i = 0; i < 40; i++) { tau[i] = symY[i] = symZ[i] = mu12[i] = lb3[i] = 999; cnt[i] = 0; }
    for (int c = 3; c <= 7; c += 4) visit(1, (u128)c, (u128)((c == 3) ? 4 : 9));
    for (int m = 1; m <= MMAX; m++)
        printf("D m %d tau %d count %ld symY0 %d symZ0 %d mu12 %d lb3 %d\n", m, tau[m], cnt[m], symY[m], symZ[m], mu12[m], lb3[m]);
    fflush(stdout);
    for (int c = 3; c <= 7; c += 4) visit2(1, (u128)c, (u128)((c == 3) ? 4 : 9));
    return 0;
}
