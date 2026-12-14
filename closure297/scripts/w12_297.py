"""Build 297 E2: finish #406 weight 12 from Build 290's 7 open leaves.
Engine: Build 285's two-key meet-in-the-middle (mitm285.MEngine) and fibered lift (fiber_run), unchanged.
New here: smaller fiber bases (L_b = 36, 48, 54) with lifts to 108/144/162/324/1458, and depth-first refinement of
the shallow leaves (a level-k leaf E splits into E at level k+1 and E + (k+1,) at level k+1).
usage: python3 -I w12_297.py TIMELIMIT_S 'JSON [[k, [E...]], ...]' TAG
"""
import sys, os, time, math, json
from math import lcm
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, fiber_run, mult_order
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
TL = float(sys.argv[1]); LEAVES = [(k, tuple(E)) for k, E in json.loads(sys.argv[2])]; TAG = sys.argv[3]
W = 12; CAP = 6 * 10 ** 7
POOL = harvest(5 * 10 ** 6)
for l in (39367, 52489, 17497, 139969, 487, 472393, 629857, 8503057, 19131877, 57395629, 86093443, 258280327, 11337409, 102036673):
    POOL.setdefault(l, (mult_order(2, l), mult_order(3, l)))
out = []; cert = []; open_leaves = []; t0 = time.time()
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
def save(final=False):
    json.dump(dict(W=W, tag=TAG, cert=cert, open=open_leaves, final=final), open(os.path.join(RAW, f'w12_297_{TAG}.json'), 'w'), indent=1)
    open(os.path.join(RAW, f'w12_297_{TAG}.txt'), 'w').write('\n'.join(out) + '\n')
def cache_guard():
    tot = sum(sum(a.nbytes for a in v if hasattr(a, 'nbytes')) for v in MEngine._cache.values())
    if tot > 3.5e9: MEngine._cache.clear()

_eng = {}
def base_engine(Lb, k):
    key = (Lb, min(k, 12))
    if key in _eng: return _eng[key]
    P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= k)
    Jb = 2 + vp(Lb, 2) if vp(Lb, 2) >= 1 else 0
    while True:
        try: e = MEngine(P, Jb, Lb, POOL); break
        except ValueError: P = P[:-1]
    _eng[key] = (e, P, Jb); return _eng[key]
def extras_for(Lb, Lx, k, cap_bits=61):
    ex = sorted((l for l, (o2, o3) in POOL.items() if Lx % o3 == 0 and Lb % o3 != 0 and vp(o2, 3) <= k), reverse=True)
    res, M = [], 1
    for l in ex:
        if (M * l).bit_length() <= cap_bits: res.append(l); M *= l
    return res
PLANS = [(36, 108), (48, 144), (54, 162), (36, 324), (54, 1458), (48, 96), (108, 324), (162, 1458)]

def try_leaf(k, E):
    K = 1 + sum(3 ** e for e in E); r = W - 1 - len(E)
    if r == 0:
        e, P, Jb = base_engine(54, k)
        a = e.alive(K, 0, k)
        if a == 0:
            cert.append(dict(kind='plain', k=k, E=list(E), L=54, primes=P, J=Jb)); return True
        return False
    h = (r + 1) // 2
    for Lb, Lx in PLANS:
        if time.time() - t0 > TL: return False
        if math.comb(Lb + h - 1, h) > CAP: continue
        e, P, Jb = base_engine(Lb, k)
        if e.bits() < math.log2(math.comb(Lb + r - 1, r)) - 4: continue
        ex = extras_for(Lb, Lx, k, cap_bits=61 - Jb)
        if not ex:
            # plain run
            try: a = e.alive(K, r, k)
            except MemoryError: MEngine._cache.clear(); continue
            cache_guard()
            if a == 0:
                cert.append(dict(kind='plain', k=k, E=list(E), L=Lb, primes=P, J=Jb, bits=e.bits()))
                log(f'DEAD  level {k} {list(E)} free {r}: plain L={Lb} ({len(P)} primes, 2^{e.bits()})  [{time.time()-t0:.0f}s]'); return True
            continue
        if (Lx // Lb) ** ((r + 1) // 2) > 3 * 10 ** 7: continue
        try:
            n, st = fiber_run(e, ex, Jb, Lx, K, k, r, cap=300000)
        except MemoryError:
            MEngine._cache.clear(); continue
        if n is None:
            log(f'   overflow level {k} {list(E)} L={Lb}->{Lx}: {st}'); continue
        cache_guard()
        if n == 0:
            cert.append(dict(kind='fiber', k=k, E=list(E), L=Lb, primes=P, J=Jb, extras=ex, Lx=Lx, bits=e.bits(), stats=st))
            log(f'DEAD  level {k} {list(E)} free {r}: base L={Lb} ({len(P)} primes, 2^{e.bits()}) + {len(ex)} extras (Lx={Lx}); '
                f'base survivors {st["survivors"]}, lifted 0  [{time.time()-t0:.0f}s]'); return True
        log(f'   try level {k} {list(E)} L={Lb}->{Lx}: {st}  [{time.time()-t0:.0f}s]')
    return False

def solve(k, E, depth, kmax):
    r = W - 1 - len(E)
    if r < 0: return True
    # a leaf is only worth a run once some lens is usable: level >= 6 or few free exponents
    if (k >= 6 or r <= 6) and try_leaf(k, E):
        save(); return True
    if time.time() - t0 > TL or k >= kmax:
        open_leaves.append((k, list(E))); log(f'{"  " * depth}OPEN  level {k} {list(E)} free {r}'); save(); return False
    log(f'{"  " * depth}refine level {k} {list(E)} free {r} -> level {k + 1}')
    a = solve(k + 1, E, depth + 1, kmax)
    b = solve(k + 1, E + (k + 1,), depth + 1, kmax) if len(E) < W - 1 else True
    return a and b

ok = True
for k, E in LEAVES:
    ok &= solve(k, E, 0, 20)
log(f'{TAG}: {"ALL DEAD" if ok else "OPEN LEAVES " + str(open_leaves)}; rows {len(cert)}; {time.time()-t0:.0f}s')
save(final=True)
