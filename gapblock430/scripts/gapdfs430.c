/* Exact set of achievable gaps Delta = T_cell - T*.  Reduction (see build430.md):
   Delta is a function of the bit sequence e from T* on; any e with tail tau_0(e) > 3/2
   occurs with T* = 0.  Delta(e) = first length j at which some window
   sum_{s=u}^{j-1} e_s (2/3)^{s-u} reaches 3/2.  A prefix of length i can still have
   tau_0 > 3/2 iff S_0(i) + 3 (2/3)^i > 3/2  (integers: 2A_i + 2^{i+1} > 3^i, with
   A_i = sum_{s<i} e_s 2^s 3^{i-1-s}).  DFS over all alive prefixes, exact in __int128.
   Output: "J j count weight" = number of words with Delta=j and their mass sum 2^-j
   (mass relative to all sequences with T*=0 is printed separately).  usage: gapdfs430 JMAX */
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128;
static int JMAX; static i128 P3[90], P2[90]; static int w[90];
static unsigned long long cnt[90]; static unsigned long long nodes;
static void dfs(int i, i128 A){ /* prefix w[0..i-1], A = A_i */
  nodes++;
  if(i==JMAX) return;
  for(int b=0;b<2;b++){
    w[i]=b; i128 A2=3*A+(b?P2[i]:0); int j=i+1;
    if(!(2*A2+P2[j]*2>P3[j])) continue;        /* start 0 can no longer exceed 3/2 */
    int cross=0;
    if(b){ i128 I=0; for(int u=i;u>=0;u--){ I=(w[u]?P3[i-u]:0)+2*I; if(2*I>=P3[i-u+1]){cross=1;break;} } }
    if(cross){cnt[j]++; continue;}
    dfs(j,A2);
  }
}
int main(int c,char**v){JMAX=atoi(v[1]);P3[0]=P2[0]=1;for(int i=1;i<90;i++){P3[i]=P3[i-1]*3;P2[i]=P2[i-1]*2;}
  dfs(0,0);
  for(int j=1;j<=JMAX;j++) printf("J %d %llu %.12e\n",j,cnt[j],(double)cnt[j]/(double)P2[j]);
  printf("nodes %llu\n",nodes); return 0;}
