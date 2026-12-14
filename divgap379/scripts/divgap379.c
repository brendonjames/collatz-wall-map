/* Build 379: cycle-integrality distance scanner.
   Enumerates every primitive necklace (least-rotation representative) of length L over {0,1},
   carries N_{k+1} = m^{w_k} N_k + w_k 2^k and U, and at each leaf evaluates
   x0 = N / (2^L - m^U)  exactly (u128), r = N mod |D|, g = gcd(N,|D|) via the
   exact prime factorisation of |D| (table from factors379.py), D_red = |D|/g.
   usage: divgap379 m Lmin Lmax factorfile nthreads
   output per L and side (P: D>0, N: D<0):
     STAT L side necklaces integers minDred count_at_min wit_bits wit_U maxg_nonint maxg_bits maxg_U
          mindist_r mindist_D mindist_bits mindist_U ngcd1 (count with g>1, nonint)
          orbit_r orbit_D orbit_bits orbit_U orbit_k  (closest ||x_k|| over all rotations k of all necklaces)
     NZ L side dist_num D floor|x_k| bits U k   (closest approach of |x_k| to a NONZERO integer, over all orbit points)
     INT  L side bits U N D                                                                  */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#include <math.h>
typedef unsigned __int128 u128;
static int M, L;
static int nf[64][65]; static u128 fp[64][65][24]; static int fe[64][65][24];
static u128 Dabs[65]; static int Dsign[65];
typedef struct { uint64_t cnt, nint, mincnt, ngcd1;
  u128 minD; uint64_t minbits; int minU;
  u128 maxg; uint64_t maxgbits; int maxgU;
  long double mind; u128 mindr, mindD; uint64_t mindbits; int mindU;
  long double od; u128 odr, odD; uint64_t odbits; int odU, odk;
  long double o1; u128 o1r, o1D, o1q; uint64_t o1bits; int o1U, o1k;
  int ni; uint64_t ibits[64]; int iU[64]; u128 iN[64]; } St;
