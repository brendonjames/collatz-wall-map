/* E2: enumerate every B_{3,2} word with exponents (Kb,U): letters H y/2, S (3y+1)/4,
   L (9y+5)/8, l (9y+9)/8; C' = 3^u C + c 2^{Kb so far}.  Periodic point x(W) = C/D.
   Tape of x = C/D = tape walk from r = -C mod D (r -> r/2 mod D, bit = r odd).
   mode T: D small -> full coset table; reports exact density stats over ALL words.
   mode F: cofactor filter c: report only words with C = 0 mod c (candidates whose
           reduced denominator divides D/c), printing word and C mod D.
   usage: e2dfs429 T Kb U  |  e2dfs429 F Kb U c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static int Kb,U; static uint64_t D,cf,cfs[64];static int ncf;static uint64_t ncand,nsp2;static double minr2=2;static char minw2[400]; static char mode; static char w[400];
static uint32_t *cid; static uint32_t *cm,*cd; static uint64_t ncos;
static uint64_t nwords,nsparse,nvs,nint; static double sumrho; static double minrho=2; static char minw[400]; static uint64_t minC;
static uint64_t p3[200];
static void leaf(int len,uint64_t C){nwords++;w[len]=0;
 if(mode=='T'){uint64_t r=(D-C%D)%D; if(r==0){ /* integer point */ nint++; printf("INTEGER %s C=%lu\n",w,C); return;}
  uint32_t id=cid[r]; double rho=(double)cm[id]/cd[id]; sumrho+=rho;
  if(5*cm[id]<cd[id])nsparse++; if(rho<0.0783)nvs++;
  if(rho<minrho){minrho=rho;strcpy(minw,w);minC=C;}}
 else{ for(int i=0;i<ncf;i++) if(C%cfs[i]==0){ ncand++;
     uint64_t a=C,b=D;while(b){uint64_t t=a%b;a=b;b=t;} uint64_t g=a?a:D, Dp=D/g; uint64_t r=(Dp-(C/g)%Dp)%Dp;
     if(r==0){printf("INTEGER %s\n",w);return;}
     uint64_t r0=r;long d=0,m=0;do{d++;if(r&1){m++;r=(r+Dp)>>1;}else r>>=1;}while(r!=r0&&d<100000);
     double rho=(double)m/d; if(rho<minr2){minr2=rho;strcpy(minw2,w);}
     if(5*m<d){nsp2++;printf("SPARSE %s Dp=%lu ones=%ld period=%ld\n",w,Dp,m,d);}
     return;} }}
static void dfs(int len,int k,int u,uint64_t C,uint64_t p2){
 if(k==Kb&&u==U){leaf(len,C);return;}
 int rk=Kb-k,ru=U-u;
 /* remaining letters must satisfy: ru = s+2l, rk = h+2s+3l, h,s,l>=0 */
 /* H */ if(rk-1>=2*ru - (ru/2) && rk-1>=0){ /* feasibility: need rk-1 >= 2ru - floor(ru/2) */
   w[len]='H'; dfs(len+1,k+1,u,C,(u128)p2*2%D);}
 if(ru>=1&&rk-2>=2*(ru-1)-((ru-1)/2)){w[len]='S';dfs(len+1,k+2,u+1,(uint64_t)(((u128)C*3+p2)%D),(u128)p2*4%D);}
 if(ru>=2&&rk-3>=2*(ru-2)-((ru-2)/2)){
   uint64_t b=(uint64_t)((u128)C*9%D);
   w[len]='L';dfs(len+1,k+3,u+2,(uint64_t)((b+(u128)p2*5)%D),(u128)p2*8%D);
   w[len]='l';dfs(len+1,k+3,u+2,(uint64_t)((b+(u128)p2*9)%D),(u128)p2*8%D);}
}
int main(int c,char**v){mode=v[1][0];Kb=atoi(v[2]);U=atoi(v[3]);
 u128 t=1;for(int i=0;i<Kb;i++)t*=2; u128 s=1;for(int i=0;i<U;i++)s*=3; D=(uint64_t)(t-s);
 if(mode=='F'){ncf=c-4;for(int i=0;i<ncf;i++)cfs[i]=strtoull(v[4+i],0,10);}
 if(mode=='T'){cid=malloc(sizeof(uint32_t)*D);memset(cid,255,sizeof(uint32_t)*D);
  cm=malloc(4*D/2+64);cd=malloc(4*D/2+64);ncos=0;
  for(uint64_t r0=1;r0<D;r0++){if(cid[r0]!=0xffffffffu)continue;uint64_t r=r0;uint32_t d=0,m=0;
   do{cid[r]=ncos;d++;if(r&1){m++;r=(r+D)>>1;}else r>>=1;}while(r!=r0);cm[ncos]=m;cd[ncos]=d;ncos++;}}
 dfs(0,0,0,0,1%D);
 if(mode=='T')printf("PAIR %d %d D=%lu cosets=%lu words=%lu integer_pts=%lu mean_rho=%.6f sparse(<1/5)=%lu below0.0783=%lu min_rho=%.6f word=%s C=%lu\n",Kb,U,D,ncos,nwords,nint,sumrho/(nwords-nint),nsparse,nvs,minrho,minw,minC);
 else printf("PAIR %d %d D=%lu ncof=%d words=%lu candidates=%lu sparse=%lu min_rho_candidates=%.6f word=%s\n",Kb,U,D,ncf,nwords,ncand,nsp2,minr2,minw2);
 return 0;}
