import sys, math; sys.path.insert(0,'/mnt/project-files/carrydeficit302/scripts')
import runsieve302 as rs
from runsieve302 import *
rs.LIFT2[0]=10
pool = harvest(3_000_000); Lx=2**8*3**7; Lb=576; R=3
for pat in sys.argv[1:]:
    bits=tuple(int(ch) for ch in pat); k=len(bits)-1
    J = min(10, 2 + vp(Lb, 2), math.floor(k * math.log2(3)) + 1)
    e=Engine(Lb,J,pick_primes(pool,Lb,k,J),Lx,pick_primes(pool,Lx,k,0,62,must=[257,17497,52489]),pool)
    Es=boundaries(list(bits)); c=len(Es); f=2*R-1-c; fp=(f+1)//2 if c%2==0 else f//2; fm=f-fp
    out=[]
    for cls in e.classes(bits,k):
        surv,over=e.base_survivors(Es,fp,fm,cls)
        for p,m in surv:
            if e.lift_alive(Es,cls,p,m): out.append((cls,p,m))
    print(pat,'Es',Es,'fp,fm',fp,fm,'lifted',len(out)); print('   ',out[:6])
