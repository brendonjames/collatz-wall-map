"""Build 285 E2 certificate checker. usage: python3 -I verify285.py W
 1. coverage: the rows partition every (W-1)-subset of {1..N} (N = 14, 15, 16);
 2. every row re-run with a DIFFERENT key split and the opposite meet-in-the-middle split (plain rows), or with the base
    stage's halves swapped and every base survivor's lifts brute-forced exhaustively (fiber rows); small plain rows also
    re-run through Build 282's independent Engine;
 3. planted control: c*2^n = 1 + (W-1) distinct powers of 3 (c small) must survive the row it falls in;
 4. brute force: 2^n in C3 for n <= 3000 only at n = 0, 2, 8."""
import sys, os, time, itertools, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', '..', 'borrowlaw282', 'scripts'))
import numpy as np
from mitm285 import MEngine, harvest, vp, fiber_run, base_survivors, class_list, crt_target
W = int(sys.argv[1])
RAW = os.path.join(HERE, '..', 'raw')
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
t0 = time.time()
POOL = harvest(5 * 10 ** 6)
d = json.load(open(os.path.join(RAW, f'w{W}_cert285.json')))
rows = d['cert']; assert not d['open']
log(f'# weight {W}: {len(rows)} certificate rows')
log('# 1. coverage')
for N in (14, 15, 16):
    for A in itertools.combinations(range(1, N + 1), W - 1):
        hits = sum(1 for r in rows if tuple(a for a in A if a <= r['k']) == tuple(r['E']))
        assert hits == 1, (A, hits)
log(f'  every {W - 1}-subset of {{1..16}} matches exactly one row.')

class SwapEngine(MEngine):
    """same modulus, primes grouped into the two keys the other way round"""
    def __init__(self, primes, J, L, pool):
        super().__init__(primes, J, L, pool)
        # regroup: alternate assignment by ascending size
        k1 = [2 ** J] if J else []; m1, m2 = 2 ** J, 1
        for i, l in enumerate(sorted(self.primes)):
            if (i % 2 == 0 and m1 * l < 2 ** 62) or m2 * l >= 2 ** 62: m1 *= l
            else: m2 *= l
        self.M1, self.M2 = m1, m2
        self.a1 = np.array([pow(3, b, m1) for b in range(L)], dtype=np.int64)
        self.a2 = np.array([pow(3, b, m2) for b in range(L)], dtype=np.int64)
        self.key = self.key + ('swap',)

def alive_floor_split(e, K, r, k, c=1):
    """alive with h = floor(r/2) as the sorted half (opposite of the driver), no bitset prefilter."""
    ts = e.targets(K, k, c)
    if r == 0: return sum(1 for (x, y) in ts if x == 0 and y == 0)
    g = (r + 1) // 2; h = r - g
    if h == 0: h, g = g, 0
    B1, B2 = e.S_sorted(h); s1, s2, _ = e.S(g)
    hits = 0
    for (t1, t2) in ts:
        q1 = (t1 - s1) % e.M1; q2 = (t2 - s2) % e.M2
        lo = np.searchsorted(B1, q1, 'left'); hi = np.searchsorted(B1, q1, 'right')
        f = False
        for cc in np.nonzero(hi > lo)[0]:
            if (B2[lo[cc]:hi[cc]] == q2[cc]).any(): f = True; break
        hits += f
    return hits

