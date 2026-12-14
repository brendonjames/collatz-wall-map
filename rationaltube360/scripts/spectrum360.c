/* Build 360 P0.2: exact S_open(r), S_closed(r) by the class-tree walk of Build 334 (same rules as spectrum334.py), in C.
   A class at step t carries its branches (k, A, B) with D = 2^(t+1); child c adds c*3^t to k; closed rule: a point branch
   ((3k-1)/2, D, D) is born when eps = 1 and A = 0; an interval branch survives iff A' < B' (open) or A' <= B' (closed).
   k is unsigned __int128 (k < 3^r * 2, fine for r <= 70); A, B < 2^(r+2).  usage: spectrum360 RMAX  (prints both counts) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define MB 16
typedef struct { u128 k; uint64_t A, B; } br_t;
static int RMAX;
static u128 P3[80];
static unsigned long long CNT[2][64][80];
static void walk(int closed, int tid, int t, const br_t *b, int nb) {
    CNT[closed][tid][t]++;
    if (t == RMAX) return;
    uint64_t D = 1ULL << (t + 1);
    for (int c = 0; c < 2; c++) {
        br_t nbuf[MB]; int n = 0;
        for (int i = 0; i < nb; i++) {
            u128 k = b[i].k + (c ? P3[t] : 0); int eps = (int)(k & 1);
            if (closed && eps == 1 && b[i].A == 0) { if (n >= MB) { fprintf(stderr, "MB\n"); exit(1); } nbuf[n].k = (3 * k - 1) / 2; nbuf[n].A = D; nbuf[n].B = D; n++; }
            int64_t A2 = 3 * (int64_t)b[i].A - eps * (int64_t)D; if (A2 < 0) A2 = 0;
            int64_t B2 = 3 * (int64_t)b[i].B - eps * (int64_t)D; if (B2 > (int64_t)D) B2 = D;
            if (closed ? (A2 <= B2) : (A2 < B2)) { if (n >= MB) { fprintf(stderr, "MB\n"); exit(1); } nbuf[n].k = (3 * k + eps) / 2; nbuf[n].A = A2; nbuf[n].B = B2; n++; }
        }
        if (n) walk(closed, tid, t + 1, nbuf, n);
    }
}
/* frontier for parallelism: collect classes at depth F */
typedef struct { int t, nb; br_t b[MB]; } fr_t;
static fr_t *FR; static long nfr, cap;
static void collect(int closed, int F, int t, const br_t *b, int nb) {
    if (t == F) { if (nfr == cap) { cap = cap ? 2 * cap : 1024; FR = realloc(FR, cap * sizeof(fr_t)); } FR[nfr].t = t; FR[nfr].nb = nb; for (int i = 0; i < nb; i++) FR[nfr].b[i] = b[i]; nfr++; return; }
    CNT[closed][0][t]++;
    uint64_t D = 1ULL << (t + 1);
    for (int c = 0; c < 2; c++) {
        br_t nbuf[MB]; int n = 0;
        for (int i = 0; i < nb; i++) {
            u128 k = b[i].k + (c ? P3[t] : 0); int eps = (int)(k & 1);
            if (closed && eps == 1 && b[i].A == 0) { nbuf[n].k = (3 * k - 1) / 2; nbuf[n].A = D; nbuf[n].B = D; n++; }
            int64_t A2 = 3 * (int64_t)b[i].A - eps * (int64_t)D; if (A2 < 0) A2 = 0;
            int64_t B2 = 3 * (int64_t)b[i].B - eps * (int64_t)D; if (B2 > (int64_t)D) B2 = D;
            if (closed ? (A2 <= B2) : (A2 < B2)) { nbuf[n].k = (3 * k + eps) / 2; nbuf[n].A = A2; nbuf[n].B = B2; n++; }
        }
        if (n) collect(closed, F, t + 1, nbuf, n);
    }
}
int main(int argc, char **argv) {
    RMAX = atoi(argv[1]); if (RMAX > 60) { fprintf(stderr, "RMAX <= 60 (A, B in int64)\n"); return 1; }
    P3[0] = 1; for (int i = 1; i < 80; i++) P3[i] = P3[i - 1] * 3;
    for (int closed = 0; closed < 2; closed++) {
        br_t root = {0, 0, 1}; nfr = 0; int F = RMAX < 16 ? RMAX : 16;
        collect(closed, F, 0, &root, 1);
        #pragma omp parallel for schedule(dynamic, 1)
        for (long i = 0; i < nfr; i++) walk(closed, omp_get_thread_num(), FR[i].t, FR[i].b, FR[i].nb);
    }
    printf("# r S_open S_closed\n");
    for (int r = 0; r <= RMAX; r++) { unsigned long long s[2] = {0, 0}; for (int c = 0; c < 2; c++) for (int t = 0; t < 64; t++) s[c] += CNT[c][t][r]; printf("S %d %llu %llu\n", r, s[0], s[1]); }
    return 0;
}
