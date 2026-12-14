/* Build 281 helper: exhaustive scans for B_{3,2} (return map R) and 3x+1 (T).
 * Exact integer arithmetic (unsigned/signed __int128 with overflow guards).
 * Usage:  relay281 b32 N     positive starts 1..N-1 under R (relay audit, convergence by descent,
 *                             one-step recharge, handoff jumps)
 *         relay281 neg N     negative starts -1..-(N-1) under R (convergence to 0, -5, -9)
 *         relay281 t3 N      3x+1 T map, odd/even starts 1..N-1 (ghost -1 runs, fuel before descent)
 * R (Build 236 table): even y -> y/2; y=1,5 mod 8 -> (3y+1)/4; y=3 mod 8 -> (9y+5)/8; y=7 mod 8 -> (9y+9)/8.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef __int128 i128;
static const i128 LIM = ((i128)1) << 120;

static int v2(i128 z){ if(z==0) return 999; int c=0; if(z<0) z=-z; while(!(z&1)){z>>=1;c++;} return c; }
static int mod8(i128 y){ i128 r = y % 8; if(r<0) r+=8; return (int)r; }
/* branch: 0=H (D), 1=S (UD), 2=L (UUD, ghost -5), 3=L' (UUC, ghost -9) */
static int branch(i128 y){ int r=mod8(y); if(!(r&1)) return 0; if(r==1||r==5) return 1; if(r==3) return 2; return 3; }
static i128 R(i128 y){
  switch(branch(y)){
    case 0: return y/2;
    case 1: return (3*y+1)/4;
    case 2: return (9*y+5)/8;
    default: return (9*y+9)/8;
  }
}
static void pr128(FILE*f, i128 x){ char b[64]; int n=0; int neg=x<0; if(neg) x=-x; if(x==0){fputs("0",f);return;} while(x>0){b[n++]='0'+(int)(x%10); x/=10;} if(neg) fputc('-',f); while(n--) fputc(b[n],f); }

static void run_b32(long N){
  long fail_run=0, fail_exit=0, fail_fuel=0, n_runs=0, n_hand=0, n_hand_r[3]={0,0,0};
  long maxbinge=0, maxbinge_x=0; long maxhand=0, maxhand_x=0;
  double max_over=-1e9; long max_over_x=0; int max_over_len=0;   /* binge length - log2(x)/3 */
  long maxlong_before=0, maxlong_x=0; double maxlong_ratio=0; long maxlong_ratio_x=0;
  long maxstop=0, maxstop_x=0; double maxexc=0; long maxexc_x=0;
  int maxrech=-99; long maxrech_x=0; int maxrech_br=-1; int rech_by_branch[4]={-99,-99,-99,-99}; long rech_x[4]={0,0,0,0};
  double maxdphi=-1e9; long maxdphi_x=0; const double A=0.06, B=0.06;
  long hist_binge[64]; memset(hist_binge,0,sizeof hist_binge);
  long bad=0;
  for(long x=1;x<N;x++){
    i128 y=x;
    /* one-step recharge */
    { i128 z=R(y); int d = (v2(z+5)+v2(z+9)) - (v2(y+5)+v2(y+9)); int b=branch(y);
      if(d>maxrech){maxrech=d;maxrech_x=x;maxrech_br=b;}
      if(d>rech_by_branch[b]){rech_by_branch[b]=d;rech_x[b]=x;}
      double dphi = log2((double)z) - log2((double)y) + A*(v2(z+5)-v2(y+5)) + B*(v2(z+9)-v2(y+9));
      if(dphi>maxdphi){maxdphi=dphi;maxdphi_x=x;}
    }
    /* binge from x: consecutive long steps, with relay audit */
    { i128 w=x; int len=0, hand=0; int b=branch(w);
      while(b>=2){
        i128 g = (b==2)? -5 : -9; int V=v2(w-g); int m=V/3, r=V%3; n_runs++;
        /* run on this ghost must last exactly m steps */
        for(int i=0;i<m;i++){ if(branch(w)!=b){fail_run++;break;} w=R(w); }
        len+=m;
        int nb=branch(w);
        if(r==0 && nb!=0) fail_exit++;
        if(r==1 && nb!=1) fail_exit++;
        if(r==2){ if(nb!=5-b) fail_exit++; else {
            /* handoff: exit = 4*9^m*u + g ; fuel on new ghost g' */
            i128 gp = (b==2)? -9 : -5; i128 q=(w-g)/4; /* = 9^m u, odd */
            int Vn=v2(w-gp); int pred = (b==2)? 2+v2(q+1) : 2+v2(q-1);
            if(Vn!=pred) fail_fuel++;
            int um4 = (int)(((q%4)+4)%4);
            if(b==2 && um4==1 && Vn!=3) fail_fuel++;
            if(b==3 && um4==3 && Vn!=3) fail_fuel++;
            n_hand++; hand++; } }
        n_hand_r[r]++;
        if(r!=2) break;
        b=branch(w);
        if(w>LIM){bad++;break;}
      }
      if(len<64) hist_binge[len]++;
      if(len>maxbinge){maxbinge=len;maxbinge_x=x;}
      if(hand>maxhand){maxhand=hand;maxhand_x=x;}
      double over = len - log2((double)x)/3.0;
      if(len>0 && over>max_over){max_over=over;max_over_x=x;max_over_len=len;}
    }
    /* stopping: iterate until below x (cycles 1 and {7,9} special) */
    if(x==1||x==7) continue;
    { i128 w=x; long t=0, nl=0; double ex=0;
      while(w>=x){ int b=branch(w); if(b>=2) nl++; w=R(w); t++; double e=log2((double)w)-log2((double)x); if(e>ex) ex=e;
        if(w>LIM||t>100000){bad++;break;} }
      if(t>maxstop){maxstop=t;maxstop_x=x;}
      if(nl>maxlong_before){maxlong_before=nl;maxlong_x=x;}
      double rr = nl/log2((double)x); if(x>1000 && rr>maxlong_ratio){maxlong_ratio=rr;maxlong_ratio_x=x;}
      if(ex>maxexc){maxexc=ex;maxexc_x=x;}
    }
  }
  printf("B32 positive scan 1..%ld\n", N-1);
  printf("all starts descend below themselves (hence reach {1} or {7,9} by induction): %s (bad=%ld)\n", bad?"NO":"YES", bad);
  printf("relay audit: ghost runs=%ld, run-length failures=%ld, exit-residue failures=%ld, handoff-fuel failures=%ld\n", n_runs, fail_run, fail_exit, fail_fuel);
  printf("run exits by r=V mod 3: r0(even)=%ld r1(UD)=%ld r2(handoff)=%ld ; handoffs=%ld\n", n_hand_r[0],n_hand_r[1],n_hand_r[2],n_hand);
  printf("longest binge from a start: %ld long steps at x=%ld (log2 x/3=%.3f)\n", maxbinge, maxbinge_x, log2((double)maxbinge_x)/3);
  printf("most handoffs in one binge: %ld at x=%ld\n", maxhand, maxhand_x);
  printf("max binge overrun len - log2(x)/3: %.3f at x=%ld (len %d)\n", max_over, max_over_x, max_over_len);
  printf("binge length histogram (starts):"); for(int i=0;i<=maxbinge && i<64;i++) printf(" %d:%ld",i,hist_binge[i]); printf("\n");
  printf("max steps to first descent: %ld at x=%ld\n", maxstop, maxstop_x);
  printf("max long steps before first descent: %ld at x=%ld; max ratio longsteps/log2x (x>1000): %.4f at x=%ld\n", maxlong_before, maxlong_x, maxlong_ratio, maxlong_ratio_x);
  printf("max excursion before descent: %.4f bits at x=%ld\n", maxexc, maxexc_x);
  printf("one-step recharge max d[v2(y+5)+v2(y+9)] = %d at x=%ld (branch %d)\n", maxrech, maxrech_x, maxrech_br);
  for(int b=0;b<4;b++) printf("  branch %d (%s): max recharge %d at x=%ld\n", b, b==0?"H":b==1?"S":b==2?"L":"L'", rech_by_branch[b], rech_x[b]);
  printf("one-step dPhi max (alpha=beta=0.06) = %.4f at x=%ld\n", maxdphi, maxdphi_x);
}

