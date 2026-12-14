import sys; sys.path.insert(0,'/tmp/b313'); import r3engine as E
bits=tuple([1,1,1]+[0]*14); Es=E.boundaries(list(bits)); ns,mod=E.nclass(bits)
ALL=list(E.PRIMES)
for cut in (4,5,6,12):
    E.PRIMES=[p for p in ALL if p['v3']<=cut]; E.COSET_CACHE.clear(); st={}
    a,s=E.sieve(Es,[-1,1,-1,1],ns,mod,stats=st)
    print(f'primes with 3-depth <= {cut} ({len(E.PRIMES)}): alive={a}', {k:v[0] for k,v in st.items()}, 'sample', None if s is None else s[:3].tolist(), flush=True)
