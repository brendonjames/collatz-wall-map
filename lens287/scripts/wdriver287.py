"""Build 287 E2 driver (from Build 285): lens-prime ladder extras, incremental certificate saves.
Build 285 E2 driver: depth-first level refinement with the two-key MITM engine.
usage: python3 -I wdriver285.py W KMAX TIMELIMIT_S [CAP]"""
import sys, os, time, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, patterns, fiber_run, mult_order
from math import lcm
W = int(sys.argv[1]); KMAX = int(sys.argv[2]); TL = float(sys.argv[3])
CAP = int(sys.argv[4]) if len(sys.argv) > 4 else 32 * 10 ** 6
RAW = os.path.join(HERE, '..', 'raw')
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
POOL = harvest(5 * 10 ** 6)
LENS = [8503057, 19131877, 57395629, 258280327, 86093443, 11337409, 102036673]
for l in LENS: POOL[l] = (mult_order(2, l), mult_order(3, l))
LS = [4, 6, 8, 12, 16, 18, 24, 27, 32, 36, 48, 54, 64, 72, 81, 96, 108, 144, 162, 216, 243, 324, 486]

_menu = {}
def menu(k, r):
    key = (k, r)
    if key in _menu: return _menu[key]
    h = (r + 1) // 2
    cands = []
    for L in LS:
        if r and math.comb(L + h - 1, h) > CAP: continue
        P = [l for l, (o2, o3) in POOL.items() if L % o3 == 0 and vp(o2, 3) <= k]
        if not P: continue
        J = 2 + vp(L, 2) if vp(L, 2) >= 1 else 0
        # keep total modulus within two keys: drop largest primes if needed
        P.sort()
        while True:
            try:
                e = MEngine(P, J, L, POOL); break
            except ValueError:
                P = P[:-1]
        bits = e.bits()
        need = math.log2(math.comb(L + r - 1, r)) if r else 0
        if bits < need + 2: continue
        A2 = max([vp(POOL[l][0], 2) for l in P] + [1])
        cost = (math.comb(L + h - 1, h) if r else 1) * 2 ** (A2 - 1)
        cands.append((cost, L, tuple(P), J))
    cands.sort()
    _menu[key] = cands
    return cands

def cache_guard():
    tot = sum(sum(a.nbytes for a in v if hasattr(a, 'nbytes')) for v in MEngine._cache.values())
    if tot > 9 * 10 ** 9: MEngine._cache.clear()

EXTRAS = [[487, 139969, 17497, 52489], [139969, 17497, 52489], [472393, 629857, 139969],
          [8503057, 39367, 52489], [19131877, 39367, 52489], [57395629, 19131877, 487], [258280327, 39367, 52489], [86093443, 39367, 487],
          [139969], [487, 139969], [17497], [139969, 17497], [52489], [139969, 52489], [1459], [2917], [487]]
for l in (39367,):
    if l not in POOL: POOL[l] = (mult_order(2, l), mult_order(3, l))
DEEP = {472393, 8503057, 19131877, 57395629, 258280327, 86093443}
def fiber_menu(k, r):
    h = (r + 1) // 2; r1 = r // 2
    out = []
    for Lb in (162, 324, 81):
        if math.comb(Lb + h - 1, h) > CAP: continue
        P = sorted(l for l, (o2, o3) in POOL.items() if Lb % o3 == 0 and vp(o2, 3) <= min(k, 4))
        Jb = 2 + vp(Lb, 2)
        while True:
            try: e = MEngine(P, Jb, Lb, POOL); break
            except ValueError: P = P[:-1]
        if e.bits() < math.log2(math.comb(Lb + r - 1, r)) + 6: continue
        for ex in EXTRAS:
            if any(l not in POOL or vp(POOL[l][0], 3) > k for l in ex): continue
            Lx = Lb
            for l in ex: Lx = lcm(Lx, POOL[l][1])
            f = Lx // Lb
            if f ** max(r1, r - r1) > (2 * 10 ** 8 if DEEP & set(ex) else 12 * 10 ** 6): continue
            out.append((Lb, tuple(P), Jb, tuple(ex), Lx))
    return out

cert = []; open_leaves = []; t0 = time.time()
def save():
    json.dump({'W': W, 'cert': cert, 'open': open_leaves, 'partial': True}, open(os.path.join(RAW, f'w{W}_cert287_partial.json'), 'w'), indent=1)
    open(os.path.join(RAW, f'w{W}_run287_partial.txt'), 'w').write('\n'.join(out) + '\n')
PLAIN_TRIES = 2
def solve(E, k, depth=0):
    K = 1 + sum(3 ** e for e in E); r = W - 1 - len(E)
    if r < 0: return True
    tries = 0
    for cost, L, P, J in menu(k, r):
        if time.time() - t0 > TL: break
        if cost > 4 * 10 ** 6: tries += 1
        if tries > PLAIN_TRIES: break
        e = MEngine(list(P), J, L, POOL)
        try:
            a = e.alive(K, r, k)
        except MemoryError:
            MEngine._cache.clear(); continue
        cache_guard()
        if a == 0:
            cert.append(dict(kind='plain', k=k, E=list(E), primes=list(P), J=J, L=L, bits=e.bits()))
            log(f'{"  " * depth}DEAD  level {k} {E} free {r}: L={L} J={J} {len(P)} primes, M~2^{e.bits()}   [{time.time() - t0:.0f}s]')
            save(); return True
    if k >= 4 and r >= 2:
        for (Lb, P, Jb, ex, Lx) in fiber_menu(k, r):
            if time.time() - t0 > TL: break
            e = MEngine(list(P), Jb, Lb, POOL)
            n, st = fiber_run(e, list(ex), Jb, Lx, K, k, r)
            cache_guard()
            if n == 0:
                cert.append(dict(kind='fiber', k=k, E=list(E), primes=list(P), J=Jb, L=Lb, extras=list(ex), Lx=Lx, bits=e.bits(), stats=st))
                log(f'{"  " * depth}DEAD  level {k} {E} free {r}: FIBER base L={Lb} ({len(P)} primes, 2^{e.bits()}) + extras {list(ex)} (Lx={Lx}); '
                    f'base survivors {st["survivors"]}, lifted 0   [{time.time() - t0:.0f}s]')
                save(); return True
    if k >= KMAX or time.time() - t0 > TL:
        open_leaves.append((k, list(E))); save(); log(f'{"  " * depth}OPEN  level {k} {E} free {r}'); return False
    log(f'{"  " * depth}refine level {k} {E} free {r} -> level {k + 1}')
    ok1 = solve(E, k + 1, depth + 1)
    ok2 = solve(E + (k + 1,), k + 1, depth + 1) if len(E) < W - 1 else True
    return ok1 and ok2

if __name__ == '__main__':
    allok = True
    for E in patterns(W, 2):
        if len(E) <= W - 1: allok &= solve(E, 2)
    log(f'weight {W}: {"ALL PATTERNS DEAD" if allok else "OPEN LEAVES: " + str(open_leaves)}; certificate rows {len(cert)}; time {time.time() - t0:.0f}s')
    json.dump({'W': W, 'cert': cert, 'open': open_leaves}, open(os.path.join(RAW, f'w{W}_cert287.json'), 'w'), indent=1)
    open(os.path.join(RAW, f'w{W}_run287.txt'), 'w').write('\n'.join(out) + '\n')
