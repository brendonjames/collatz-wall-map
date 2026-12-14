/* Build 406 E2 full unit sweep: for every unit alpha in [lo, hi) (alpha and N - alpha give conjugate V, so the sweep covers alpha < N/2),
   A0 in {1,2}, kind in {low, top}, j = 1..min(4, k-1) bundled trits (r = k-1-j groups-trits):
     W_t(g) = sum_{B0 in g} V_t(B0),  D = sum_t (sum_g |W_t(g)|^2)^2  (grouped t-diagonal),  Tr = sum_{g,g'} |sum_t conj W_t(g) W_t(g')|^2
     CS = sum_A0 2^r sqrt(Tr),  FL = sum_A0 2^r sqrt(D)  (diagonal floor), both / 12^k.
   V_t(B0) = e((alpha a B0 - 3^k alpha h a^2 B0^2) / N) G'_t (the factored form, lib406.py), table lookup of e(x/N).
   Prints per (kind, j): max CS (alpha), min CS, max FL, min FL, max and min of Tr/D (per A0), and the top 8 alphas by CS.
   usage: gram406 k lo hi */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <stdint.h>
typedef unsigned long long u64; typedef __int128 i128;
static u64 inv(u64 a, u64 m){ i128 t=0,nt=1,r=m,nr=a%m; while(nr){i128 q=r/nr,x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x;} if(t<0)t+=m; return (u64)t; }
int main(int argc,char**argv){
  int k=atoi(argv[1]); u64 lo=strtoull(argv[2],0,10), hi=strtoull(argv[3],0,10);
  u64 N=1; for(int i=0;i<2*k-1;i++) N*=3; u64 M=1; for(int i=0;i<k-1;i++) M*=3; u64 P3k=M*3; int T=(int)M, n0=1<<(k-1);
  double complex *E=malloc(sizeof(double complex)*N); for(u64 x=0;x<N;x++) E[x]=cexp(2*M_PI*I*(double)x/(double)N);
  u64 *B0=malloc(8*n0), *B0s=malloc(8*n0); u64 p3[32]; p3[0]=1; for(int i=1;i<32;i++) p3[i]=p3[i-1]*3;
  for(int b=0;b<n0;b++){ u64 x=0; for(int i=0;i<k-1;i++) if(b>>i&1) x+=p3[i]; B0[b]=x; B0s[b]=(u64)((i128)x*x%M); }
  u64 *ai[2]; for(int A=0;A<2;A++){ ai[A]=malloc(8*T); for(int t=0;t<T;t++) ai[A][t]=inv(A+1+3*(u64)t,N); }
  u64 h=inv(2,M);
  double complex *V=malloc(sizeof(double complex)*T*n0), *W=malloc(sizeof(double complex)*T*n0);
  int J=k-1<4?k-1:4;
  /* stats per kind(2) x j(5) */
  double mxCS[2][5]={{0}}, mnCS[2][5], mxFL[2][5]={{0}}, mnFL[2][5], mxR[2][5]={{0}}, mnR[2][5]; u64 aCS[2][5]={{0}},aFL[2][5]={{0}},aR[2][5]={{0}},amCS[2][5]={{0}};
  double top8[2][5][8]={{{0}}}; u64 top8a[2][5][8]={{{0}}};
  for(int q=0;q<2;q++)for(int j=0;j<5;j++){mnCS[q][j]=1e300;mnR[q][j]=1e300;mnFL[q][j]=1e300;}
  double norm=pow(12.0,k); u64 cnt=0;
  for(u64 al=lo; al<hi; al++){ if(al%3==0) continue; cnt++;
    double CS[2][5]={{0}}, FL[2][5]={{0}}, Rmax[2][5]={{0}}, Rmin[2][5]; for(int q=0;q<2;q++)for(int j=0;j<5;j++)Rmin[q][j]=1e300;
    for(int A=0;A<2;A++){
      for(int t=0;t<T;t++){ u64 a=ai[A][t]; u64 u=(u64)((i128)al*a%N); u64 w=(u64)((i128)al*h%M*(a%M)%M*(a%M)%M);
        u64 uk=u%P3k; double complex G=1; for(int i=0;i<k-1;i++){ u64 x=(u64)((i128)uk*p3[i]%P3k)*M; G*=1+E[x%N]; }
        for(int b=0;b<n0;b++){ u64 lin=(u64)((i128)u*B0[b]%N); u64 qd=(u64)((i128)w*B0s[b]%M)*P3k; u64 x=(lin+N-qd%N)%N; V[(size_t)t*n0+b]=E[x]*G; } }
      for(int q=0;q<2;q++) for(int j=1;j<=J;j++){ int r=k-1-j, ng=1<<r;
        for(int t=0;t<T;t++){ double complex *w=W+(size_t)t*ng, *v=V+(size_t)t*n0; for(int g=0;g<ng;g++) w[g]=0;
          for(int b=0;b<n0;b++){ int g = q==0 ? (b&(ng-1)) : (b>>j); w[g]+=v[b]; } }
        double D=0; for(int t=0;t<T;t++){ double s=0; for(int g=0;g<ng;g++){ double complex z=W[(size_t)t*ng+g]; s+=creal(z)*creal(z)+cimag(z)*cimag(z);} D+=s*s; }
        double Tr=0; for(int g=0;g<ng;g++) for(int g2=g;g2<ng;g2++){ double complex s=0; for(int t=0;t<T;t++) s+=conj(W[(size_t)t*ng+g])*W[(size_t)t*ng+g2];
            double m=creal(s)*creal(s)+cimag(s)*cimag(s); Tr+= (g==g2)?m:2*m; }
        CS[q][j]+=ng*sqrt(Tr)/norm; FL[q][j]+=ng*sqrt(D)/norm; double R=Tr/D; if(R>Rmax[q][j])Rmax[q][j]=R; if(R<Rmin[q][j])Rmin[q][j]=R; }
    }
    for(int q=0;q<2;q++) for(int j=1;j<=J;j++){
      if(CS[q][j]>mxCS[q][j]){mxCS[q][j]=CS[q][j];aCS[q][j]=al;} if(CS[q][j]<mnCS[q][j]){mnCS[q][j]=CS[q][j];amCS[q][j]=al;}
      if(FL[q][j]>mxFL[q][j]){mxFL[q][j]=FL[q][j];aFL[q][j]=al;} if(FL[q][j]<mnFL[q][j]) mnFL[q][j]=FL[q][j];
      if(Rmax[q][j]>mxR[q][j]){mxR[q][j]=Rmax[q][j];aR[q][j]=al;} if(Rmin[q][j]<mnR[q][j]) mnR[q][j]=Rmin[q][j];
      double c=CS[q][j]; if(c>top8[q][j][7]){ int p=7; while(p>0&&top8[q][j][p-1]<c){top8[q][j][p]=top8[q][j][p-1];top8a[q][j][p]=top8a[q][j][p-1];p--;} top8[q][j][p]=c; top8a[q][j][p]=al; } }
  }
  printf("k %d range [%llu,%llu) units %llu\n",k,lo,hi,cnt);
  for(int q=0;q<2;q++) for(int j=1;j<=J;j++){
    printf("%s j=%d maxCS %.10f a %llu minCS %.10f a %llu maxFL %.10f a %llu maxTr/D %.6f a %llu minTr/D %.6f minFL %.10f top8",q?"top":"low",j,mxCS[q][j],aCS[q][j],mnCS[q][j],amCS[q][j],mxFL[q][j],aFL[q][j],mxR[q][j],aR[q][j],mnR[q][j],mnFL[q][j]);
    for(int p=0;p<8;p++) printf(" %llu:%.8f",top8a[q][j][p],top8[q][j][p]); printf("\n"); }
  return 0; }
