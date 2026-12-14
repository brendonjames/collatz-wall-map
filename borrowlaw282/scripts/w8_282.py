"""Build 282 E3.2: weight w (default 8) with the sumset engine; depth-first refinement with automatic prime menus.
usage: python3 -I w8_282.py W KMAX TIMELIMIT_S"""
import sys, os, time, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sieve282 import Engine, harvest, vp
W = int(sys.argv[1]) if len(sys.argv) > 1 else 8
KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 14
TL = float(sys.argv[3]) if len(sys.argv) > 3 else 3600
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
H = harvest(2 * 10**6, kmax=KMAX)
Ls = sorted({d for d in [3, 4, 6, 8, 12, 16, 18, 24, 27, 32, 36, 48, 54, 64, 72, 81, 96, 108, 144, 162, 216, 243, 288, 324, 432, 486, 648, 729, 972, 1296, 1458, 1944, 2187, 2916]})
SPARSE_LIMIT = 4 * 10**7; DENSE_CAP = 1 * 10**8
BUDGET = float(sys.argv[4]) if len(sys.argv) > 4 else 60
_menu = {}
def menu(k):
    if k in _menu: return _menu[k]
    cands = []
    for L in Ls:
        pool = [(l, o2, o3) for (l, o2, o3) in H if L % o3 == 0 and vp(o2, 3) <= k]
        if not pool: continue
        Jmax = 2 + vp(L, 2) if L % 2 == 0 else 0
        for J in sorted({0, min(Jmax, 3) if Jmax >= 3 else 0, Jmax}):
            # dense-sized and full-sized prime sets
            for cap in (DENSE_CAP, 2**61):
                P = []; M = 2**J
                # prefer primes whose order of 2 carries more 3s (3-adic separation), then smaller l
                for (l, o2, o3) in sorted(pool, key=lambda t: (-vp(t[1], 3), t[0])):
                    if M * l < cap: P.append(l); M *= l
                if not P: continue
                key = (tuple(sorted(P)), J)
                if key not in [c[0] for c in cands]: cands.append((key, L, M))
    _menu[k] = cands; return cands

def engines_for(k, r):
    res = []
    for (P, J), L, M in menu(k):
        e = Engine(list(P), J, k, dense_cap=DENSE_CAP)
        if not e.feasible(r, SPARSE_LIMIT): continue
        if r == 0: cost = 1
        elif e.M <= DENSE_CAP: cost = r * len(e.A) * e.M / 1e7
        else: cost = math.comb(len(e.A) + (r + 1)//2 - 1, (r + 1)//2) / 1e5
        res.append((cost, e))
    res.sort(key=lambda t: t[0])
    return [e for c, e in res]

def cache_guard():
    tot = sum(v.nbytes for v in Engine._cache.values())
    if tot > 5 * 10**9: Engine._cache.clear()

cert = []; open_leaves = []; t0 = time.time()
def solve(E, k, depth=0):
    """pattern E = exponents <= k (k = current level); try to kill, else refine"""
    K = 1 + sum(3**e for e in E); r = W - 1 - len(E)
    if r < 0: return True
    tp = time.time()
    for e in engines_for(k, r):
        if time.time() - t0 > TL or time.time() - tp > BUDGET: break
        try: a = e.alive(K, r)
        except MemoryError: Engine._cache.clear(); continue
        cache_guard()
        if a == 0:
            cert.append((k, E, sorted(int(x) for x in e.key[0]), e.key[1], e.L, e.M))
            log(f'{"  "*depth}DEAD  level {k} {E} free {r}: primes {list(e.key[0])} J={e.key[1]} L={e.L} M~2^{e.M.bit_length()}   [{time.time()-t0:.0f}s]')
            return True
    if k >= KMAX or time.time() - t0 > TL:
        open_leaves.append((k, E)); log(f'{"  "*depth}OPEN  level {k} {E} free {r}'); return False
    log(f'{"  "*depth}refine level {k} {E} free {r} -> level {k+1}')
    ok1 = solve(E, k + 1, depth + 1)
    ok2 = solve(E + (k + 1,), k + 1, depth + 1) if len(E) < W - 1 else True
    return ok1 and ok2

ok = solve((), 2) if False else None
# start at level 2 with all patterns at level 2
from sieve282 import patterns
allok = True
for E in patterns(W, 2):
    allok &= solve(E, 2)
log(f'weight {W}: {"ALL PATTERNS DEAD" if allok else "OPEN LEAVES: " + str(open_leaves)}; certificate rows {len(cert)}; time {time.time()-t0:.0f}s')
json.dump({'W': W, 'cert': cert, 'open': open_leaves}, open(os.path.join(HERE, '..', 'raw', f'w{W}_cert.json'), 'w'))
open(os.path.join(HERE, '..', 'raw', f'w{W}_run.txt'), 'w').write('\n'.join(out) + '\n')
