# Build 379: parse scanner output; regression vs 348 census; brute-force cross-check of every STAT field for small L
import sys
from math import gcd
from fractions import Fraction
def parse(fn):
    st={}; ints=[]; nz={}
    for line in open(fn):
        f=line.split()
        if f[0]=='STAT': st[(int(f[1]),f[2])]=f[3:]
        elif f[0]=='NZ': nz[(int(f[1]),f[2])]=f[3:]
        elif f[0]=='INT': ints.append((int(f[1]),f[2],int(f[3]),int(f[4]),int(f[5]),int(f[6])))
    parse.nz=nz
    return st,ints
def word(bits,L): return [(bits>>(t))&1 for t in range(1,L+1)]
def NU(w,m):
    N=0;U=0
    for k,c in enumerate(w):
        if c: N=m*N+2**k; U+=1
    return N,U
def is_least_rotation(w):
    s=''.join(map(str,w)); return all(s< s[i:]+s[:i] for i in range(1,len(s)))
def brute(m,L):
    out={}
    for side in 'PN': out[side]=dict(cnt=0,nint=0,minD=None,mincnt=0,maxg=1,mind=None,ngcd1=0,od=None,o1=None)
    for b in range(2**L):
        w=[(b>>i)&1 for i in range(L)]
        if not is_least_rotation(w): continue
        N,U=NU(w,m); D=2**L-m**U; side='P' if D>0 else 'N'; o=out[side]; o['cnt']+=1
        A=abs(D); r=N%A
        if r==0: o['nint']+=1; continue
        g=gcd(N,A); Dr=A//g
        if g>1: o['ngcd1']+=1
        if o['minD'] is None or Dr<o['minD']: o['minD'],o['mincnt']=Dr,1
        elif Dr==o['minD']: o['mincnt']+=1
        o['maxg']=max(o['maxg'],g)
        d=Fraction(min(r,A-r),A)
        if o['mind'] is None or d<o['mind']: o['mind']=d
        for k in range(L):
            wk=w[k:]+w[:k]; Nk,_=NU(wk,m); rk=Nk%A; dk=Fraction(min(rk,A-rk),A)
            assert A//gcd(Nk,A)==Dr   # P0.1 rotation invariance, checked on every rotation
            if o['od'] is None or dk<o['od']: o['od']=dk
            ax=Fraction(Nk,A); q=ax.numerator//ax.denominator; fr=ax-q
            d1 = (1-fr) if q==0 else min(fr,1-fr)
            if o['o1'] is None or d1<o['o1']: o['o1']=d1
    return out
def run_map(x,m,L,w):
    x0=x
    for c in w:
        if (x%2)!=c: return False
        x = (m*x+1)//2 if c else x//2
    return x==x0
if __name__=='__main__':
    m=int(sys.argv[1]); fn=sys.argv[2]; Lb=int(sys.argv[3])
    st,ints=parse(fn)
    Ls=sorted({k[0] for k in st})
    # primitive -> all-words census (348 counted every word of length 1..22, both primitive and repeated)
    pos=0
    for L in Ls:
        for d in Ls:
            if L%d==0: pos+=d*int(st[(d,'P')][0])
    intwords=sum(L for (L,s,b,U,N,D) in ints)
    print(f"m={m} L<= {max(Ls)}: positive-side words (all words, via divisor sum) = {pos}; integer primitive words = {intwords}")
    for (L,s,b,U,N,D) in ints:
        w=word(b,L); x = N//D if s=='P' else -(N//D)
        N2,U2=NU(w,m); assert (N2,U2)==(N,U)
        print(f"  INT L={L} side={s} word={''.join(map(str,w))} x0={x} map-verified={run_map(x,m,L,w)}")
    bad=0
    for L in range(1,Lb+1):
        bf=brute(m,L)
        for side in 'PN':
            f=st[(L,side)]; o=bf[side]
            ok = int(f[0])==o['cnt'] and int(f[1])==o['nint'] and int(f[13])==o['ngcd1']
            if o['minD'] is not None:
                ok &= int(f[2])==o['minD'] and int(f[3])==o['mincnt'] and int(f[6])==o['maxg']
                ok &= Fraction(int(f[9]),int(f[10]))==o['mind'] and Fraction(int(f[14]),int(f[15]))==o['od']
            z=parse.nz[(L,side)]
            if o['o1'] is not None: ok &= Fraction(int(z[0]),int(z[1]))==o['o1']
            if not ok: bad+=1; print("MISMATCH",L,side,f,o)
    print(f"brute-force cross-check L=1..{Lb}, both sides, all STAT fields: mismatches = {bad}")
