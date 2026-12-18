/* Build 482: random regression of s3_192_fast against Build 405 s3_192 */
#include <stdio.h>
#include "fast482.h"
int main(){ s3_init(); s3_init_fast(); u192 x = {{0x123456789abcdefULL, 0xfedcba987654321ULL, 0x1234ULL}}; long bad = 0; uint64_t st = 88172645463325252ULL;
  for (long i = 0; i < 20000000; i++){ st ^= st << 13; st ^= st >> 7; st ^= st << 17; x.w[0] = st; st ^= st << 13; st ^= st >> 7; st ^= st << 17; x.w[1] = st; x.w[2] = (st >> 3) & ((1ULL << (i % 60 + 1)) - 1);
    if (s3_192(&x) != s3_192_fast(&x)) bad++; }
  printf("mismatches %ld of 20000000\n", bad); return 0; }
