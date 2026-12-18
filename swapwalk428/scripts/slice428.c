/* Build 428 E1: one (L, U) slice of the m x + 1 cycle equation.  Every word with U ones (bitmask, bit k = letter k),
   N = sum_j m^(U-j) 2^(k_j) (379's convention), r = N mod |D|, D = 2^L - m^U.  Sorts words by r and, for every pair of
   words in the same residue class (a collision), records the swap distance d = sum_j |k_j - k'_j| = sum_p |c(p) - c'(p)|
   (c(p) = number of ones at positions <= p).  Prints: n, |D|, occupancy histogram, sum of squared class sizes, and the
   collision-pair histogram by swap distance.   usage: slice428 L U m */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef struct { uint64_t r; uint32_t w; } item;
static int cmp(const void *a, const void *b) { const item *x = a, *y = b; return x->r < y->r ? -1 : x->r > y->r ? 1 : 0; }
int main(int argc, char **argv) {
    int L = atoi(argv[1]), U = atoi(argv[2]); long long m = atoll(argv[3]);
    __int128 mU = 1; for (int i = 0; i < U; i++) mU *= m; __int128 D = ((__int128)1 << L) - mU; uint64_t A = (uint64_t)(D < 0 ? -D : D);
    uint64_t n = 1; for (int i = 0; i < U; i++) n = n * (L - i) / (i + 1);
    item *it = malloc(sizeof(item) * n); uint64_t c = 0;
    uint32_t w = (1u << U) - 1, lim = 1u << L;
    while (w < lim) {
        __int128 N = 0; for (int k = 0; k < L; k++) if (w >> k & 1) N = N * m + ((__int128)1 << k);
        it[c].r = (uint64_t)(N % A); it[c].w = w; c++;
        uint32_t t = w | (w - 1); w = (t + 1) | (((~t & -~t) - 1) >> (__builtin_ctz(w) + 1));
    }
    qsort(it, c, sizeof(item), cmp);
    long long hist[64] = {0}; long long occ[64] = {0}; double s2 = 0; uint64_t distinct = 0, zero = 0;
    for (uint64_t i = 0; i < c; ) {
        uint64_t j = i; while (j < c && it[j].r == it[i].r) j++;
        uint64_t sz = j - i; distinct++; if (it[i].r == 0) zero = sz; s2 += (double)sz * sz; occ[sz < 63 ? sz : 63]++;
        for (uint64_t a = i; a < j; a++) for (uint64_t b = a + 1; b < j; b++) {
            int d = 0, ca = 0, cb = 0; for (int p = 0; p < L; p++) { ca += it[a].w >> p & 1; cb += it[b].w >> p & 1; d += ca > cb ? ca - cb : cb - ca; }
            hist[d < 63 ? d : 63]++; }
        i = j;
    }
    occ[0] = (long long)A - (long long)distinct;
    printf("L %d U %d m %lld words %llu D %llu residues_hit %llu words_on_zero %llu sumsq %.0f\n", L, U, m, (unsigned long long)c, (unsigned long long)A, (unsigned long long)distinct, (unsigned long long)zero, s2);
    printf("occupancy"); for (int k = 0; k < 16; k++) printf(" %lld", occ[k]); printf("\n");
    printf("collisions_by_distance"); for (int d = 0; d < 64; d++) printf(" %lld", hist[d]); printf("\n");
    return 0;
}
