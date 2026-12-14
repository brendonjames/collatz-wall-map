# Build 363 E1: copy of Build 324 drivers (engine eng363.py = eng324.py verbatim); only RAW path and pool size changed.
"""Build 324 drivers.  usage: python3 -I axes324.py MODE [args]
  P01                       : the padded-2^8 relay lemma for every D0 (checks)
  P02                       : 3+3 signed meet-in-the-middle at L = 144: speed, and the planted 2423*2^13 (R = 4) on its path
  COLEAF k E|tail rho       : co-weight s = 8, one leaf
  COTREE TAG jlist          : co-weight s = 8 leaves (j,[j]) for j in jlist, refined while alive
  COTAIL TAG rholist        : co-weight s = 8 folded tail residues (j mod 432, j >= 21)
  RTREE R KF KMAX TAG [q] [c]: run-count tree (q = 3, or 5 for the base-5 control)
"""
import sys, os, time, json, math, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eng363 as E
RAW = '/mnt/project-files/runfive363/raw'
EFOLD = 20
A8 = (3, 4, 6, 7, 8, 9, 10, 11)     # zeros of 2^8 padded to D = 12 (co-weight 8)

def logger(tag):
    out = []
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
        if tag: open(f'{RAW}/{tag}.txt', 'w').write('\n'.join(out) + '\n')
    return say

