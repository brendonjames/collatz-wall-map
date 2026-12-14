#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static uint64_t pw(uint64_t b, uint64_t e, uint64_t m){ u128 r=1, x=b%m; while(e){ if(e&1) r=r*x%m; x=x*x%m; e>>=1;} return (uint64_t)r; }
static uint64_t ord(uint64_t g, uint64_t p){ /* order of g mod p, p-1 factored by trial */
  uint64_t n=p-1, o=p-1; uint64_t f[64]; int nf=0; uint64_t t=n;
  for(uint64_t q=2;q*q<=t;q++) if(t%q==0){ f[nf++]=q; while(t%q==0) t/=q; }
  if(t>1) f[nf++]=t;
  for(int i=0;i<nf;i++) while(o%f[i]==0 && pw(g,o/f[i],p)==1) o/=f[i];
  return o; }
int main(int argc,char**argv){ uint64_t LIM=strtoull(argv[1],0,10); uint64_t O2=strtoull(argv[2],0,10);
  char *s=calloc(LIM+1,1); for(uint64_t i=2;i*i<=LIM;i++) if(!s[i]) for(uint64_t j=i*i;j<=LIM;j+=i) s[j]=1;
  for(uint64_t p=5;p<=LIM;p++){ if(s[p]) continue; if(pw(2,O2,p)!=1) continue;
    uint64_t o2=ord(2,p), o3=ord(3,p); uint64_t t=o3; int a=0,b=0; while(t%2==0){t/=2;a++;} while(t%3==0){t/=3;b++;}
    printf("%llu o2 %llu o3 %llu o3=2^%d*3^%d*%llu\n",(unsigned long long)p,(unsigned long long)o2,(unsigned long long)o3,a,b,(unsigned long long)t); }
}
