import sys, time; sys.path.insert(0,'/tmp/b313'); import r3engine as E
for c,n,R in ((4087,12,3),(23549,13,3),(2423,13,4)):
    E.CM[0]=c; E.COSET_CACHE.clear()
    x=c*2**n; tr=[]
    while x: tr.append(x%3); x//=3
    assert 2 not in tr
    signs=[(+1 if i%2==0 else -1) for i in range(2*R-1)]
    res=[]
    for k in range(4, len(tr)):
        bits=tuple(tr[:k+1]); Es=E.boundaries(list(bits)); cc=len(Es)
        if cc>=2*R-1: res.append((k,'small')); continue
        ns,mod=E.nclass(bits); st={}
        alive,surv=E.sieve(Es, signs[cc:], ns, mod, stats=st)
        res.append((k, 'alive' if alive else 'DEAD', st.get(432,st.get(144,st.get(72)))))
    print(f'{c}*2^{n} trits {"".join(map(str,tr))} R={R}:', res, flush=True)
