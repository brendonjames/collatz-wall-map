// Build 462 E1.C: backward walk of the 3x+1 tree from a door v, tracking the exact branch drift.
// Node x (odd) has odd predecessors (x 2^j - 1)/3 whenever that is an integer not divisible by... (any integer; multiples of 3 are leaves).
// Drift D(x) = D(child) + log(1 + 1/(3x)), D(door) = log(1 + 1/(3 door)). We keep every node with x <= X
// (a node whose path to the door rises above X is not visited: the forward census in E1.A measures how often that happens).
// usage: back462 DOOR X
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 u128;
typedef struct { uint64_t x; long double d; int depth; } node;
int main(int argc, char **argv){
  uint64_t door = strtoull(argv[1], 0, 10); uint64_t X = strtoull(argv[2], 0, 10);
  size_t cap = 1 << 20, sp = 0; node *st = malloc(cap * sizeof(node));
  st[sp++] = (node){door, log1pl(1.0L / (3.0L * door)), 0};
  uint64_t cnt = 0, leaves = 0; long double maxd = 0; uint64_t argmax = 0; int maxdepth = 0;
  static const double TH[] = {0.0001, 0.0002, 0.0005, 0.00087, 0.0009, 0.001};
  uint64_t over[6] = {0};
  uint64_t band[70] = {0}; long double bandmax[70]; for (int i = 0; i < 70; i++) bandmax[i] = 0;
  uint64_t small[16]; int ns = 0;
  while (sp){
    node n = st[--sp]; cnt++;
    if (n.d > maxd){ maxd = n.d; argmax = n.x; }
    if (n.depth > maxdepth) maxdepth = n.depth;
    for (int i = 0; i < 6; i++) if (n.d >= TH[i]) over[i]++;
    int b = 63 - __builtin_clzll(n.x); band[b]++; if (n.d > bandmax[b]) bandmax[b] = n.d;
    if (n.x < 1000000 && ns < 16) small[ns++] = n.x;
    if (n.x % 3 == 0){ leaves++; continue; }
    for (int j = 1; j < 128; j++){
      u128 t = ((u128)n.x << j) - 1;
      if (t / 3 > X) break;
      if (t % 3) continue;
      uint64_t p = (uint64_t)(t / 3);
      if (sp == cap){ cap *= 2; st = realloc(st, cap * sizeof(node)); }
      st[sp++] = (node){p, n.d + log1pl(1.0L / (3.0L * p)), n.depth + 1};
    }
  }
  printf("door %llu X %llu nodes %llu leaves(multiples of 3) %llu max_depth %d maxD %.12Le at %llu\n",
    (unsigned long long)door, (unsigned long long)X, (unsigned long long)cnt, (unsigned long long)leaves, maxdepth, maxd, (unsigned long long)argmax);
  printf("nodes with D >= 1e-4, 2e-4, 5e-4, 8.7e-4, 9e-4, 1e-3:"); for (int i = 0; i < 6; i++) printf(" %llu", (unsigned long long)over[i]); printf("\n");
  printf("nodes below 10^6 (first 16 found):"); for (int i = 0; i < ns; i++) printf(" %llu", (unsigned long long)small[i]); printf("\n");
  for (int b = 0; b < 70; b++) if (band[b]) printf("band 2^%d count %llu density_among_odd %.4e maxD %.6Le\n", b, (unsigned long long)band[b], (double)band[b] / (double)(1ULL << (b - 1 > 0 ? b - 1 : 0)), bandmax[b]);
  return 0;
}
