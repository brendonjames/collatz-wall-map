/* Build 509 shared machine code. Machines exactly as masssplit445/horizonfree476: node image z, coin c = (3 - z) mod 4,
   children digits t = c, c + 4, child image step(z + t * P^d), tilt w^popcount(t). Arithmetic is mod 2^128 (only low bits are ever used:
   after j steps the bottom 128 - 3j bits are exact). */
typedef unsigned __int128 u128; typedef unsigned long long u64;
static int mach; static u64 PP;
static inline u128 stepz(u128 y){
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
static inline u64 step64(u64 y){ /* same map on residues (exact in the bits that matter) */
  if (mach == 0) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y + 9) >> 3;
  if (mach == 1) return ((y & 7) == 3) ? (9*y + 5) >> 3 : (9*y - 7) >> 3;
  return ((y & 7) == 3) ? (25*y + 5) >> 3 : (25*y + 1) >> 3; }
static void setmach(const char *s){ if (!strcmp(s, "B32")){ mach = 0; PP = 9; } else if (!strcmp(s, "B32P")){ mach = 1; PP = 9; } else { mach = 2; PP = 25; } }
static inline int fr64(u64 z, int cap){ int k = 0; while (k < cap && (z & 3) == 3){ z = step64(z); k++; } return k; }
/* k-step subtree polynomial of residue u (mod 2^(3k-1)) at phase h: out[s] += count of leaves with popcount sum s */
static void subpoly(u64 u, u64 h, int k, unsigned *out, int s){
  if (k == 0){ out[s]++; return; }
  u64 msk = (1ULL << (3*k - 1)) - 1; u = u & msk; h = h & msk;
  int c = (int)((3 - (int)(u & 3)) & 3);
  for (int t = c; t < 8; t += 4) subpoly(step64((u + (u64)t*h) & msk), h*PP, k - 1, out, s + __builtin_popcount(t)); }
