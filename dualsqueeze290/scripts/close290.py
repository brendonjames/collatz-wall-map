"""Close the canonical triples that are NEW at order R (not already present at order R-1).
usage: python3 -I close290.py R q worker nworkers   -> raw/close_R{R}_q{q}_w{worker}.json"""
import sys, os, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, HERE); sys.path.insert(0, '/mnt/project-files/complexity284/scripts')
import common284 as C
from dedup290 import count
R, q, w, nw = map(int, sys.argv[1:5])
_, _, can, _ = count(R, q)
_, _, can0, _ = count(R - 1, q)
new = sorted(k for k in can if k not in can0)
mine = new[w::nw]
pool = C.harvest(3_000_000)
t0 = time.time(); res = dict(R=R, q=q, worker=w, n_new=len(new), n_mine=len(mine), closed=0, open=[], kinds={}, maxJ=0, maxK=0)
for i, k in enumerate(mine):
    cert = C.sieve_two_power(k[0], k[1], k[2], pool)
    if cert is None:
        res['open'].append(list(k)); continue
    assert C.verify_cert(k[0], k[1], k[2], cert, pool), k
    res['closed'] += 1; res['kinds'][cert['kind']] = res['kinds'].get(cert['kind'], 0) + 1
    res['maxJ'] = max(res['maxJ'], cert['J']); res['maxK'] = max(res['maxK'], cert['K'])
    if i % 5000 == 0:
        print(f'w{w}: {i}/{len(mine)} {time.time()-t0:.0f}s', flush=True)
res['seconds'] = time.time() - t0
json.dump(res, open(os.path.join(RAW, f'close_R{R}_q{q}_w{w}.json'), 'w'))
print('done', res['closed'], len(res['open']), res['seconds'], flush=True)
