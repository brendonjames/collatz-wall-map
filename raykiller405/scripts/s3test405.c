/* unit test of cold405.h against values from stdin: lines "a_dec s3(a) b_dec m_dec ab*2^-192 mod m" written by p0u256_405.py */
#include <stdio.h>
#include <stdlib.h>
#include "cold405.h"
static void parse(u192 *r, const char *s){ memset(r, 0, sizeof *r); for (; *s; s++){ u128 c = (unsigned)(*s - '0');
  for (int i = 0; i < 3; i++){ c += (u128)r->w[i] * 10; r->w[i] = (uint64_t)c; c >>= 64; } } }
int main(void){ s3_init(); char a[100], b[100], m[100], p[100]; int sd; long n = 0, bad_s = 0, bad_m = 0;
  while (scanf("%99s %d %99s %99s %99s", a, &sd, b, m, p) == 5){ u192 A, B, Mm, P, R; parse(&A, a); parse(&B, b); parse(&Mm, m); parse(&P, p);
    n++; if (s3_192(&A) != sd) bad_s++;
    mont M; mont_setup(&M, &Mm); montmul(&M, &R, &A, &B); if (cmp192(&R, &P)) bad_m++; }
  printf("cold405.h unit test: %ld cases; digit-sum mismatches %ld; Montgomery-product mismatches %ld\n", n, bad_s, bad_m); return 0; }
