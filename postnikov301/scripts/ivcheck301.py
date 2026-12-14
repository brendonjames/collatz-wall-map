import sys; sys.path.insert(0,'/mnt/project-files/postnikov301/scripts')
import numpy as np, math, time
from mpmath import iv, mpf
iv.dps=30
exec(open('/mnt/project-files/postnikov301/scripts/postnikov301.py').read().split("if __name__")[0])
n,r,N=6,mpf('2.8'),200
t=time.time()
best=iv.mpf(0)
edges=[mpf(i)/(2*N) for i in range(N+1)]
bestv=0
for c in range(N):
    a,b=edges[c],edges[c+1]; tot=iv.mpf(0)
    for w in range(3**n):
        p=iv.mpf(1)
        for tt in range(1,n+1):
            x=iv.mpf([ (w+a)/3**tt, (w+b)/3**tt ])
            cz=iv.cos(iv.pi*x)
            m=max(abs(cz.a),abs(cz.b))
            if math.floor(float(x.b))>=math.ceil(float(x.a)): m=mpf(1)
            p*=iv.mpf(2*m)
        tot+=p**r
    if tot.b>bestv: bestv=tot.b
print('interval sup bound S_6 <=',bestv, f'{time.time()-t:.0f}s')
import builtins
_out=open('/mnt/project-files/postnikov301/raw/ivcheck_scratch.txt','w')
print('float-margin S_6 <=', Hsup(6, 2.8, N=200)[0])