static void run_neg(long N){
  long to0=0,to5=0,to9=0,bad=0;
  for(long x=1;x<N;x++){
    i128 y=-(i128)x; long t=0;
    while(1){ if(y==0){to0++;break;} if(y==-5){to5++;break;} if(y==-9){to9++;break;}
      y=R(y); t++; if(t>100000||y< -LIM){bad++;break;} }
  }
  printf("B32 negative scan -1..-%ld: ->0 %ld, ->-5 %ld, ->-9 %ld, unresolved %ld\n", N-1, to0,to5,to9,bad);
}

static void run_t3(long N){
  long maxups=0,maxups_x=0; double maxr=0; long maxr_x=0; long maxst=0,maxst_x=0; long bad=0;
  long maxrun=0,maxrun_x=0; long hd[64]; memset(hd,0,sizeof hd); long nexit=0, fail=0;
  for(long x=2;x<N;x++){
    i128 y=x; long t=0, u=0;
    if(x&1){ int r=v2(y+1); if(r>maxrun){maxrun=r;maxrun_x=x;}
      /* ghost -1 climb: r ups then exit 3^r*u-1 even; D-count = v2(exit) */
      i128 w=y; for(int i=0;i<r;i++){ if(!(w&1)){fail++;break;} w=(3*w+1)/2; }
      if(w&1) fail++; else { int dcount=v2(w); if(dcount<64) hd[dcount]++; nexit++; }
    }
    while(y>=x){ if(y&1){y=(3*y+1)/2;u++;} else y/=2; t++; if(t>100000||y>LIM){bad++;break;} }
    if(u>maxups){maxups=u;maxups_x=x;}
    double rr=u/log2((double)x); if(x>1000&&rr>maxr){maxr=rr;maxr_x=x;}
    if(t>maxst){maxst=t;maxst_x=x;}
  }
  printf("3x+1 scan 2..%ld: all descend below start: %s (bad=%ld)\n", N-1, bad?"NO":"YES", bad);
  printf("ghost -1 climbs: length = v2(x+1) verified, failures=%ld; longest climb %ld at x=%ld\n", fail, maxrun, maxrun_x);
  printf("forced halvings right after a climb exit (v2 of 3^r u - 1), counts over %ld odd starts:", nexit);
  for(int i=1;i<20;i++) printf(" %d:%ld",i,hd[i]); printf("\n");
  printf("max steps to first descent %ld at x=%ld; max ups before descent %ld at x=%ld; max ups/log2x (x>1000) %.4f at x=%ld\n", maxst,maxst_x,maxups,maxups_x,maxr,maxr_x);
}

int main(int argc,char**argv){
  if(argc<3){fprintf(stderr,"usage\n");return 1;}
  long N=atol(argv[2]);
  if(!strcmp(argv[1],"b32")) run_b32(N);
  else if(!strcmp(argv[1],"neg")) run_neg(N);
  else if(!strcmp(argv[1],"t3")) run_t3(N);
  return 0;
}
