import sys, time, itertools; sys.path.insert(0,'/mnt/project-files/emptycell281/scripts')
from pinsieve281 import Sieve, patterns
W=int(sys.argv[1]) if len(sys.argv)>1 else 8
cands={2:[([5,73],4),([7,73],3),([5,7,73],5),([5,13,73],5),([7,13,19,73],5),([5,7,13,37,73],4),([5,7,13,19,73],6),([5,13,37,73,109],5),([5,7,13,17,73],6)],
       5:[([13],0),([73],3),([73],4),([5],3),([3889],0),([109,3889],0),([13,109,3889],0),([13,73],4),([5,73],4),([7,73,163],4),([13,73,3889],4),([5,13,73,163],4),([7,13,73,2593],4),([5,7,13,73,163],5)],
       6:[([487,13],0),([487,37,163],3),([487,13,73],4),([487,5,13],4),([487,7,73,163],5),([1459,13,73],4),([487,13,73,163],5)],
       8:[([487,13,73],4),([17497,13],0),([13,73,2593,487],4),([39367,13],3),([52489,13],0),([17497,73,13],4)],
       11:[([13,73],4),([472393,13],0),([39367,13,73],4)]}
levels=[2,5,6,8,11]
alive=[()]; prev=0; t0=time.time(); cert=[]
for k in levels:
    nxt=[]
    for E in alive:
        for F in patterns(W,k,E,prev+1):
            K=1+sum(3**e for e in F); r=W-1-len(F); dead=None
            for P,J in cands[k]:
                try: S=Sieve(P,J,k)
                except AssertionError: continue
                if S.M>4*10**7 and r>5: continue
                if S.M>=2**62: continue
                if r>=4 and S.M>4*10**7 and S.L>700: continue
                if S.count(K,r)==0: dead=(P,J); break
            if dead: cert.append((k,F,dead[0],dead[1]))
            else: nxt.append(F)
    print(f'level {k}: alive {len(nxt)}: {nxt[:30]}', round(time.time()-t0,1), flush=True)
    alive=nxt; prev=k
    if not alive: break
print('certificate entries',len(cert))