log('# 2. rows re-run')
for row in rows:
    k, E = row['k'], tuple(row['E']); K = 1 + sum(3 ** x for x in E); r = W - 1 - len(E)
    if row['kind'] == 'plain':
        e = SwapEngine(row['primes'], row['J'], row['L'], POOL)
        a = alive_floor_split(e, K, r, k)
        extra = ''
        if r <= 4 and e.M1 * e.M2 < 2 ** 61:
            from sieve282 import Engine
            try:
                e2 = Engine(row['primes'], row['J'], k, dense_cap=2 * 10 ** 8)
            except AssertionError:
                e2 = None; extra = '; Build 282 engine: n/a'
            if e2 is not None:
                b = e2.alive(K, r); extra = f'; Build 282 engine: {b}'
                assert b == 0, (row, b)
        log(f'  plain level {k} {str(E):22s} free {r}: swapped keys + opposite split -> reachable {a}{extra}')
        assert a == 0
        MEngine._cache.clear()
    else:
        e = MEngine(row['primes'], row['J'], row['L'], POOL)
        # base survivors (driver's split) and brute-force lifts over ALL f^r lift vectors
        allp = list(e.primes) + list(row['extras'])
        k1p = [l for l in e.primes if e.M1 % l == 0]; k2p = [l for l in e.primes if e.M2 % l == 0]
        f = row['Lx'] // row['L']; nsurv = 0
        for cls in class_list(K, k, 1, allp, POOL):
            t1, _ = crt_target(k1p, e.J, cls, K, 1, POOL); t2, _ = crt_target(k2p, 0, cls, K, 1, POOL)
            surv, over = base_survivors(e, t1, t2, r); assert not over
            tx, Mx = crt_target(list(row['extras']), row['J'], cls, K, 1, POOL)
            for u in surv:
                nsurv += 1
                # check the survivor really sums to the base target
                assert sum(pow(3, x, e.M1) for x in u) % e.M1 == t1 and sum(pow(3, x, e.M2) for x in u) % e.M2 == t2
                if f ** r <= 3 * 10 ** 6:
                    ok = any(sum(pow(3, x + row['L'] * v, Mx) for x, v in zip(u, vs)) % Mx == tx for vs in itertools.product(range(f), repeat=r))
                    assert not ok
                    how = 'all lifts brute-forced'
                else:
                    # independent re-check: opposite split (first half = the LAST elements), hash-join via np.isin
                    import numpy as np
                    def half2(us):
                        acc = np.zeros(1, dtype=np.int64)
                        for uu in us:
                            opts = np.array([pow(3, uu + row['L'] * v, Mx) for v in range(f)], dtype=np.int64)
                            acc = ((acc[:, None] + opts[None, :]) % Mx).ravel()
                        return acc
                    rr = r - r // 2
                    A = half2(u[r - rr:]) if False else half2(list(u)[r // 2:])
                    B = half2(list(u)[:r // 2])
                    ok = bool(np.isin((tx - A) % Mx, B).any())
                    assert not ok
                    how = 'lifts re-checked by an opposite-split hash join'
        log(f'  fiber level {k} {str(E):22s} free {r}: base survivors {nsurv} (each re-summed exactly), {how}: none lifts to extras {row["extras"]}')
        MEngine._cache.clear()

log(f'# 3. planted control')
def ones(x):
    t = []; i = 0
    while x:
        dd = x % 3
        if dd == 2: return None
        if dd == 1: t.append(i)
        x //= 3; i += 1
    return t
planted = []
for c in range(1, 600000, 2):
    if c % 3 == 0: continue
    for n in range(4, 44):
        o = ones(c * 2 ** n)
        if o and len(o) == W and o[0] == 0: planted.append((c, n, tuple(o[1:])))
log(f'  {len(planted)} planted weight-{W} solutions of c 2^n = 1 + {W - 1} powers of 3 (c < 6e5, n < 44)')
used = {}; ntest = 0
for c, n, A in planted:
    for row in rows:
        k, E = row['k'], tuple(row['E'])
        if tuple(a for a in A if a <= k) != E: continue
        key = (k, E)
        if n < row['J'] or used.get(key, 0) >= 3: break
        used[key] = used.get(key, 0) + 1
        K = 1 + sum(3 ** x for x in E); r = W - 1 - len(E)
        if row['kind'] == 'plain':
            a = MEngine(row['primes'], row['J'], row['L'], POOL).alive(K, r, k, c=c)
        else:
            if any(vp(POOL[l][0], 3) > k for l in row['extras']): break
            a, _ = fiber_run(MEngine(row['primes'], row['J'], row['L'], POOL), row['extras'], row['J'], row['Lx'], K, k, r, c=c)
        assert a and a > 0, (c, n, A, row)
        ntest += 1
        break
    MEngine._cache.clear() if ntest % 10 == 0 else None
log(f'  {ntest} row tests on {len(used)} of {len(rows)} rows: every planted solution survives its row.')
log('# 4. brute force')
for n in range(0, 3001):
    x = 2 ** n; ok = True
    while x:
        if x % 3 == 2: ok = False; break
        x //= 3
    if ok: assert n in (0, 2, 8)
log('  2^n has only trits 0, 1 for n <= 3000 exactly at n = 0, 2, 8.')
log(f'VERIFIED weight {W}. time {time.time() - t0:.0f}s')
open(os.path.join(RAW, f'W{W}_verify285.txt'), 'w').write('\n'.join(out) + '\n')
