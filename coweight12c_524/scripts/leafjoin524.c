/* Build 524: the co-weight leaf base search in C.
   Problem (399's SplitEngine.run, base stage): for every shift s in a list (one per (n-class, top residue d): s = tgt - 3^d mod Mb)
   and every side-B value b, list the side-A values a with  a + b = s (mod Mb).  numpy did one binary search per (b, shift):
   64 classes x 48 d x 2.6 M = 8e9 searches per leaf.
   Here: side B is sorted once, so for a fixed shift the keys k_b = s - b (mod Mb) come out in DEcreasing order (two runs, one wrap);
   side A (sorted) gets a top-bit directory dir[i] = first index with A >> sh >= i, so each lookup is one directory read that walks
   monotonically through memory, plus a scan of a ~2-entry bucket.  Shifts are spread over OpenMP threads.
   Output: one record (shift index, sorted-B index, first A index, count) per hit; the driver maps sorted-B indices back.
   Built as a shared library and called from Python through ctypes.                                                          */
#include <stdint.h>
#include <stdlib.h>
#include <omp.h>
typedef uint64_t u64; typedef int64_t i64;
i64 build_dir(const u64 *A, i64 nA, int sh, int DB, i64 *dir){
  i64 p = 0; i64 nb = (i64)1 << DB;
  for (i64 i = 0; i <= nb; i++){ while (p < nA && (i64)(A[p] >> sh) < i) p++; dir[i] = p; } return 0; }
static inline void probe(const u64 *A, i64 nA, const i64 *dir, int sh, u64 k, i64 *lo, i64 *cnt){
  i64 i = dir[k >> sh]; while (i < nA && A[i] < k) i++; i64 j = i; while (j < nA && A[j] == k) j++; *lo = i; *cnt = j - i; }
i64 join(const u64 *A, i64 nA, const i64 *dir, int sh, const u64 *B, i64 nB, u64 Mb, const u64 *S, i64 nS,
         i64 *os, i64 *ob, i64 *ol, i64 *oc, i64 maxout){
  i64 nout = 0;
  #pragma omp parallel for schedule(dynamic, 1)
  for (i64 q = 0; q < nS; q++){
    u64 s = S[q];
    for (i64 b = 0; b < nB; b++){
      u64 k = (B[b] <= s) ? s - B[b] : s + (Mb - B[b]);
      i64 lo, cnt; probe(A, nA, dir, sh, k, &lo, &cnt);
      if (cnt){ i64 w;
        #pragma omp atomic capture
        w = nout++;
        if (w < maxout){ os[w] = q; ob[w] = b; ol[w] = lo; oc[w] = cnt; } } } }
  return nout; }
