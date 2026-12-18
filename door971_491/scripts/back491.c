// Build 491 E1: backward walk of the 3x+1 tree from the door 341, keeping ONLY branches whose rest drift
// (sum of log(1 + 1/(3x)) over every odd value x on the path except 341 itself) stays below the budget REST
// that the (971, 1539) landing leaves after paying the 341 fee.  Drift only grows going backward, so pruning is exact.
// Nodes above the ceiling X are not visited.  usage: back491 X REST [maxnodes]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef struct { uint64_t x; long double r; int depth; } node;
int main(int argc, char **argv){
  uint64_t X = strtoull(argv[1], 0, 10); long double REST = strtold(argv[2], 0);
  unsigned long long MAXN = argc > 3 ? strtoull(argv[3], 0, 10) : ~0ULL;
  size_t cap = 1 << 20, sp = 0; node *st = malloc(cap * sizeof(node));
  st[sp++] = (node){341, 0.0L, 0};
  uint64_t cnt = 0, leaves = 0; int maxdepth = 0; uint64_t band[70] = {0}; long double bandmin[70];
  for (int i = 0; i < 70; i++) bandmin[i] = 1;
  static uint64_t small[200000]; static long double smallr[200000]; int ns = 0; 
  uint64_t deptc[64] = {0};
  while (sp){
    node n = st[--sp]; cnt++;
    if (cnt > MAXN) { printf("NODE CAP HIT\n"); break; }
    if (n.depth > maxdepth) maxdepth = n.depth;
    if (n.depth < 64) deptc[n.depth]++;
    if (n.x != 341){
      int b = 63 - __builtin_clzll(n.x); band[b]++; if (n.r < bandmin[b]) bandmin[b] = n.r;
      if (ns < 200000 && n.x < 100000000ULL){ small[ns] = n.x; smallr[ns++] = n.r; }
    }
    if (n.x % 3 == 0){ leaves++; continue; }
    for (int j = 1; j < 128; j++){
      u128 t = ((u128)n.x << j) - 1;
      if (t / 3 > X) break;
      if (t % 3) continue;
      uint64_t p = (uint64_t)(t / 3);
      long double r = n.r + log1pl(1.0L / (3.0L * p));
      if (r >= REST) continue;                 // exact prune: every ancestor pays more
      if (sp == cap){ cap *= 2; st = realloc(st, cap * sizeof(node)); }
      st[sp++] = (node){p, r, n.depth + 1};
    }
  }
  printf("X %llu REST %.10Le eligible_nodes %llu (341 itself included) leaves %llu max_depth %d\n",
    (unsigned long long)X, REST, (unsigned long long)cnt, (unsigned long long)leaves, maxdepth);
  printf("band b: eligible odd x in [2^b, 2^(b+1)), density among odd integers there, min rest drift\n");
  for (int b = 0; b < 64; b++) if (band[b]) printf("band %d count %llu density %.4Le minrest %.6Le\n", b, (unsigned long long)band[b], (long double)band[b] / (long double)(1ULL << (b - 1)), bandmin[b]);
  printf("depth profile:"); for (int d = 0; d <= maxdepth && d < 64; d++) printf(" %llu", (unsigned long long)deptc[d]); printf("\n");
  // smallest eligible nodes below 1e8
  for (int i = 0; i < ns && i < 20; i++) for (int k = i + 1; k < ns; k++) if (small[k] < small[i]){ uint64_t t = small[i]; small[i] = small[k]; small[k] = t; long double u = smallr[i]; smallr[i] = smallr[k]; smallr[k] = u; }
  printf("eligible nodes below 1e8: %d; the 20 smallest:", ns); for (int i = 0; i < ns && i < 20; i++) printf(" %llu(%.4Le)", (unsigned long long)small[i], smallr[i]); printf("\n");
  return 0;
}
