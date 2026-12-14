/* Build 398 E1: exact minimum number d(N) of positive {2,3}-units summing to N (repeats allowed; a minimal sum never repeats,
   since u + u = 2u merges), for N = 2^n - 1 (so w_min(2^n) = 1 + d(2^n - 1), Build 365's normalisation with the term 1).
   Iterative deepening on k; terms taken in non-increasing order u_1 >= u_2 >= ...; prune R <= k * umax; table d[R] for R < 2^T.
   usage: wmin398 n T kmax  -> prints d and one witness */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static u128 *U; static int NU;
static unsigned char *D; static unsigned long long TT;
static u128 wit[64]; static long long nodes, budget; static int aborted;
static int isunit(u128 x){ if(!x) return 0; while(!(x&1)) x>>=1; while(x%3==0) x/=3; return x==1; }
static int cmp(const void*a,const void*b){ u128 x=*(u128*)a,y=*(u128*)b; return x<y?-1:(x>y); }
static int ub_index(u128 v){ int lo=0,hi=NU; while(lo<hi){int mid=(lo+hi)/2; if(U[mid]<=v) lo=mid+1; else hi=mid;} return lo-1; } /* last index with U<=v */
static int dfs(u128 R, int k, u128 umax, int depth){
  nodes++; if(nodes>budget){aborted=1; return 0;}
  if(R==0) return 1;
  if(k==0) return 0;
  if(R < TT){ if(D[(unsigned long long)R] <= k){ /* rebuild witness greedily from table */
        int dd=depth; unsigned long long r=(unsigned long long)R;
        while(r){ for(int i=ub_index(r); i>=0; i--){ unsigned long long u=(unsigned long long)U[i]; if(D[r-u]==D[r]-1){ wit[dd++]=u; r-=u; break; } } }
        wit[dd]=0; return 1; } return 0; }
  if(R > (u128)k*umax) return 0;
  if(k==1){ if(R<=umax && isunit(R)){ wit[depth]=R; wit[depth+1]=0; return 1;} return 0; }
  u128 lo = (R + k - 1)/k; u128 top = R < umax ? R : umax;
  for(int i=ub_index(top); i>=0 && U[i]>=lo; i--){
    wit[depth]=U[i];
    if(dfs(R-U[i], k-1, U[i], depth+1)) return 1;
    if(aborted) return 0;
  }
  return 0;
}
int main(int argc,char**argv){
  int n1=atoi(argv[1]), n2=atoi(argv[2]); int T=atoi(argv[3]); int kmax=atoi(argv[4]); budget=atoll(argv[5]);
  u128 NMAX=(((u128)1)<<n2)-1;
  U=malloc(sizeof(u128)*20000); NU=0;
  for(u128 p3=1; p3<=NMAX; p3*=3) for(u128 v=p3; v<=NMAX; v<<=1) U[NU++]=v;
  qsort(U,NU,sizeof(u128),cmp);
  TT=1ULL<<T;
  D=malloc(TT); D[0]=0;
  for(unsigned long long r=1;r<TT;r++){ unsigned char best=255; for(int i=ub_index(r); i>=0; i--){ unsigned char c=D[r-(unsigned long long)U[i]]; if(c+1<best){best=c+1; if(best==1)break;} } D[r]=best; }
  fprintf(stderr,"table built T=%d\n",T);
  for(int n=n1;n<=n2;n++){
    u128 N=(((u128)1)<<n)-1; int done=0;
    for(int k=1;k<=kmax;k++){
      nodes=0; aborted=0; memset(wit,0,sizeof(wit));
      int ok=dfs(N,k,N,0);
      if(aborted){ printf("n %d d >= %d (search at k=%d exceeded budget)\n", n, k, k); fflush(stdout); done=1; break; }
      if(ok){
        printf("n %d d %d w_min %d nodes %lld witness", n, k, k+1, nodes);
        u128 s=1; for(int i=0;wit[i];i++){ unsigned long long a=0,b=0; u128 x=wit[i]; while(!(x&1)){x>>=1;a++;} while(x%3==0){x/=3;b++;} printf(" 2^%llu*3^%llu", a, b); s+=wit[i]; }
        printf(" sumcheck %d\n", s==(((u128)1)<<n)); fflush(stdout); done=1; break; }
    }
    if(!done){ printf("n %d d > %d\n", n, kmax); fflush(stdout); }
  }
  return 0;
}