# ------------------------------------------------------------------ P0.1
def mode_P01():
    say = logger('P0_1_relay')
    S = 2 ** 9 + 1 + 2 * sum(3 ** z for z in A8)
    say(f'anchor: 2^9 + 1 + 2(3^3 + 3^4 + 3^6 + ... + 3^11) = {S} = 3^12 ? {S == 3 ** 12}')
    say('trits of 2^8 padded to D = 12 (low first):', [(2 ** 8 // 3 ** i) % 3 for i in range(12)])
    for p in (19, 41, 193, 257):
        say(f'  prime {p}: 3-clock {E.mult_order(3, p)}, 2-clock {E.mult_order(2, p)}')
    bad = 0
    for u in range(1, 4000):
        v2 = E.vp(3 ** u - 1, 2)
        exp = 1 if u % 2 else 2 + E.vp(u, 2)
        bad += v2 != exp
    say(f'  v2(3^u - 1) = 1 (u odd), 2 + v2(u) (u even): checked u < 4000, {bad} failures')
    say('LEMMA (PROVED).  For every D0 >= 0 and all u, v >= 1:  3^D0 (3^u - 1) != 2^9 (2^v - 1).')
    say('  1. 2^v - 1 is odd, so v2(3^u - 1) = 9: u is even and v2(u) = 7 exactly.')
    say('  2. 16 | u and the 3-clock of 193 is 16, so 193 | 3^u - 1, so 193 | 2^v - 1, so the 2-clock 96 divides v: 16 | v.')
    say('  3. The 2-clock of 257 is 16, so 257 | 2^v - 1, so 257 | 3^u - 1, so the 3-clock 256 divides u: v2(u) >= 8. Contradiction.')
    say('  (19 and 41 are not needed: the 2-adic ceiling v2(u) = 7 alone feeds 193.)  D0 never enters, so the lemma kills the off-anchor')
    say('  lift of 2^8 padded to ANY length, i.e. for every co-weight s >= 2 at once, and the anchor 2^0, 2^2 paddings die to the 2^6 lens.')
    # brute confirmation on a box
    hits = 0
    for D0 in range(0, 40):
        for u in range(1, 300):
            lhs = 3 ** D0 * (3 ** u - 1)
            if lhs % 2 ** 9 == 0 and E.vp(lhs, 2) == 9:
                w = lhs // 2 ** 9 + 1
                if w & (w - 1) == 0: hits += 1
    say(f'  box check D0 < 40, u < 300: {hits} solutions')
    for z0, D0, n0 in (((1, 2, 3, 4, 5, 6, 7, 8), 9, 0), ((2, 3, 4, 5, 6, 7, 8, 9), 10, 2), (A8, 12, 8)):
        S = 2 ** (n0 + 1) + 1 + 2 * sum(3 ** z for z in z0)
        say(f'  padded anchor n = {n0}: zeros {z0}, D = {D0}: identity holds? {S == 3 ** D0};  2^(n+1) = {2 ** (n0 + 1)} is 0 mod 2^6? {2 ** (n0 + 1) % 64 == 0}')

# ------------------------------------------------------------------ co-weight nodes
def co_node(eng, k, Ez, s=8, c=1, rho_tail=None, want=False):
    """node (k, E): trits 0..k known, zeros exactly Ez (subset of 1..k).  rho_tail: j for the folded tail leaf (j,[j]), j >= 21."""
    if rho_tail is not None:
        j = rho_tail; Ez = (j,); n_res, n_mod = 3 ** EFOLD - 1, 2 * 3 ** EFOLD
    else:
        T = sum(3 ** i for i in range(k + 1) if i not in Ez) * pow(c, -1, 3 ** (k + 1))
        n_res, n_mod = E.dlog2_mod_qpow(T, 3, k)
    r = s - len(Ez)
    if r < 0: return dict(alive=False, why='too many zeros')
    if c == 1 and r == 0 and tuple(sorted(Ez)) == A8: return dict(alive=False, why='padded 2^8: relay lemma (P0.1)')
    fixed = [(-2, z) for z in Ez]; const = -1
    h = (r + 1) // 2; g = r - h
    groups = [(-2, h), (-2, g), (1, 1)]
    split = ([(-2, h)], [(-2, g), (1, 1)])
    return eng.run(fixed, const, groups, split, n_res, n_mod, want=want)

def mode_COLEAF():
    eng = _coeng()
    if sys.argv[2] == 'tail':
        t = time.time(); res = co_node(eng, None, None, rho_tail=int(sys.argv[3])); print(res, time.time() - t)
    else:
        k = int(sys.argv[2]); Ez = tuple(json.loads(sys.argv[3]))
        t = time.time(); res = co_node(eng, k, Ez); print({a: b for a, b in res.items()}, round(time.time() - t, 1))

def tree_walk(eng, nodes, say, kmax, s=8):
    """nodes: list of (k, E).  Refine alive nodes (k,E) -> (k+1,E), (k+1,E+[k+1]) up to kmax."""
    cert = []; openl = []
    stack = list(nodes)
    while stack:
        k, Ez = stack.pop(0)
        t = time.time(); res = co_node(eng, k, Ez, s=s)
        tag = 'ALIVE' if res['alive'] else 'DEAD'
        say(f'  node k={k} E={list(Ez)}: {tag} base {res.get("base")} why {res.get("why", "")} kills {res.get("killed", {})}  [{time.time() - t:.0f}s]')
        if not res['alive']: cert.append((k, list(Ez), res.get('why', 'lens'))); continue
        if k >= kmax: openl.append((k, list(Ez), res.get('survivors'))); continue
        stack.append((k + 1, Ez))
        if len(Ez) < s: stack.append((k + 1, tuple(Ez) + (k + 1,)))
    return cert, openl

def mode_COTREE():
    TAG = sys.argv[2]; js = json.loads(sys.argv[3]); kmax = int(sys.argv[4]) if len(sys.argv) > 4 else 24
    say = logger(TAG); eng = _coeng()
    say(f'# co-weight s = 8, leaves (j,[j]) for j in {js}: stages {eng.stages}, J = {eng.J}, A = {eng.A}, refine to k <= {kmax}')
    t0 = time.time()
    cert, openl = tree_walk(eng, [(j, (j,)) for j in js], say, kmax)
    say(f'DONE {TAG}: {len(cert)} certificates, {len(openl)} open  [{time.time() - t0:.0f}s]')
    for o in openl: say('  OPEN', o)
    json.dump(dict(cert=cert, open=openl), open(f'{RAW}/{TAG}.json', 'w'), indent=1)

def mode_COTAIL():
    TAG = sys.argv[2]; rhos = json.loads(sys.argv[3])
    say = logger(TAG); eng = _coeng()
    say(f'# co-weight s = 8 folded tail: leaf (j,[j]), j >= {EFOLD + 1}; n = -1 mod 3^{EFOLD}, n even; residues j mod 432: {rhos[:5]}... ({len(rhos)})')
    maxv3 = max(E.vp(p['o2'], 3) for p in eng.pool)
    say(f'  max v3(2-clock) over all lens primes = {maxv3} <= EFOLD = {EFOLD}: the verdict depends on j only through j mod 432')
    assert maxv3 <= EFOLD
    rows = []; t0 = time.time()
    for rho in rhos:
        t = time.time(); res = co_node(eng, None, None, rho_tail=432 + rho)
        rows.append(dict(res432=rho, alive=res['alive'], base=res['base'], killed={str(a): b for a, b in res['killed'].items()}))
        say(f'  j = {rho} mod 432: {"ALIVE" if res["alive"] else "dead"}  base {res["base"]}  kills {res["killed"]}  [{time.time() - t:.0f}s]')
        json.dump(rows, open(f'{RAW}/{TAG}.json', 'w'), indent=1)
    say(f'DONE {TAG}: {sum(not r["alive"] for r in rows)}/{len(rows)} residues dead  [{time.time() - t0:.0f}s]')

# ------------------------------------------------------------------ run count
def boundaries(bits):
    out = []
    for j in range(1, len(bits)):
        if bits[j - 1] == 1 and bits[j] == 0: out.append((j, +1))
        elif bits[j - 1] == 0 and bits[j] == 1: out.append((j, -1))
    return out
def run_node(eng, bits, R, q=3, c=1, extra=None, n_override=None):
    """bits: digits 0..k (0/1), digit 0 = 1. extra: an additional known boundary (exponent, sign) beyond k (folds)."""
    k = len(bits) - 1; Es = boundaries(bits) + ([extra] if extra else [])
    SIG = [(+1 if i % 2 == 0 else -1) for i in range(2 * R - 1)]
    cnum = len(Es); f = 2 * R - 1 - cnum
    if f < 0: return dict(alive=False, why='too many boundaries')
    if n_override: n_res, n_mod = n_override
    else:
        T = sum(q ** i for i in range(k + 1) if bits[i]) * pow(c, -1, q ** (k + 1))
        n_res, n_mod = E.dlog2_mod_qpow(T, q, k)
    if f == 0:   # every boundary pinned: one exact integer, alive iff it is c times a power of two
        V = -1 + sum(s_ * q ** e for e, s_ in Es)
        ok = V > 0 and V % c == 0 and (V // c) & (V // c - 1) == 0
        return dict(alive=ok, base=int(ok), killed=0, classes=1, exact=V)
    fs = SIG[cnum:]
    npl, nmi = fs.count(1), fs.count(-1)
    groups = [(1, npl), (-1, nmi)]
    split = ([(1, npl)], [(-1, nmi)]) if npl >= nmi else ([(-1, nmi)], [(1, npl)])
    if split[0][0] == (-1, nmi): groups = [(-1, nmi), (1, npl)]
    return eng.run([(s_, e) for e, s_ in Es], -1, groups, split, n_res, n_mod)

def mode_P02():
    say = logger('P0_2_mitm')
    c, n = 2423, 13; x = c * 2 ** n
    tr = []; y = x
    while y: tr.append(y % 3); y //= 3
    say(f'planted c*2^n = {c}*2^{n} = {x}; trits (low first) {tr}; high first {"".join(map(str, tr[::-1]))}; runs of 1s = {len(boundaries(tr + [0])) // 2 + 1 if tr[0] else None}')
    eng = E.Engine(q=3, kap=1, stages=(144, 432), J=6, A=7, c=c)
    t = time.time(); vA, iA = E.side_values([(1, 3)], 144, 2 ** 59 - 1, 3); say(f'3-multisets mod 144: {len(vA)} rows, built in {time.time() - t:.2f}s')
    for k in range(2, 12):
        bits = tuple(tr[:k + 1])
        t = time.time(); res = run_node(eng, bits, 4, c=c)
        say(f'  planted path node k={k} bits {"".join(map(str, bits))} (free {7 - len(boundaries(bits))}): {"ALIVE" if res["alive"] else "DEAD"} base {res["base"]} classes {res["classes"]}  [{time.time() - t:.2f}s]')
    eng1 = E.Engine(q=3, kap=1, stages=(144, 432), J=6, A=7, c=1)
    for bits in ((1, 1, 0), (1, 0), (1, 1, 1, 1, 0)):
        t = time.time(); res = run_node(eng1, bits, 4)
        say(f'  real (c = 1) node {"".join(map(str, bits))} (free {7 - len(boundaries(bits))}): {"ALIVE" if res["alive"] else "DEAD"} base {res["base"]} kills {res["killed"]}  [{time.time() - t:.1f}s]')


# ------------------------------------------------------------------ run-count tree (multi-core)
_ENG = {}
def _coeng(c=1):
    if os.environ.get('COLD') == '3': return E.Engine(q=3, kap=1, stages=(48, 144, 432), J=5, A=6, c=c, maxbits=50)
    if os.environ.get('COLD') == '2': return E.Engine(q=3, kap=1, stages=(72, 144, 432), J=5, A=6, c=c, maxbits=50)
    if os.environ.get('COLD'): return E.Engine(q=3, kap=1, stages=(72, 144, 432), J=5, A=6, c=c, maxbits=40)
    return E.Engine(q=3, kap=1, stages=(48, 144, 432), J=6, A=7, c=c)
def _eng(q, c):
    key = (q, c)
    if key not in _ENG:
        if q == 3 and os.environ.get('COLD'): _ENG[key] = E.Engine(q=3, kap=1, stages=(72, 144, 432), J=5, A=6, c=c, maxbits=40)
        elif q == 3: _ENG[key] = E.Engine(q=3, kap=1, stages=(144, 432), J=6, A=7, c=c)
        else: _ENG[key] = E.Engine(q=5, kap=2, stages=(60, 120, 240), J=4, A=6, c=c)
    return _ENG[key]
PP = (1, 1, 1, 0, 0, 1, 0)
KF5 = 12
def rjob(args):
    bits, R, q, c = args
    Es = boundaries(list(bits)); cn = len(Es)
    if cn > 2 * R - 1: return ('dead_count', bits, None)
    if cn == 2 * R - 1: return ('small', bits, None)
    if q == 3 and c == 1 and bits[:7] == PP: return ('ghost', bits, None)
    if cn == 0: return ('allones', bits, None)
    t = time.time(); res = run_node(_eng(q, c), bits, R, q=q, c=c)
    return ('alive' if res['alive'] else 'dead', bits, dict(base=res['base'], t=round(time.time() - t, 1)))
def rfold(args):
    bits, p, R, q, c, tail = args
    eng = _eng(q, c)
    if tail:      # all-ones: descendants 1^j 0, j = p (rep of j mod 432 / 240), b_1 = j
        nov = (3 ** EFOLD - 1, 2 * 3 ** EFOLD) if q == 3 else E.dlog2_mod_qpow((q ** (KF5 + 1) - 1) // (q - 1), q, KF5)
        res = run_node(eng, (1,), R, q=q, c=c, extra=(p, +1), n_override=nov)
    else:
        k = len(bits) - 1; top = bits[-1]; s = +1 if top == 1 else -1
        T = sum(q ** i for i in range(k + 1) if bits[i]) * pow(c, -1, q ** (k + 1))
        res = run_node(eng, bits, R, q=q, c=c, extra=(p, s), n_override=E.dlog2_mod_qpow(T, q, k))
    return (bits, p, res['alive'], res['base'])
def mode_RTREE():
    import multiprocessing as mp
    R, KF, KMAX, TAG = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    q = int(sys.argv[6]) if len(sys.argv) > 6 else 3; c = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    say = logger(TAG); t0 = time.time()
    Lf = 432 if q == 3 else 240
    TAILJ = EFOLD if q == 3 else None
    say(f'# R = {R} tree, base {q}, multiplier {c}: fold alive nodes at depth {KF}; all-ones folded at depth {TAILJ}; stages {_eng(q, c).stages}')
    pool = mp.Pool(int(os.environ.get('NPROC', '3')))
    level = [(1,)]; k = 0; tally = {}; folds = []; ghosts = []; openl = []; allones_fold = None
    while level and k <= KMAX:
        res = pool.map(rjob, [(b, R, q, c) for b in level], chunksize=1)
        nxt = []
        for st, bits, info in res:
            tally[st] = tally.get(st, 0) + 1
            if st == 'ghost': ghosts.append(bits)
            elif st == 'allones':
                if q == 3 and k == TAILJ: allones_fold = bits
                elif q == 5 and k == KF: allones_fold = bits
                else: nxt += [bits + (0,), bits + (1,)]
            elif st == 'alive':
                if k >= KF: folds.append(bits)
                else: nxt += [bits + (0,), bits + (1,)]
        say(f'level {k}: {len(level)} nodes; ' + ', '.join(f'{a} {b}' for a, b in sorted(tally.items())) + f'; next {len(nxt)}; folds {len(folds)}; ghosts {len(ghosts)}  [{time.time() - t0:.0f}s]')
        level = nxt; k += 1
    for bits in level: openl.append(('unexpanded', ''.join(map(str, bits))))
    # folds of alive nodes
    fres = []
    for bits in folds:
        kk = len(bits) - 1
        tasks = [(bits, (rho if rho > kk else rho + Lf), R, q, c, False) for rho in range(Lf)]
        rr = pool.map(rfold, tasks, chunksize=4)
        al = [p % Lf for (_, p, a, _) in rr if a]
        say(f'fold {"".join(map(str, bits))}: residues alive {len(al)} {al[:12]}  [{time.time() - t0:.0f}s]')
        fres.append(dict(bits=''.join(map(str, bits)), alive=al))
        if al: openl.append(('fold', ''.join(map(str, bits)), al[:40]))
    if allones_fold is not None:
        if q == 3:
            tasks = [(allones_fold, Lf + rho, R, q, c, True) for rho in range(Lf)]
            rr = pool.map(rfold, tasks, chunksize=4)
            al = [p % Lf for (_, p, a, _) in rr if a]
            say(f'all-ones fold (j >= {EFOLD + 1}, j mod {Lf}): residues alive {len(al)} {al[:12]}  [{time.time() - t0:.0f}s]')
            if al: openl.append(('allones', al[:40]))
        else:
            maxv = max(E.vp(p_['o2'], q) for p_ in eng_.pool) if (eng_ := _eng(q, c)) else 0
            say(f'  base {q}: max v{q}(2-clock) over lens primes = {maxv} <= fold depth {KF}: verdict depends on j only through j mod {Lf}')
            assert maxv <= KF and KF == KF5
            tasks = [(allones_fold, Lf + rho, R, q, c, True) for rho in range(Lf)]
            rr = pool.map(rfold, tasks, chunksize=4)
            al = [p % Lf for (_, p, a, _) in rr if a]
            say(f'all-ones fold (first zero j >= {KF + 1}, j mod {Lf}): residues alive {len(al)} {al[:12]}  [{time.time() - t0:.0f}s]')
            if al: openl.append(('allones', al[:40]))
    say(f'DONE: tally {tally}; ghost nodes {len(ghosts)} {["".join(map(str, g)) for g in ghosts[:6]]}; open {len(openl)}  [{time.time() - t0:.0f}s]')
    for o in openl[:30]: say('  OPEN', o)
    json.dump(dict(tally=tally, folds=fres, ghosts=[''.join(map(str, g)) for g in ghosts], open=openl), open(f'{RAW}/{TAG}.json', 'w'), indent=1)

def mode_COPLANT():
    """planted co-weight controls: c*2^(n+1) = 3^D - 1 - 2*sum 3^z, c odd > 1, |Z| = 8.  The planted path must stay alive."""
    import random
    TAG = sys.argv[2]; seeds = json.loads(sys.argv[3]); say = logger(TAG)
    for sd in seeds:
        rnd = random.Random(sd); D = rnd.randint(16, 22); Z = tuple(sorted(rnd.sample(range(1, D), 8)))
        V = 3 ** D - 1 - 2 * sum(3 ** z for z in Z); m = E.vp(V, 2); c = V >> m
        if c == 1 or m < 2: say(f'seed {sd}: skip (c = {c}, m = {m})'); continue
        eng = E.Engine(q=3, kap=1, stages=(48, 144, 432), J=6, A=7, c=c)
        say(f'seed {sd}: D = {D}, zeros {list(Z)}, c = {c}, n + 1 = {m}; check {c * 2 ** m + 1 + 2 * sum(3 ** z for z in Z) == 3 ** D}')
        t0 = time.time(); ok = True
        for k in range(Z[0], min(Z[-1] + 2, D)):   # trits above D - 1 do not exist (the number ends)
            Ez = tuple(z for z in Z if z <= k)
            res = co_node(eng, k, Ez, c=c)
            ok &= bool(res['alive'])
            say(f'   path node k = {k} E = {list(Ez)}: {"ALIVE" if res["alive"] else "DEAD  <-- control FAILED"} base {res.get("base")}  [{time.time() - t0:.0f}s]')
        say(f'   planted path survives: {ok}')

if __name__ == '__main__':
    globals()['mode_' + sys.argv[1]]()
