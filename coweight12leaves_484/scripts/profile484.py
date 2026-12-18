# Build 484 P0 profile: cost split of one co-weight-12 top leaf on 399's split engine: side tables vs. per-class base search.
import os, sys, time, math, json
sys.dont_write_bytecode = True
os.environ.setdefault('SCO', '12')
sys.path.insert(0, '/mnt/project-files/shadowray399/scripts')
import numpy as np
import one_co399 as O
E = O.E; j = int(sys.argv[1]) if len(sys.argv) > 1 else 22
e = O.leng(); S = O.S; r = S - 1; h = (r + 1) // 2; g = r - h
T = sum(3 ** i for i in range(j + 1) if i != j) * pow(1, -1, 3 ** (j + 1)); n_res, n_mod = E.dlog2_mod_qpow(T, 3, j)
t = time.time(); cls = e.classes(n_res, n_mod); tc = time.time() - t
L0 = e.stages[0]; Mn = cls[0][1]; bp = e.base_primes(L0, Mn); Mb = 2 ** e.J
for p in bp: Mb *= p['G']
t = time.time(); vA, iA = E.side_values([(-2, h)], L0, Mb, e.q); tA = time.time() - t
t = time.time(); vB, iB = E.side_values([(-2, g)], L0, Mb, e.q); tB = time.time() - t
o = np.argsort(vA, kind='stable'); As = vA[o]
t = time.time()
for d in range(L0):
    qv = (5 - vB - pow(3, d, Mb)) % Mb; lo = np.searchsorted(As, qv, 'left')
tsearch = time.time() - t
res = dict(S=S, leaf=j, classes=len(cls), side_A=len(vA), side_B=len(vB), base_bits=round(math.log2(Mb), 1), t_classes=round(tc, 1), t_sideA=round(tA, 1), t_sideB=round(tB, 1),
           t_search_per_class=round(tsearch, 1), est_base_search_total=round(tsearch * len(cls), 0))
print(json.dumps(res))
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw', f'P0_profile_s{S}_leaf{j}.json'), 'w'), indent=1)