static St *S; /* [thread*2 + side] */
static void pr128(FILE*f,u128 x){char b[50];int i=49;b[i]=0;if(!x){fputc('0',f);return;}while(x){b[--i]='0'+(int)(x%10);x/=10;}fputs(b+i,f);}
static inline void leaf(St *st, uint64_t bits, u128 N, int U){
  u128 D=Dabs[U]; st->cnt++;
  u128 r = N % D;
#ifdef PLANT
  if(bits==(uint64_t)PLANT) r=0;   /* harness self-test: plant a fake integer hit */
#endif
  if(r==0){ st->nint++; if(st->ni<64){st->ibits[st->ni]=bits;st->iU[st->ni]=U;st->iN[st->ni]=N;st->ni++;} return; }
  u128 g=1;
  for(int i=0;i<nf[L][U];i++){ u128 p=fp[L][U][i]; int e=fe[L][U][i]; u128 rr=r;
    while(e>0 && rr%p==0){ g*=p; rr/=p; e--; } }
  if(g>1) st->ngcd1++;
  u128 Dr=D/g;
  if(Dr<st->minD){st->minD=Dr;st->mincnt=1;st->minbits=bits;st->minU=U;}
  else if(Dr==st->minD){ st->mincnt++; if(bits<st->minbits){st->minbits=bits;st->minU=U;} }
  if(g>st->maxg || (g==st->maxg && bits<st->maxgbits)){st->maxg=g;st->maxgbits=bits;st->maxgU=U;}
  u128 rd = (r < D-r)? r : D-r;
  long double d = (long double)rd/(long double)D;
  if(d<st->mind || (d==st->mind && bits<st->mindbits)){st->mind=d;st->mindr=rd;st->mindD=D;st->mindbits=bits;st->mindU=U;}
  /* walk the orbit: residue of N(sigma^k w) mod |D| */
  u128 best=rd; int bk=0; u128 x=r;
  /* exact orbit point |x_k| = q + x/D ; distance to the NONZERO integers (the 0 fixed point excluded) */
  int neg = (Dsign[U]<0); u128 q = N / D;
  u128 b1 = q ? rd : D-r; u128 b1q=q; int b1k=0;
  for(int k=1;k<L;k++){ int c=(bits>>k)&1;  /* letter w_{k-1} = a[k] */
    if(c){ x=x*(u128)M; u128 a=0; while(x>=D){ x-=D; a++; } q = neg ? q*(u128)M + a - 1 : q*(u128)M + a + 1; }
    if(q&1){ q=(q-1)>>1; x=(x>>1)+(D>>1)+1; } else { q>>=1; x>>=1; }   /* (qD+x)/2, D odd */
    u128 xd=(x<D-x)?x:D-x; if(xd<best){best=xd;bk=k;}
    u128 x1 = q ? xd : D-x; if(x1<b1){b1=x1;b1k=k;b1q=q;} }
  long double o1=(long double)b1/(long double)D;
  if(o1<st->o1 || (o1==st->o1 && bits<st->o1bits)){st->o1=o1;st->o1r=b1;st->o1D=D;st->o1q=b1q;st->o1bits=bits;st->o1U=U;st->o1k=b1k;}
  long double od=(long double)best/(long double)D;
  if(od<st->od || (od==st->od && bits<st->odbits)){st->od=od;st->odr=best;st->odD=D;st->odbits=bits;st->odU=U;st->odk=bk;}
}
static St *cur(void){ return S; }
static void gen(St *base, int t, int p, uint64_t bits, u128 N, int U){
  if(t>L){ if(p==L) leaf(&base[Dsign[U]>0?0:1], bits, N, U); return; }
  int prev = (bits>>(t-p))&1;  /* a[t-p]; a[0]=0 (bit0 never set) */
  if(prev){ gen(base,t+1,p,bits|(1ULL<<t), N*(u128)M + ((u128)1<<(t-1)), U+1); }
  else { gen(base,t+1,p,bits,N,U);
         gen(base,t+1,t,bits|(1ULL<<t), N*(u128)M + ((u128)1<<(t-1)), U+1); }
}
typedef struct {int t,p,U; uint64_t bits; u128 N;} Task;
static Task *T; static size_t nT, capT; static int DEP;
static void coll(int t,int p,uint64_t bits,u128 N,int U){
  if(t>DEP || t>L){ if(nT==capT){capT=capT?capT*2:1024;T=realloc(T,capT*sizeof(Task));}
    T[nT++] = (Task){t,p,U,bits,N}; return; }
  int prev=(bits>>(t-p))&1;
  if(prev) coll(t+1,p,bits|(1ULL<<t),N*(u128)M+((u128)1<<(t-1)),U+1);
  else { coll(t+1,p,bits,N,U); coll(t+1,t,bits|(1ULL<<t),N*(u128)M+((u128)1<<(t-1)),U+1); }
}
static void initst(St*s){memset(s,0,sizeof(St)); s->minD=~(u128)0; s->mind=10.0L; s->od=10.0L; s->o1=10.0L;}
int main(int argc,char**argv){
  M=atoi(argv[1]); int L0=atoi(argv[2]), L1=atoi(argv[3]);
  if(L1>62 || (double)L1*__builtin_log2((double)(2*M)) > 127.0){fprintf(stderr,"L too large for u128 N\n");return 4;} int nth=atoi(argv[5]);
  FILE*ff=fopen(argv[4],"r"); int a,b,k;
  while(fscanf(ff,"%d %d %d",&a,&b,&k)==3){ nf[a][b]=k; for(int i=0;i<k;i++){char ps[64];int e; if(fscanf(ff,"%63s %d",ps,&e)!=2) return 2; u128 p=0; for(char*c=ps;*c;c++) p=p*10+(*c-'0'); fp[a][b][i]=p; fe[a][b][i]=e;} }
  fclose(ff); omp_set_num_threads(nth);
  S = malloc(sizeof(St)*2*nth);
  for(L=L0; L<=L1; L++){
    u128 two=(u128)1<<L; u128 mp=1;
    for(int U=0;U<=L;U++){ if(U) mp*=M; if(two>mp){Dabs[U]=two-mp;Dsign[U]=1;} else {Dabs[U]=mp-two;Dsign[U]=-1;}
      /* factor table check */ u128 P=1; for(int i=0;i<nf[L][U];i++) for(int e=0;e<fe[L][U][i];e++) P*=fp[L][U][i];
      if(P!=Dabs[U]){fprintf(stderr,"factor mismatch L=%d U=%d\n",L,U);return 3;} }
    for(int i=0;i<2*nth;i++) initst(&S[i]);
    DEP = L>18 ? L-14 : 0; nT=0; coll(1,1,0,0,0);
    #pragma omp parallel for schedule(dynamic,1)
    for(size_t i=0;i<nT;i++){ St*base=&S[2*omp_get_thread_num()]; gen(base,T[i].t,T[i].p,T[i].bits,T[i].N,T[i].U); }
    for(int side=0;side<2;side++){
      St R; initst(&R);
      for(int th=0;th<nth;th++){ St*s=&S[2*th+side];
        R.cnt+=s->cnt; R.nint+=s->nint; R.ngcd1+=s->ngcd1;
        if(s->minD<R.minD){R.minD=s->minD;R.mincnt=s->mincnt;R.minbits=s->minbits;R.minU=s->minU;}
        else if(s->minD==R.minD && s->cnt) { R.mincnt+=s->mincnt; if(s->minbits<R.minbits){R.minbits=s->minbits;R.minU=s->minU;} }
        if(s->maxg>R.maxg || (s->maxg==R.maxg && s->maxgbits<R.maxgbits)){R.maxg=s->maxg;R.maxgbits=s->maxgbits;R.maxgU=s->maxgU;}
        if(s->mind<R.mind || (s->mind==R.mind && s->mindbits<R.mindbits)){R.mind=s->mind;R.mindr=s->mindr;R.mindD=s->mindD;R.mindbits=s->mindbits;R.mindU=s->mindU;}
        if(s->od<R.od || (s->od==R.od && s->odbits<R.odbits)){R.od=s->od;R.odr=s->odr;R.odD=s->odD;R.odbits=s->odbits;R.odU=s->odU;R.odk=s->odk;}
        if(s->o1<R.o1 || (s->o1==R.o1 && s->o1bits<R.o1bits)){R.o1=s->o1;R.o1r=s->o1r;R.o1D=s->o1D;R.o1q=s->o1q;R.o1bits=s->o1bits;R.o1U=s->o1U;R.o1k=s->o1k;}
        for(int j=0;j<s->ni;j++){ printf("INT %d %c %llu %d ",L,side?'N':'P',(unsigned long long)s->ibits[j],s->iU[j]); pr128(stdout,s->iN[j]); printf(" "); pr128(stdout,Dabs[s->iU[j]]); printf("\n"); }
      }
      printf("STAT %d %c %llu %llu ",L,side?'N':'P',(unsigned long long)R.cnt,(unsigned long long)R.nint);
      if(R.minD==~(u128)0) printf("- 0 0 0 "); else { pr128(stdout,R.minD); printf(" %llu %llu %d ",(unsigned long long)R.mincnt,(unsigned long long)R.minbits,R.minU); }
      pr128(stdout,R.maxg); printf(" %llu %d ",(unsigned long long)R.maxgbits,R.maxgU);
      if(R.mind>9) printf("- - 0 0 "); else { pr128(stdout,R.mindr); printf(" "); pr128(stdout,R.mindD); printf(" %llu %d ",(unsigned long long)R.mindbits,R.mindU); }
      printf("%llu ",(unsigned long long)R.ngcd1);
      if(R.od>9) printf("- - 0 0 0\n"); else { pr128(stdout,R.odr); printf(" "); pr128(stdout,R.odD); printf(" %llu %d %d\n",(unsigned long long)R.odbits,R.odU,R.odk); }
      printf("NZ %d %c ",L,side?'N':'P'); if(R.o1>9) printf("- - - 0 0 0\n"); else { pr128(stdout,R.o1r); printf(" "); pr128(stdout,R.o1D); printf(" "); pr128(stdout,R.o1q); printf(" %llu %d %d\n",(unsigned long long)R.o1bits,R.o1U,R.o1k); }
    }
    fflush(stdout);
  }
  return 0;
}
