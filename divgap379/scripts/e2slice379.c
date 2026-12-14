/* Build 379 E2: one (L,U) slice. Every word with U ones (or a uniform random sample), r = N(w) mod |D|.
   usage: e2slice379 m L U nsample seed p1 p2 ...   (nsample=0: exhaustive over all C(L,U) words)
   prints: words, words with r==0, distinct residues hit (exhaustive & |D|<2^31 only), per-prime divisibility counts,
           gcd-class histogram, nearest-to-0 residue (min(r,|D|-r)) among all words, and residue decile histogram. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static void pr(u128 x){char b[50];int i=49;b[i]=0;if(!x){putchar('0');return;}while(x){b[--i]='0'+(int)(x%10);x/=10;}fputs(b+i,stdout);}
static uint64_t s[2];
static uint64_t rnd(void){uint64_t x=s[0],y=s[1];s[0]=y;x^=x<<23;s[1]=x^y^(x>>17)^(y>>26);return s[1]+y;}
int main(int c,char**v){
  int m=atoi(v[1]),L=atoi(v[2]),U=atoi(v[3]); long long ns=atoll(v[4]); s[0]=atoll(v[5])*0x9E3779B97F4A7C15ULL+1; s[1]=0xdeadbeef12345ULL;
  int np=c-6; uint64_t P[16]; for(int i=0;i<np;i++) P[i]=strtoull(v[6+i],0,10);
  u128 two=(u128)1<<L, mp=1; for(int i=0;i<U;i++) mp*=m; u128 D= two>mp? two-mp : mp-two;
  uint8_t *bm=0; if(ns==0 && D<(1ULL<<31)) bm=calloc((size_t)D+1,1);
  long long words=0,zero=0,dist=0, pd[16]={0}, hist[10]={0}, gh[1<<8]={0}; u128 near=D; uint64_t nearw=0;
  uint64_t w = (U==64)?~0ULL:((1ULL<<U)-1);
  for(;;){
    uint64_t ww;
    if(ns){ if(words>=ns) break; /* random U-subset of L positions */ ww=0; int k=0; while(k<U){int p=rnd()%L; if(!((ww>>p)&1)){ww|=1ULL<<p;k++;}} }
    else { ww=w; if(ww>>L) break; }
    u128 N=0; for(int k=0;k<L;k++) if((ww>>k)&1) N=N*(u128)m+((u128)1<<k);
    u128 r=N%D; words++;
    if(r==0) zero++;
    if(bm){ uint64_t ri=(uint64_t)r; if(!bm[ri]) dist++; if(bm[ri]<255) bm[ri]++; }
    int cls=0; for(int i=0;i<np;i++) if(r%P[i]==0){pd[i]++; cls|=1<<i;} gh[cls&255]++;
    u128 rd = r<D-r? r: D-r; if(rd<near){near=rd;nearw=ww;}
    hist[(int)((r*10)/D)]++;
    if(!ns){ uint64_t t=w|(w-1); w=(t+1)|(((~t&-~t)-1)>>(__builtin_ctzll(w)+1)); }
  }
  printf("m=%d L=%d U=%d |D|=",m,L,U); pr(D); printf(" sign=%s mode=%s\n", two>mp?"+":"-", ns?"sample":"exhaustive");
  printf("words=%lld r==0: %lld\n",words,zero);
  if(bm){ printf("distinct residues hit=%lld of %llu (%.4f)\n",dist,(unsigned long long)D,(double)dist/(double)D);
    long long mh[9]={0}; for(uint64_t i=0;i<(uint64_t)D;i++){int k=bm[i]; mh[k>8?8:k]++;}
    printf("multiplicity histogram (residues hit k times, k=0..7,>=8):"); for(int i=0;i<9;i++) printf(" %lld",mh[i]); printf("\n"); }
  for(int i=0;i<np;i++) printf("p=%llu divides r: %lld (%.5f vs 1/p=%.5f)\n",(unsigned long long)P[i],pd[i],(double)pd[i]/words,1.0/P[i]);
  printf("gcd-class histogram (bitmask over primes):"); for(int i=0;i<(1<<np)&&i<256;i++) printf(" %d:%lld",i,gh[i]); printf("\n");
  printf("nearest residue to 0: "); pr(near); printf(" word_bits=%llu\n",(unsigned long long)nearw);
  printf("residue deciles:"); for(int i=0;i<10;i++) printf(" %lld",hist[i]); printf("\n");
  return 0;
}
