/* Build 531: 490's 128-bit exact w_min engine plus a SECOND, independent residue cost table.
   Prune when cost_M1(R mod M1) > k OR cost_M2(R mod M2) > k, i.e. cost >= max(cost_M1, cost_M2).
   M1 = 2^A 3^B (490 used 2^10 3^5; here 2^12 3^6 = 2,985,984), M2 = an odd modulus coprime to 6 (5*7*13*17*19 = 146,965).
   Both tables are exact BFS minimum counts of nonzero unit residues, so each is a valid lower bound on the number of terms:
   REFUTED is still exhaustive, WITNESS still genuine.  Counters report how many nodes each table cut.
   Env WMIN_LETHAL=1 raises every nonzero M1 cost by one (deliberately unsound) for the lethal control.
   Copied from dbnsdip490/scripts/wmin490.c (read-only); everything below the header is 490's logic plus the C2 lines.
   --- 490's header follows ---
   Build 490: 461's exact w_min engine widened to 128-bit integers so it reaches 2^n - 1 for n up to 120.
   Search logic unchanged from 461 (first-term split across OpenMP threads, pair-sum hash for the last two terms,
   loop + lookup for the last three, residue cost table mod M = 2^A 3^B pruning every node, relaxed tail lookups).
   A REFUTED line is exhaustive; a WITNESS is genuine; a CAPPED line says nothing.
   Change from 461: the wall clock is also checked before every first term (461 only checked it every 2^20 nodes inside one
   first-term subtree, so many small subtrees could run past the cap). After CAPPED the next k is still tried (dip hunting wants the witness at k+1 even if k is unresolved).
   usage: wmin531 n kmin kmax A B M2 cap_seconds   (M2 = 1 switches the second table off) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u128 *U; static int NU;
static u128 *HS; static u64 HMASK; static int *HA, *HB;
static unsigned char *C; static u64 M; static unsigned char *C2; static u64 M2;
static __thread long long cut1, cut2;
static __thread long long nodes; static __thread int aborted; static __thread u128 wit[24];
static volatile int STOP = 0; static double TEND;
static int cmp(const void*a,const void*b){ u128 x=*(u128*)a,y=*(u128*)b; return x<y?-1:(x>y); }
static inline u64 hh(u128 s){ u64 x=(u64)s ^ ((u64)(s>>64)*0x9E3779B97F4A7C15ULL); x ^= x>>33; x *= 0xff51afd7ed558ccdULL; x ^= x>>33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x>>33; return x; }
static void hput(u128 s,int i,int j){ u64 h=hh(s)&HMASK; while(HS[h] && HS[h]!=s) h=(h+1)&HMASK; if(!HS[h]){HS[h]=s;HA[h]=i;HB[h]=j;} }
static long hget(u128 s){ u64 h=hh(s)&HMASK; while(HS[h]){ if(HS[h]==s) return (long)h; h=(h+1)&HMASK; } return -1; }
static int isunit(u128 x){ if(!x) return 0; while(!(x&1)) x>>=1; while(x%3==0) x/=3; return x==1; }
static int ub_index(u128 v){ int lo=0,hi=NU; while(lo<hi){int mid=(lo+hi)/2; if(U[mid]<=v) lo=mid+1; else hi=mid;} return lo-1; }
static int dfs(u128 R,int k,u128 umax,int depth){
  nodes++; if(STOP){aborted=1;return 0;} if(!(nodes&0xFFFFF) && omp_get_wtime()>TEND){aborted=1;return 0;}
  if(R==0){wit[depth]=0;return 1;}
  if(k==0) return 0;
  if(C[(u64)(R%M)]>k){ cut1++; return 0; }
  if(C2[(u64)(R%M2)]>k){ cut2++; return 0; }
  if(R/k > umax || (R/k==umax && R%k)) return 0;          /* R > k*umax, overflow-free */
  if(k==1){ if(isunit(R)){wit[depth]=R;wit[depth+1]=0;return 1;} return 0; }
  if(k==2){ long h=hget(R); if(h>=0){wit[depth]=U[HA[h]];wit[depth+1]=U[HB[h]];wit[depth+2]=0;return 1;} if(isunit(R)){wit[depth]=R;wit[depth+1]=0;return 1;} return 0; }
  if(k==3){ u128 lo=(R+2)/3; u128 top=R<umax?R:umax;
    for(int i=ub_index(top);i>=0&&U[i]>=lo;i--){ u128 r=R-U[i]; long h=hget(r);
      if(h>=0){wit[depth]=U[i];wit[depth+1]=U[HA[h]];wit[depth+2]=U[HB[h]];wit[depth+3]=0;return 1;}
      if(isunit(r)){wit[depth]=U[i];wit[depth+1]=r;wit[depth+2]=0;return 1;} }
    if(isunit(R)){wit[depth]=R;wit[depth+1]=0;return 1;}
    { long h=hget(R); if(h>=0){wit[depth]=U[HA[h]];wit[depth+1]=U[HB[h]];wit[depth+2]=0;return 1;} }
    return 0; }
  u128 lo=(R+k-1)/k; u128 top=R<umax?R:umax;
  for(int i=ub_index(top);i>=0&&U[i]>=lo;i--){ wit[depth]=U[i]; if(dfs(R-U[i],k-1,U[i],depth+1)) return 1; if(aborted) return 0; }
  return 0;
}
int main(int argc,char**argv){
  if(argc<8){fprintf(stderr,"usage: wmin531 n kmin kmax A B M2 cap_seconds\n");return 1;}
  int n=atoi(argv[1]),kmin=atoi(argv[2]),kmax=atoi(argv[3]),A=atoi(argv[4]),Bq=atoi(argv[5]); M2=strtoull(argv[6],0,10); double cap=atof(argv[7]);
  if(n<2||n>120){fprintf(stderr,"n out of range\n");return 1;}
  u128 N=(((u128)1)<<n)-1;
  U=malloc(sizeof(u128)*20000); NU=0;
  for(u128 p3=1;p3<=N;p3*=3) for(u128 v=p3;v<=N;v<<=1) U[NU++]=v;
  qsort(U,NU,sizeof(u128),cmp);
  u64 HN=1; while(HN<(u64)NU*NU) HN<<=1; HMASK=HN-1;
  HS=calloc(HN,sizeof(u128)); HA=malloc(HN*sizeof(int)); HB=malloc(HN*sizeof(int));
  long pairs=0;
  for(int i=0;i<NU;i++) for(int j=i;j<NU;j++){ u128 s=U[i]+U[j]; if(s>N) break; hput(s,j,i); pairs++; }
  M=1; for(int i=0;i<A;i++) M*=2; for(int i=0;i<Bq;i++) M*=3;
  C=malloc(M); memset(C,255,M); C[0]=0;
  u64 *gen=malloc(sizeof(u64)*NU); int ng=0;
  for(int i=0;i<NU;i++){ u64 r=(u64)(U[i]%M); int dup=0; for(int t=0;t<ng;t++) if(gen[t]==r){dup=1;break;} if(!dup&&r) gen[ng++]=r; }
  u64 *q=malloc(sizeof(u64)*M); u64 qh=0,qt=0; q[qt++]=0;
  while(qh<qt){ u64 r=q[qh++]; for(int t=0;t<ng;t++){ u64 s=r+gen[t]; if(s>=M) s-=M; if(C[s]==255){C[s]=C[r]+1;q[qt++]=s;} } }
  if(getenv("WMIN_LETHAL")){ for(u64 r=1;r<M;r++) if(C[r]<254) C[r]++; printf("LETHAL CONTROL: every nonzero M1 cost raised by 1 (an unsound table)\n"); }
  int cmax=0; for(u64 r=0;r<M;r++) if(C[r]>cmax) cmax=C[r];
  /* second table, same BFS */
  C2=malloc(M2); memset(C2,255,M2); C2[0]=0; int ng2=0; u64 *gen2=malloc(sizeof(u64)*NU);
  for(int i=0;i<NU;i++){ u64 r=(u64)(U[i]%M2); int dup=0; for(int t=0;t<ng2;t++) if(gen2[t]==r){dup=1;break;} if(!dup&&r) gen2[ng2++]=r; }
  { u64 *q2=malloc(sizeof(u64)*M2); u64 h2=0,t2=0; q2[t2++]=0;
    while(h2<t2){ u64 r=q2[h2++]; for(int t=0;t<ng2;t++){ u64 s=r+gen2[t]; if(s>=M2) s-=M2; if(C2[s]==255){C2[s]=C2[r]+1;q2[t2++]=s;} } } free(q2); }
  int cmax2=0; long hist2[16]={0}; for(u64 r=0;r<M2;r++){ if(C2[r]>cmax2) cmax2=C2[r]; if(C2[r]<16) hist2[C2[r]]++; }
  long hist1[16]={0}; for(u64 r=0;r<M;r++) if(C[r]<16) hist1[C[r]]++;
  printf("M2 %llu residues %d maxcost %d   cost histogram M1:",(unsigned long long)M2,ng2,cmax2);
  for(int c=0;c<=cmax;c++) printf(" %d:%ld",c,hist1[c]); printf("   M2:"); for(int c=0;c<=cmax2;c++) printf(" %d:%ld",c,hist2[c]); printf("\n");
  printf("setup n %d units %d pairsums %ld M %llu residues %d maxcost %d\n",n,NU,pairs,(unsigned long long)M,ng,cmax);
  printf("n %d residue_lower_bound M1 %d M2 %d\n",n,C[(u64)(N%M)],C2[(u64)(N%M2)]);
  for(int k=kmin;k<=kmax;k++){
    double t0=omp_get_wtime(); TEND=t0+cap; STOP=0; long long tot=0, c1=0, c2=0; int found=0,abo=0; u128 W[24]; memset(W,0,sizeof(W));
    u128 lo=(N+k-1)/k; int itop=ub_index(N); int ilo=itop; while(ilo>0&&U[ilo-1]>=lo) ilo--;
    #pragma omp parallel reduction(+:tot,c1,c2) reduction(|:abo)
    {
      #pragma omp for schedule(dynamic,1)
      for(int i=itop;i>=ilo;i--){ if(STOP) continue; if(omp_get_wtime()>TEND){ abo=1; continue; } nodes=0; cut1=0; cut2=0; aborted=0; memset(wit,0,sizeof(wit)); wit[0]=U[i];
        int ok=(N==U[i])?1:dfs(N-U[i],k-1,U[i],1); tot+=nodes; c1+=cut1; c2+=cut2; if(aborted&&!STOP) abo=1;
        if(ok){
          #pragma omp critical
          { if(!found){found=1; memcpy(W,wit,sizeof(W));} }
          STOP=1; } }
    }
    if(found){
      u128 s=1; int cnt=0; printf("n %d k %d WITNESS nodes %lld (%.1f s) terms",n,k,tot,omp_get_wtime()-t0);
      for(int i=0;W[i];i++){ u128 x=W[i]; int a=0,b=0; while(!(x&1)){x>>=1;a++;} while(x%3==0){x/=3;b++;} printf(" 2^%d*3^%d",a,b); s+=W[i]; cnt++; }
      printf(" count %d sumcheck %d\n",cnt,s==N+1); fflush(stdout); break; }
    if(abo){ printf("n %d k %d CAPPED nodes %lld cutM1 %lld cutM2 %lld (%.1f s wall cap)\n",n,k,tot,c1,c2,cap); fflush(stdout); continue; }
    printf("n %d k %d REFUTED nodes %lld cutM1 %lld cutM2 %lld (%.1f s)\n",n,k,tot,c1,c2,omp_get_wtime()-t0); fflush(stdout);
  }
  return 0;
}
