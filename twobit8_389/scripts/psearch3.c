/* primes p = 1 + k*2^22, p < LIM, with 2^(2^9 3^12) == 1 (smooth 2-clock, 2-part <= 2^9, 3-part <= 3^12) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
static uint64_t pw(uint64_t b, u128 e, uint64_t m){ u128 r=1, x=b%m; while(e){ if(e&1) r=r*x%m; x=x*x%m; e>>=1;} return (uint64_t)r; }
int main(int argc,char**argv){ uint64_t LIM=strtoull(argv[1],0,10); int SH=atoi(argv[2]);
  u128 E2=512; for(int i=0;i<12;i++) E2*=3;
  uint64_t STEP=1ULL<<SH;
  #pragma omp parallel for schedule(dynamic,65536)
  for(uint64_t k=1;k<LIM/STEP;k++){ uint64_t p=1+k*STEP;
    if(pw(2,E2,p)!=1) continue;
    int pr=1; for(uint64_t q=3;q*q<=p;q+=2) if(p%q==0){pr=0;break;} if(!pr) continue;
    #pragma omp critical
    printf("%llu\n",(unsigned long long)p); }
}
