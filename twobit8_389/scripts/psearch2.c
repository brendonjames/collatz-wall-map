/* primes p = 1 + k*STEP (p < LIM) with 3^31104 == 1 (mod p) and 2^(2^A * 3^30) == 1 (mod p): smooth 2-clock, 3-clock | 31104 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static uint64_t pw(uint64_t b, u128 e, uint64_t m){ u128 r=1, x=b%m; while(e){ if(e&1) r=r*x%m; x=x*x%m; e>>=1;} return (uint64_t)r; }
int main(int argc,char**argv){ uint64_t LIM=strtoull(argv[1],0,10), STEP=strtoull(argv[2],0,10); int A=atoi(argv[3]);
  u128 E2=((u128)1)<<A; for(int i=0;i<30;i++) E2*=3;
  #pragma omp parallel for schedule(dynamic,4096)
  for(uint64_t k=1;k<LIM/STEP;k++){ uint64_t p=1+k*STEP;
    if(pw(3,31104,p)!=1) continue; if(pw(2,E2,p)!=1) continue;
    /* primality by trial (rare) */
    int pr=1; for(uint64_t q=2;q*q<=p;q++) if(p%q==0){pr=0;break;} if(!pr) continue;
    #pragma omp critical
    printf("%llu\n",(unsigned long long)p); }
}
