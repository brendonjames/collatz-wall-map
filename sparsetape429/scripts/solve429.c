/* Exact sparsest tape among all divisors q of G with tape period | n.
   mode C (coset): line "C n G": walk every nonzero residue r mod G (r -> r/2 mod G),
       minimum one-density over all cycles. Output "C n G per ones r".
   mode D (DP):    line "D n M": min popcount of a nonzero n-bit word w != 2^n-1 with
       M | w (w = k*M, k = 1..G-1). Output "D n M ones". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int main(){char t[4];long n;uint64_t G;
 while(scanf("%3s %ld %lu",t,&n,&G)==3){
  if(t[0]=='C'){uint8_t*s=calloc(G/8+1,1);long bm=1<<30,bn=1;uint64_t br=0;
   for(uint64_t r0=1;r0<G;r0++){if(s[r0>>3]>>(r0&7)&1)continue;uint64_t r=r0;long d=0,m=0;
    do{s[r>>3]|=1<<(r&7);d++;if(r&1){m++;r=(r+G)>>1;}else r>>=1;}while(r!=r0);
    if(m*bn<bm*d){bm=m;bn=d;br=r0;}}
   printf("C %ld %lu %ld %ld %lu\n",n,G,bn,bm,br);free(s);}
  else{uint64_t M=G;uint8_t*nz=malloc(M),*nw=malloc(M);memset(nz,255,M);
   uint64_t b=1%M;
   for(long i=0;i<n;i++){memcpy(nw,nz,M);
    for(uint64_t x=0;x<M;x++){if(nz[x]==255)continue;uint64_t y=x+b;if(y>=M)y-=M;if(nz[x]+1<nw[y])nw[y]=nz[x]+1;}
    if(1<nw[b])nw[b]=1; uint8_t*tm=nz;nz=nw;nw=tm; b=(b*2)%M;}
   printf("D %ld %lu %d\n",n,M,nz[0]);free(nz);free(nw);}
  fflush(stdout);}
 return 0;}
