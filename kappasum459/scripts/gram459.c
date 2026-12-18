/* Build 459 E1: k = 8 worst-case unit sweep of the grouped pairing CS_r at j = 2, 3 (low and top groupings), 406's definitions:
     V_t(B0) = e((alpha a B0 - 3^k alpha h a^2 B0^2) / N) G'_t,  W_t(g) = sum_{B0 in g} V_t(B0),
     D = sum_t (sum_g |W_t(g)|^2)^2,  Tr = sum_{g,g'} |sum_t conj W_t(g) W_t(g')|^2,  CS = sum_A0 2^r sqrt(Tr)/12^k,  FL = sum_A0 2^r sqrt(D)/12^k.
   Orbit reduction: everything is invariant under alpha -> -alpha (conjugation; 406).  ORB = 6 also folds alpha -> alpha (1 + c 3^(2k-2))
   (the cube roots of unity mod N): checked to reproduce 406's k = 7 sweep for low j = 2, 3 and top j = 2, but NOT top j = 3
   (406: 0.6575149 at 789872; the 6-orbit sweep finds only 0.6559843), so top rows need ORB = 2.
   Real SoA arrays (float), one alpha per OpenMP iteration.
   usage: gram459 k lo hi ORB            (alpha in [lo, hi), smallest member of each ORB-orbit)
          gram459 k list FILE             (every alpha listed in FILE, no orbit folding) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64; typedef __int128 i128;
static u64 inv(u64 a, u64 m){ i128 t=0,nt=1,r=m,nr=a%m; while(nr){i128 q=r/nr,x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x;} if(t<0)t+=m; return (u64)t; }
static u64 mulm(u64 a, u64 b, u64 m){ return (u64)((i128)a*b%m); }
int main(int argc,char**argv){
  int k=atoi(argv[1]); int LIST = !strcmp(argv[2],"list"); u64 lo=0, hi=0; int ORB=2; u64 *AL=NULL; u64 NL=0;
  if (LIST){ FILE *f=fopen(argv[3],"r"); u64 x; AL=malloc(8*1000000); while(fscanf(f,"%llu",&x)==1) AL[NL++]=x; fclose(f); lo=0; hi=NL; }
  else { lo=strtoull(argv[2],0,10); hi=strtoull(argv[3],0,10); ORB=atoi(argv[4]); }
  u64 N=1; for(int i=0;i<2*k-1;i++) N*=3; u64 M=1; for(int i=0;i<k-1;i++) M*=3; u64 P3k=M*3; int T=(int)M, n0=1<<(k-1);
  u64 w3=1; for(int i=0;i<2*k-2;i++) w3*=3; u64 om1=1+w3, om2=1+2*w3;   /* cube roots of 1 mod N */
  float *EC=malloc(4*N), *ES=malloc(4*N); for(u64 x=0;x<N;x++){ double a=2*M_PI*(double)x/(double)N; EC[x]=(float)cos(a); ES[x]=(float)sin(a); }
  u64 *B0=malloc(8*n0), *B0s=malloc(8*n0); u64 p3[40]; p3[0]=1; for(int i=1;i<40;i++) p3[i]=p3[i-1]*3;
  for(int b=0;b<n0;b++){ u64 x=0; for(int i=0;i<k-1;i++) if(b>>i&1) x+=p3[i]; B0[b]=x; B0s[b]=mulm(x,x,M); }
  u64 *ai[2]; for(int A=0;A<2;A++){ ai[A]=malloc(8*T); for(int t=0;t<T;t++) ai[A][t]=inv(A+1+3*(u64)t,N); }
  u64 h=inv(2,M); double norm=pow(12.0,k);
  int JS[2]={2,3};
  double mx[2][2]={{0}}, mxFL[2][2]={{0}}, mxR[2][2]={{0}}; u64 amx[2][2]={{0}}, amR[2][2]={{0}}; u64 cnt=0;
  #pragma omp parallel
  { float *VR=malloc(4*(size_t)T*n0), *VI=malloc(4*(size_t)T*n0), *WR=malloc(4*(size_t)T*32), *WI=malloc(4*(size_t)T*32);
    double lmx[2][2]={{0}}, lFL[2][2]={{0}}, lR[2][2]={{0}}; u64 lamx[2][2]={{0}}, lamR[2][2]={{0}}, lcnt=0;
    #pragma omp for schedule(dynamic,64)
    for(u64 ii=lo; ii<hi; ii++){ u64 al = LIST ? AL[ii] % N : ii; if(al%3==0) continue;
      if(!LIST){ u64 o[6]={al, mulm(al,om1,N), mulm(al,om2,N)}; o[3]=N-o[0]; o[4]=N-o[1]; o[5]=N-o[2];
        int canon=1; if(ORB==2){ if(o[3]<al) canon=0; } else { for(int i=1;i<6;i++) if(o[i]<al){canon=0;break;} } if(!canon) continue; }
      lcnt++;
      double CS[2][2]={{0}}, FL[2][2]={{0}}, Rm[2][2]={{0}};
      for(int A=0;A<2;A++){
        for(int t=0;t<T;t++){ u64 a=ai[A][t]; u64 u=mulm(al,a,N); u64 am=a%M; u64 w=mulm(mulm(mulm(al%M,h,M),am,M),am,M);
          u64 uk=u%P3k; double gr=1, gi=0; for(int i=0;i<k-1;i++){ u64 x=(mulm(uk,p3[i],P3k))*M; double c=1+EC[x], s=ES[x]; double nr=gr*c-gi*s; gi=gr*s+gi*c; gr=nr; }
          float *vr=VR+(size_t)t*n0, *vi=VI+(size_t)t*n0;
          for(int b=0;b<n0;b++){ u64 lin=mulm(u,B0[b],N); u64 qd=(mulm(w,B0s[b],M))*P3k; u64 x=(lin+N-qd)%N; double c=EC[x], s=ES[x]; vr[b]=(float)(c*gr-s*gi); vi[b]=(float)(c*gi+s*gr); } }
        for(int q=0;q<2;q++) for(int jj=0;jj<2;jj++){ int j=JS[jj], r=k-1-j, ng=1<<r;
          double D=0;
          for(int t=0;t<T;t++){ float *wr=WR+(size_t)t*ng, *wi=WI+(size_t)t*ng, *vr=VR+(size_t)t*n0, *vi=VI+(size_t)t*n0; memset(wr,0,4*ng); memset(wi,0,4*ng);
            for(int b=0;b<n0;b++){ int g = q==0 ? (b&(ng-1)) : (b>>j); wr[g]+=vr[b]; wi[g]+=vi[b]; }
            double s=0; for(int g=0;g<ng;g++) s+=(double)wr[g]*wr[g]+(double)wi[g]*wi[g]; D+=s*s; }
          double Tr=0;
          for(int g=0;g<ng;g++) for(int g2=g;g2<ng;g2++){ double sr=0, si=0;
            for(int t=0;t<T;t++){ float ar=WR[(size_t)t*ng+g], ai_=WI[(size_t)t*ng+g], br=WR[(size_t)t*ng+g2], bi=WI[(size_t)t*ng+g2]; sr+=ar*br+ai_*bi; si+=ar*bi-ai_*br; }
            double m=sr*sr+si*si; Tr+=(g==g2)?m:2*m; }
          CS[q][jj]+=ng*sqrt(Tr)/norm; FL[q][jj]+=ng*sqrt(D)/norm; if(Tr/D>Rm[q][jj]) Rm[q][jj]=Tr/D; } }
      for(int q=0;q<2;q++) for(int jj=0;jj<2;jj++){ if(CS[q][jj]>lmx[q][jj]){lmx[q][jj]=CS[q][jj];lamx[q][jj]=al;} if(FL[q][jj]>lFL[q][jj]) lFL[q][jj]=FL[q][jj];
        if(Rm[q][jj]>lR[q][jj]){lR[q][jj]=Rm[q][jj];lamR[q][jj]=al;} } }
    #pragma omp critical
    { cnt+=lcnt; for(int q=0;q<2;q++) for(int jj=0;jj<2;jj++){ if(lmx[q][jj]>mx[q][jj]){mx[q][jj]=lmx[q][jj];amx[q][jj]=lamx[q][jj];} if(lFL[q][jj]>mxFL[q][jj]) mxFL[q][jj]=lFL[q][jj];
        if(lR[q][jj]>mxR[q][jj]){mxR[q][jj]=lR[q][jj];amR[q][jj]=lamR[q][jj];} } } }
  if(LIST) printf("k %d list %s: %llu alphas\n",k,argv[3],cnt); else printf("k %d range [%llu,%llu) ORB %d canonical units %llu\n",k,lo,hi,ORB,cnt);
  for(int q=0;q<2;q++) for(int jj=0;jj<2;jj++) printf("%s j=%d maxCS %.10f a %llu maxFL %.10f maxTr/D %.6f a %llu\n",q?"top":"low",JS[jj],mx[q][jj],amx[q][jj],mxFL[q][jj],mxR[q][jj],amR[q][jj]);
  return 0; }
