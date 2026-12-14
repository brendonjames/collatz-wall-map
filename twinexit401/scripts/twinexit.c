/* Build 401 E1: exact TWIN98 exit-time census.
   TWIN98: z -> (9z + d)/8, d in {-3..4}, d = -9z mod 8 (unique).  Pinned letters: z = 2 mod 8 (d = -2), z = 6 mod 8 (d = +2).
   For every z0 in [lo, hi) with z0 = 2, 6 mod 8: tau_exit(z0) = min{t >= 0 : z_t mod 8 not in {2, 6}} (>= 1 here).
   Cross-check: the B32 relay of y0 = z0 - 7 (y = 3 mod 8 -> (9y+5)/8, y = 7 -> (9y+9)/8) runs exactly tau_exit steps (checked on every seed).
   Output: histogram of tau_exit, the top champions, counts.  unsigned __int128, overflow-guarded (z < 2^120).
   usage: twinexit lo hi topk */
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128;
static int twin_d(i128 z) { int r = (int)(((z % 8) + 8) % 8); int d = (-9 * r) % 8; d = ((d % 8) + 8) % 8; if (d > 4) d -= 8; return d; }
int main(int argc, char **argv) {
    long long lo = atoll(argv[1]), hi = atoll(argv[2]); int topk = atoi(argv[3]);
    long long hist[256] = {0}; long long n = 0, bad = 0;
    long long *cz = calloc(topk, sizeof(long long)); int *ct = calloc(topk, sizeof(int));
    i128 LIM = ((i128)1) << 120;
    for (long long z0 = lo; z0 < hi; z0++) {
        int r = (int)(z0 % 8); if (r != 2 && r != 6) continue;
        n++;
        i128 z = z0; int t = 0;
        while (1) {
            int rr = (int)(z % 8);
            if (rr != 2 && rr != 6) break;
            int d = twin_d(z);
            if ((rr == 2 && d != -2) || (rr == 6 && d != 2)) { bad++; break; }
            z = (9 * z + d) / 8; t++;
            if (z > LIM) { fprintf(stderr, "overflow z0=%lld\n", z0); return 1; }
        }
        /* relay cross-check in y = z - 7 */
        i128 y = z0 - 7; int s = 0;
        while (1) {
            int ry = (int)(((y % 8) + 8) % 8);
            if (ry == 3) y = (9 * y + 5) / 8; else if (ry == 7) y = (9 * y + 9) / 8; else break;
            s++;
        }
        if (s != t) bad++;
        hist[t < 255 ? t : 255]++;
        /* top-k by t (ties: smallest z0 kept) */
        if (t > ct[topk - 1]) {
            int i = topk - 1;
            while (i > 0 && ct[i - 1] < t) { ct[i] = ct[i - 1]; cz[i] = cz[i - 1]; i--; }
            ct[i] = t; cz[i] = z0;
        }
    }
    printf("range [%lld, %lld): seeds %lld (z0 = 2, 6 mod 8); relay/twin disagreements %lld\n", lo, hi, n, bad);
    printf("hist");
    for (int t = 0; t < 256; t++) if (hist[t]) printf(" %d:%lld", t, hist[t]);
    printf("\ntop");
    for (int i = 0; i < topk; i++) printf(" %lld:%d", cz[i], ct[i]);
    printf("\n");
    return 0;
}
