/* For each odd D in [3, N]: walk every <2>-coset of (Z/D)\{0} with r -> r/2 mod D
   (the 2-adic tape of -r/D read low bit first; bit = r odd).  Report the minimum
   one-density over cosets of REDUCED residues (gcd(r,D)=1), plus the coset.
   Output: D ord minones minr  (density = minones/ord) */
#include <stdio.h>
#include <stdlib.h>
static int g(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int main(int c,char**v){int N=atoi(v[1]);char*seen=malloc(N+1);
 for(int D=3;D<=N;D+=2){for(int r=0;r<D;r++)seen[r]=0;
  int bestm=1<<30,bestn=1,bestr=0,ordD=0;
  for(int r0=1;r0<D;r0++){if(seen[r0]||g(r0,D)!=1)continue;
   int r=r0,n=0,m=0;do{seen[r]=1;n++;if(r&1){m++;r=(r+D)>>1;}else r>>=1;}while(r!=r0);
   ordD=n; if((long)m*bestn<(long)bestm*n){bestm=m;bestn=n;bestr=r0;}}
  printf("%d %d %d %d\n",D,ordD,bestm,bestr);}
 return 0;}
