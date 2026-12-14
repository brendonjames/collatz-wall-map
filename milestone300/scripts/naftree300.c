/* Build 300: post-seam overrun of y0 = 2^(3m+2) - 9 on B_{3,2}.
   After m proved L' steps, y0 lands on x = 4*9^m - 9.  The relay of x for n steps depends only on
   x mod 2^(3n+3); we carry x mod 2^128 (u128 wraps) and track the number of valid low bits.
   Output: histogram of overrun ell(x), first m reaching each overrun, first m reaching each handoff count.
   usage: naftree300 M   (scans m = 1..M)                                                            */
#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
typedef unsigned __int128 u128;
#define NMAX 48
static u128 pw(u128 b, unsigned long long e){ u128 r=1; while(e){ if(e&1) r*=b; b*=b; e>>=1;} return r; }
int main(int argc,char**argv){
  unsigned long long M = strtoull(argv[1],0,10);
  long long hist[NMAX]={0}, hh[NMAX]={0};
  unsigned long long firstn[NMAX], firsth[NMAX]; int bad=0;
  for(int i=0;i<NMAX;i++){ firstn[i]=~0ULL; firsth[i]=~0ULL; }
  int T = omp_get_max_threads();
  #pragma omp parallel
  {
    long long lh[NMAX]={0}, lhh[NMAX]={0}; unsigned long long lfn[NMAX], lfh[NMAX]; int lbad=0;
    for(int i=0;i<NMAX;i++){ lfn[i]=~0ULL; lfh[i]=~0ULL; }
    int t = omp_get_thread_num();
    unsigned long long lo = 1 + (M/T)*t, hi = (t==T-1)? M : (M/T)*(t+1);
    u128 p = pw(9, lo);
    for(unsigned long long m=lo; m<=hi; m++, p*=9){
      u128 x = 4*p - 9; int valid = 128, n = 0, h = 0, last = -1;
      while(1){
        if(valid < 3){ lbad++; break; }
        int r = (int)(x & 7);
        if(r==3 || r==7){
          int c = (r==7);
          if(last>=0 && c!=last) h++;
          last = c; x = (9*x + (c?9:5)) >> 3; valid -= 3; n++;
        } else break;
      }
      if(n<NMAX){ lh[n]++; if(m<lfn[n]) lfn[n]=m; }
      if(h<NMAX){ lhh[h]++; if(m<lfh[h]) lfh[h]=m; }
    }
    #pragma omp critical
    { for(int i=0;i<NMAX;i++){ hist[i]+=lh[i]; hh[i]+=lhh[i]; if(lfn[i]<firstn[i]) firstn[i]=lfn[i]; if(lfh[i]<firsth[i]) firsth[i]=lfh[i]; } bad+=lbad; }
  }
  printf("M %llu unresolved %d\n", M, bad);
  for(int i=0;i<NMAX;i++) if(hist[i]) printf("OVERRUN %d count %lld first_m %llu\n", i, hist[i], firstn[i]);
  for(int i=0;i<NMAX;i++) if(hh[i]) printf("HANDOFF %d count %lld first_m %llu\n", i, hh[i], firsth[i]);
  return 0;
}
