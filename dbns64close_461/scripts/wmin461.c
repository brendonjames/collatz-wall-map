/* Build 461: wmin442.c made parallel by splitting the FIRST TERM across OpenMP threads (dynamic schedule, largest first term first),
   thread-local node counters / witness buffers, a global stop flag on the first witness, and a wall-clock cap (seconds) instead of a node budget.
   Otherwise identical search (same pair-sum hash, same residue table, same relaxed tail lookups), so a REFUTED line is exhaustive.
   usage: wmin461 n kmin kmax A B cap_seconds
   ---- original header (Build 442) ----
   Build 442 E1: exact d(2^n - 1) = fewest positive {2,3}-units summing to 2^n - 1 (w_min(2^n) = 1 + d), n <= 64.
   Upgrade of 398's search: (1) the last two terms are answered by one hash lookup in the table of all pair sums,
   the last three by a loop + lookup; (2) a residue table c[r] = fewest units whose residues sum to r mod M = 2^A 3^B
   (a valid lower bound: any j-unit sum of R has c[R mod M] <= j, units whose residue is 0 included as free) prunes every node.
   Tail lookups ignore the size order (a relaxation), so a refutation is still exhaustive and any hit is a genuine witness.
   usage: wmin442 n1 n2 kmin kmax A B budget_nodes   (prints, per n: the first k with a witness, or the first k refuted/aborted) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
typedef unsigned __int128 u128;
typedef uint64_t u64;
static u64 *U; static int NU;
static u64 *HS; static u64 HMASK; static int *HA, *HB;          /* pair-sum hash: key = sum, with the two unit indices */
static unsigned char *C; static u64 M;
static __thread long long nodes; static __thread int aborted; static __thread u64 wit[16];
static volatile int STOP = 0; static double TEND;
static int cmp(const void*a,const void*b){ u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:(x>y); }
static inline u64 hh(u64 x){ x ^= x>>33; x *= 0xff51afd7ed558ccdULL; x ^= x>>33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x>>33; return x; }
static void hput(u64 s, int i, int j){ u64 h=hh(s)&HMASK; while(HS[h] && HS[h]!=s) h=(h+1)&HMASK; if(!HS[h]){HS[h]=s; HA[h]=i; HB[h]=j;} }
static long hget(u64 s){ u64 h=hh(s)&HMASK; while(HS[h]){ if(HS[h]==s) return (long)h; h=(h+1)&HMASK; } return -1; }
static int isunit(u64 x){ if(!x) return 0; while(!(x&1)) x>>=1; while(x%3==0) x/=3; return x==1; }
static int ub_index(u64 v){ int lo=0,hi=NU; while(lo<hi){int mid=(lo+hi)/2; if(U[mid]<=v) lo=mid+1; else hi=mid;} return lo-1; }
static int dfs(u64 R, int k, u64 umax, int depth){
  nodes++; if(STOP){aborted=1; return 0;} if(!(nodes & 0xFFFFF) && omp_get_wtime() > TEND){aborted=1; return 0;}
  if(R==0){ wit[depth]=0; return 1; }
  if(k==0) return 0;
  if(C[R % M] > k) return 0;
  if((u128)R > (u128)k*umax) return 0;
  if(k==1){ if(isunit(R)){ wit[depth]=R; wit[depth+1]=0; return 1;} return 0; }
  if(k==2){ long h=hget(R); if(h>=0){ wit[depth]=U[HA[h]]; wit[depth+1]=U[HB[h]]; wit[depth+2]=0; return 1;} if(isunit(R)){wit[depth]=R; wit[depth+1]=0; return 1;} return 0; }
  if(k==3){ /* largest of three >= R/3; the other two any units (relaxed) */
    u64 lo=(R+2)/3; u64 top = R<umax?R:umax;
    for(int i=ub_index(top); i>=0 && U[i]>=lo; i--){ u64 r=R-U[i]; long h=hget(r);
      if(h>=0){ wit[depth]=U[i]; wit[depth+1]=U[HA[h]]; wit[depth+2]=U[HB[h]]; wit[depth+3]=0; return 1; }
      if(isunit(r)){ wit[depth]=U[i]; wit[depth+1]=r; wit[depth+2]=0; return 1; } }
    if(isunit(R)){ wit[depth]=R; wit[depth+1]=0; return 1; }
    if(hget(R)>=0){ long h=hget(R); wit[depth]=U[HA[h]]; wit[depth+1]=U[HB[h]]; wit[depth+2]=0; return 1; }
    return 0; }
  u64 lo = (R + k - 1)/k; u64 top = R < umax ? R : umax;
  for(int i=ub_index(top); i>=0 && U[i]>=lo; i--){
    wit[depth]=U[i];
    if(dfs(R-U[i], k-1, U[i], depth+1)) return 1;
    if(aborted) return 0;
  }
  return 0;
}
int main(int argc,char**argv){
  int n1=atoi(argv[1]), n2=n1, kmin=atoi(argv[2]), kmax=atoi(argv[3]), A=atoi(argv[4]), Bq=atoi(argv[5]); double cap=atof(argv[6]);
  u64 NMAX = n2>=64 ? ~0ULL : ((1ULL<<n2)-1);
  U=malloc(sizeof(u64)*5000); NU=0;
  for(u128 p3=1; p3<=NMAX; p3*=3) for(u128 v=p3; v<=NMAX; v<<=1) U[NU++]=(u64)v;
  qsort(U,NU,sizeof(u64),cmp);
  /* pair sums (with repetition) that fit in 64 bits */
  u64 HN=1; while(HN < (u64)NU*NU) HN<<=1; HMASK=HN-1;
  HS=calloc(HN,sizeof(u64)); HA=malloc(HN*sizeof(int)); HB=malloc(HN*sizeof(int));
  long pairs=0;
  for(int i=0;i<NU;i++) for(int j=i;j<NU;j++){ u128 s=(u128)U[i]+U[j]; if(s>NMAX) break; hput((u64)s,j,i); pairs++; }
  /* residue table mod M = 2^A 3^B: BFS over residues with unit residues as generators */
  M=1; for(int i=0;i<A;i++) M*=2; for(int i=0;i<Bq;i++) M*=3;
  C=malloc(M); memset(C,255,M); C[0]=0;
  u64 *gen=malloc(sizeof(u64)*NU); int ng=0;
  for(int i=0;i<NU;i++){ u64 r=U[i]%M; int dup=0; for(int t=0;t<ng;t++) if(gen[t]==r){dup=1;break;} if(!dup && r) gen[ng++]=r; }
  u64 *q=malloc(sizeof(u64)*M); u64 qh=0,qt=0; q[qt++]=0;
  while(qh<qt){ u64 r=q[qh++]; for(int t=0;t<ng;t++){ u64 s=r+gen[t]; if(s>=M) s-=M; if(C[s]==255){ C[s]=C[r]+1; q[qt++]=s; } } }
  int cmax=0; for(u64 r=0;r<M;r++) if(C[r]>cmax) cmax=C[r];
  fprintf(stderr,"units %d, pair sums %ld, M = 2^%d 3^%d = %llu, %d distinct unit residues, max residue cost %d\n", NU, pairs, A, Bq, (unsigned long long)M, ng, cmax);
  printf("setup units %d pairsums %ld M %llu residues %d maxcost %d\n", NU, pairs, (unsigned long long)M, ng, cmax);
  for(int n=n1;n<=n2;n++){
    u64 N = n>=64 ? ~0ULL : ((1ULL<<n)-1);
    printf("n %d residue_lower_bound %d\n", n, C[N%M]);
    for(int k=kmin;k<=kmax;k++){
      double t0=omp_get_wtime(); TEND=t0+cap; STOP=0; long long tot=0; int found=0, abo=0; u64 W[16]; memset(W,0,sizeof(W));
      u64 lo=(N + k - 1)/k; int itop=ub_index(N); int ilo=itop; while(ilo>0 && U[ilo-1]>=lo) ilo--;
      #pragma omp parallel reduction(+:tot) reduction(|:abo)
      { 
        #pragma omp for schedule(dynamic,1)
        for(int i=itop;i>=ilo;i--){ if(STOP) continue; nodes=0; aborted=0; memset(wit,0,sizeof(wit)); wit[0]=U[i];
          int ok = (N==U[i]) ? 1 : dfs(N-U[i], k-1, U[i], 1); tot+=nodes; if(aborted && !STOP) abo=1;
          if(ok){
            #pragma omp critical
            { if(!found){ found=1; memcpy(W,wit,sizeof(W)); } }
            STOP=1; } }
      }
      if(found){
        u128 s=1; int cnt=0; printf("n %d k %d WITNESS nodes %lld (%.1f s, %d threads) terms", n, k, tot, omp_get_wtime()-t0, omp_get_max_threads());
        for(int i=0;W[i];i++){ u64 x=W[i]; int a=0,b=0; while(!(x&1)){x>>=1;a++;} while(x%3==0){x/=3;b++;} printf(" 2^%d*3^%d", a, b); s+=W[i]; cnt++; }
        printf(" count %d sumcheck %d\n", cnt, s==((u128)N)+1); fflush(stdout); break; }
      if(abo){ printf("n %d k %d CAPPED nodes %lld (%.1f s wall cap)\n", n, k, tot, cap); fflush(stdout); break; }
      printf("n %d k %d REFUTED nodes %lld (%.1f s)\n", n, k, tot, omp_get_wtime()-t0); fflush(stdout);
    }
  }
  return 0;
}
