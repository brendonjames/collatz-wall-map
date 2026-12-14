"""Build 290 E2: resume #406 weight 12 from Build 287's open leaves with a smaller base (L = 54) and a lens lift.
usage: python3 -I w12_290.py TIMELIMIT_S"""
import sys, os, time, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, fiber_run, mult_order
from math import lcm
TL = float(sys.argv[1]); W = 12
POOL = harvest(5 * 10 ** 6)
for l in (39367, 52489, 17497, 139969, 487):
    POOL.setdefault(l, (mult_order(2, l), mult_order(3, l)))
src = json.load(open('/mnt/project-files/lens287/raw/w12_cert287.json'))
leaves = sorted(((k, tuple(E)) for k, E in src["open"]), key=lambda x: -len(x[1]))  # fewest free exponents first
TAG = ''
if len(sys.argv) > 2:   # optional: explicit leaves as JSON [[k, [E...]], ...] and an output tag
    leaves = [(k, tuple(E)) for k, E in json.loads(sys.argv[2])]; TAG = sys.argv[3]
out = []; cert = []; still = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
def base_engine(Lb, k):
    P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= k)
    Jb = 2 + vp(Lb, 2) if vp(Lb, 2) >= 1 else 0
    while True:
        try: return MEngine(P, Jb, Lb, POOL), P, Jb
        except ValueError: P = P[:-1]
def extras_for(Lb, base_P, Lx, k, cap_bits=61):
    ex = sorted((l for l, (o2, o3) in POOL.items() if Lx % o3 == 0 and Lb % o3 != 0 and vp(o2, 3) <= k), reverse=True)
    out_, M = [], 1
    for l in ex:
        if (M * l).bit_length() <= cap_bits: out_.append(l); M *= l
    return out_
t0 = time.time()
log(f'resuming {len(leaves)} open weight-12 leaves from lens287/raw/w12_cert287.json')
for k, E in leaves:
    r = W - 1 - len(E); K = 1 + sum(3 ** e for e in E)
    done = False
    for Lb, Lx in ((54, 162), (54, 1458), (162, 1458), (54, 4374)):
        if time.time() - t0 > TL: break
        e, P, Jb = base_engine(Lb, k)
        ex = extras_for(Lb, P, Lx, k)
        if not ex: continue
        Jx = Jb
        try:
            n, st = fiber_run(e, ex, Jx, Lx, K, k, r, cap=300000)
        except MemoryError:
            MEngine._cache.clear(); continue
        if sum(a.nbytes for v in MEngine._cache.values() for a in v if hasattr(a, 'nbytes')) > 6e9: MEngine._cache.clear()
        tag = f'level {k} E={list(E)} free {r}: base L={Lb} ({len(P)} primes, 2^{e.bits()}, J={Jb}) + {len(ex)} extras (Lx={Lx})'
        if n == 0:
            cert.append(dict(k=k, E=list(E), L=Lb, primes=P, J=Jb, extras=ex, Lx=Lx, stats=st))
            log(f'DEAD  {tag}: base survivors {st["survivors"]}, lifted 0  [{time.time()-t0:.0f}s]'); done = True; break
        else:
            log(f'  try {tag}: {st}  [{time.time()-t0:.0f}s]')
    if not done:
        still.append((k, list(E))); log(f'OPEN  level {k} E={list(E)} free {r}')
log(f'weight 12 resume: {len(cert)} of {len(leaves)} leaves killed, {len(still)} open; {time.time()-t0:.0f}s')
json.dump(dict(W=12, resumed_from='lens287/raw/w12_cert287.json', cert=cert, open=still), open(os.path.join(RAW, f'w12_resume290{TAG}.json'), 'w'), indent=1)
open(os.path.join(RAW, f'w12_resume290{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
