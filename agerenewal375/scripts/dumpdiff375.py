import sys
from fractions import Fraction as Fr
P,S=9,3
def load(fn):
    d={}
    for ln in open(fn):
        f=ln.split(); t=int(f[1]); e1=int(f[2]); e2=int(f[3]); H=int(f[4],16)
        base=P**e1*(2**S)**e2*H
        L=Fr(base)+Fr(int(f[5],16),2**(S*int(f[6]))); R=Fr(base)+Fr(int(f[7],16),2**(S*int(f[8])))
        d.setdefault(t,[]).append((L,R,ln.strip()))
    return d
a=load('d7.txt'); b=load('d128.txt')
for t in sorted(a):
    A=sorted(a[t]); B=sorted(b[t])
    sa=set((x[0],x[1]) for x in A); sb=set((x[0],x[1]) for x in B)
    print(t,len(A),len(B),'onlyB7',len(sa-sb),'onlyB128',len(sb-sa))
    for x in A:
        if (x[0],x[1]) not in sb: print(' B7 only:',x[2][:60],'...', 'width', float(x[1]-x[0]), 'Lfrac',float(x[0]%1),'Rfrac',float(x[1]%1))
    for x in B:
        if (x[0],x[1]) not in sa: print(' B128 only:',x[2][:60],'...', 'width', float(x[1]-x[0]), 'Lfrac',float(x[0]%1),'Rfrac',float(x[1]%1))
