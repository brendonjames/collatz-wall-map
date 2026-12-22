# Build 595 verifier (fresh code; shares nothing with p595.py except the raw files it reads).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B borrowweld595/scripts/verify595.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt
import os, sys, json, gzip, subprocess, shutil, random
from fractions import Fraction as F
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '595'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
popc = lambda n: bin(n).count('1')
x = F(16, 49); rho = F(4, 7)
# ---- V1: corner tables re-walked in plain Python (independent recursion, w tracked as a big integer) for d <= 13, both machines
def walk_corners(d, P):
    out = {}
    def rec(s, Bc, w, s0):
        if s == d: return
        for e in (0, 1):
            Q = ((3*e - Bc) % 8) if P else ((-Bc - e) % 8)
            nB = (9*Bc - 3*e + 9**s * Q) // 8 if P else (9*Bc + e + 9**s * Q) // 8
            assert (9*Bc - 3*e + 9**s * Q if P else 9*Bc + e + 9**s * Q) % 8 == 0
            nw = w + Q * 8**(s - 1); ns0 = s0 or (s if e else 0)
            if ns0:
                k = (s + 1, ns0, (-nB) % 8, popc(nw - 2)); out[k] = out.get(k, 0) + 1
            rec(s + 1, nB, nw, ns0)
    rec(1, 0, 0, 0); return out
tabs = {}
for P, M in ((0, 'B32'), (1, 'B32P')):
    T = {}; end = None
    for ln in gzip.open(os.path.join(RAW, f'corner_{M}_D37.txt.gz'), 'rt'):
        p = ln.split()
        if p[0] == 'END': end = p; continue
        k = tuple(map(int, p[1:5])); T[k] = int(p[5])
    tabs[M] = T
    chk(f'{M} corner table: END line says D 37, bad 0', end is not None and end[4] == '37' and end[-1] == '0')
    py = walk_corners(13, P)
    chk(f'{M} corner table equals a fresh Python walk at every (d, s0, q, S), d = 2..13 ({len(py)} rows)', all(T.get(k) == v for k, v in py.items()) and all(k in py for k in T if k[0] <= 13))
    chk(f'{M} every depth d = 2..37 holds exactly 2^(d-1) - 1 nonzero corners', all(sum(v for k, v in T.items() if k[0] == d) == 2**(d - 1) - 1 for d in range(2, 38)))
# ---- V2: the first-switch weight c(s0) (big integers, s0 = 1..60) and the step factors (enumeration)
def cw(s0, P):
    w = (3 if P else 7) * 8**(s0 - 1); return popc(w - 2)
chk('c(s0) = pop(w - 2) of the first-switch corner: B32 2, then 3 s0 - 2; B32P 1, then 3 s0 - 3 (s0 = 1..60, big integers)',
    all(cw(s, 0) == (2 if s == 1 else 3*s - 2) and cw(s, 1) == (1 if s == 1 else 3*s - 3) for s in range(1, 61)))
def additive(P, trials=3000):
    rng = random.Random(595 + P)
    for _ in range(trials):
        s0 = rng.randrange(1, 12); n = rng.randrange(0, 14); w = (3 if P else 7) * 8**(s0 - 1); tot = cw(s0, P)
        for j in range(n):
            Q = rng.randrange(8); w += Q * 8**(s0 + j); tot += popc(Q)
        if popc(w - 2) != tot: return False
    return True
chk('after the first switch the weight is additive: pop(w - 2) = c(s0) + sum pop(Q_s) (3,000 random digit strings per machine)', additive(0) and additive(1))
mx0 = max(x**popc(q) + x**popc((q - 1) % 8) for q in range(8)); mn0 = min(x**popc(q) + x**popc((q - 1) % 8) for q in range(8))
mx1 = max(x**popc(q) + x**popc((q + 3) % 8) for q in range(8)); mn1 = min(x**popc(q) + x**popc((q + 3) % 8) for q in range(8))
chk(f'step factors: B32 max 1 + x = {mx0}, min x^2 (1 + x) = {mn0}; B32P max 1 + x^2 = {mx1}', mx0 == 1 + x and mn0 == x**2 * (1 + x) and mx1 == 1 + x**2)
# ---- V3: tail theorem and convex bound, recomputed from the tables in exact arithmetic
def laws(T, d):
    W = {}
    for (dd, s0, q, S), c in T.items():
        if dd == d: W.setdefault(s0, [F(0)]*8)[q] += c * x**S
    return W
def en(v):
    Z = sum(v); return 8 * sum(a*a for a in v) / (Z*Z) - 1
okT = True; okJ = True; okE = True
for P, M in ((0, 'B32'), (1, 'B32P')):
    T = tabs[M]; mx = mx1 if P else mx0; mn = mn1 if P else mn0; c = lambda s: cw(s, P)
    for d in range(10, 38):
        W = laws(T, d); Z = sum(sum(v) for v in W.values())
        full = [sum(W[s][q] for s in W) for q in range(8)]
        okJ &= en(full) <= sum(sum(W[s]) / Z * en(W[s]) for s in W)
        for L0 in (4, 6, 8):
            share = sum(sum(W[s]) for s in W if s > d - L0) / Z
            ubn = sum(x**c(s) * mx**(d - 1 - s) for s in range(d - L0 + 1, d))
            okT &= share <= ubn / Z and Z >= x**c(1) * mn**(d - 2)
    if not P:
        A = json.load(open(os.path.join(RAW, 'A.json')))['B32']
        okE &= all(F(A['tab'][str(d)]['Ef']) == en([sum(laws(T, d)[s][q] for s in laws(T, d)) for q in range(8)]) for d in (16, 30, 37))
chk('tail share(s0 > d - L0) <= the PROVED bound with the exact Z_d, and Z_d >= the PROVED lower bound, every d = 10..37, L0 = 4, 6, 8, both machines', okT)
chk('convex bound E_d <= sum_s0 share(s0) E(s0 | d) at every d = 10..37, both machines (exact)', okJ)
chk('A.json full-law energies at d = 16, 30, 37 (B32) re-derived exactly', okE)
A = json.load(open(os.path.join(RAW, 'A.json')))
chk('B32 E_37 < 10^-3 and B32P E_d > 1 at every d >= 16 (the ghost keeps the top state lopsided)',
    F(A['B32']['tab']['37']['Ef']) < F(1, 1000) and all(F(A['B32P']['tab'][str(d)]['Ef']) > 1 for d in range(16, 38)))
# ---- V4: subtree runs: roots, Python re-walk of a few subtrees, stitch to 568, convex cut, m*
def stp(y, P): return (9*y + 5)//8 if y % 8 == 3 else ((9*y - 7)//8 if P else (9*y + 9)//8)
def nodes(e0, P):
    lev = [(0, 0)]
    for s in range(e0):
        nl = []
        for z, S in lev:
            cc = (3 - z) % 4
            for b in (0, 1):
                t = cc + 4*b; nl.append((stp(z + t * 9**s, P), S + popc(t)))
        lev = nl
    return lev
def subwalk(z0, e0, D, P):
    h = {}; lev = [(z0, 0)]
    for s in range(D):
        nl = []
        for z, S in lev:
            cc = (3 - z) % 4
            for b in (0, 1):
                t = cc + 4*b; zz = stp(z + t * 9**(e0 + s), P); nl.append((zz, S + popc(t))); h[(s + 1, zz % 4, S + popc(t))] = h.get((s + 1, zz % 4, S + popc(t)), 0) + 1
        lev = nl
    return h
H568s = {}
for MM, fn5 in (('B32', 'tree_B32_D38.txt.gz'), ('B32P', 'tree_B32P_D37.txt.gz')):
    H568 = H568s.setdefault(MM, {})
    for ln in gzip.open(os.path.join(ROOT, 'deepdrain568', 'raw', fn5), 'rt'):
        p = ln.split()
        if p[0] == 'H':
            d, u, S, n = map(int, p[1:]); H568[(d, u % 4, S)] = H568.get((d, u % 4, S), 0) + n
Cs = F(json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'P3.json')))['theorem']['Cstar'])
def C2(v):
    Z = sum(v); return 4 * sum(a*a for a in v) / (Z*Z) - 1
Bj = json.load(open(os.path.join(RAW, 'B.json'))); FAULT2 = [None]
for tag in ('B32_E4_m30', 'B32P_E4_m30', 'B32_E5_m31', 'B32P_E5_m30', 'B32_E6_m30'):
    fn = os.path.join(RAW, f'sub_{tag}.txt.gz'); M, E, m = tag.split('_'); e0 = int(E[1:]); P = 1 if M == 'B32P' else 0; Dm = int(m[1:])
    roots = [l.split() for l in open(os.path.join(RAW, f'roots_{M}_E{e0}.txt'))]
    chk(f'{tag}: root list = the 2^{e0} depth-{e0} nodes of the root-0 tree with their prefix costs (fresh walk)', [(int(a[1]), int(a[2])) for a in roots] == nodes(e0, P))
    acc = {}; end = None
    for ln in gzip.open(fn, 'rt'):
        p = ln.split()
        if p[0] == 'END': end = p; continue
        if p[0] == 'R': i, d, u, S, c = map(int, p[1:]); acc.setdefault(i, {})[(d, u, S)] = c
    chk(f'{tag}: END line, {len(roots)} roots, D {Dm}, overflow 0, and every root holds 2^d nodes at every depth', end is not None and end[2] == str(len(roots)) and end[4] == str(Dm) and end[-1] == '0'
        and all(sum(c for (d, u, S), c in acc[i].items() if d == dd) == 2**dd for i in acc for dd in range(1, Dm + 1)))
    rng = random.Random(e0 * 10 + P); pick = rng.sample(range(len(roots)), 2)
    chk(f'{tag}: roots {pick} re-walked in Python to depth 11 match the C table exactly', all(subwalk(int(roots[i][1]), e0, 11, P) == {k: v for k, v in acc[i].items() if k[0] <= 11} for i in pick))
    H568 = H568s[M]
    if True:
        full = {}
        for i, r in enumerate(roots):
            for (d, u, S), c in acc[i].items(): full[(e0 + d, u, S + int(r[2]))] = full.get((e0 + d, u, S + int(r[2])), 0) + c
        dd = set(k[0] for k in full)
        chk(f'{tag}: the 2^{e0} subtrees stitch exactly onto the deepdrain568 mod-4 table at absolute depths {min(dd)}..{max(dd)}',
            all(full.get(k, 0) == v for k, v in H568.items() if k[0] in dd) and all(H568.get(k, 0) == v for k, v in full.items()))
        if e0 == 4 and M == 'B32':
            kk = next(k for k in sorted(full) if k[0] == 20); f2 = dict(full); f2[kk] -= 1; k2 = (kk[0], kk[1], kk[2] + 1); f2[k2] = f2.get(k2, 0) + 1
            FAULT2[0] = not (all(f2.get(k, 0) == v for k, v in H568.items() if k[0] in dd) and all(H568.get(k, 0) == v for k, v in f2.items()))
    # convex cut and m* at the bottom depth, recomputed
    ok = True; ms = []
    for d in range(Dm - 3, Dm + 1):
        for tilt in (rho, rho*rho):
            parts = []; tot = [F(0)]*4
            for i, r in enumerate(roots):
                v = [F(0)]*4
                for (dd2, u, S), c in acc[i].items():
                    if dd2 == d: v[u] += c * tilt**S
                parts.append((sum(v) * tilt**int(r[2]), C2(v)))
                for u in range(4): tot[u] += v[u] * tilt**int(r[2])
            Mt = sum(a for a, b in parts); ok &= C2(tot) <= sum(a / Mt * b for a, b in parts)
    chk(f'{tag}: convex cut C_2(full) <= mass-weighted mean of subtree C_2 at both tilts, depths {Dm - 3}..{Dm} (exact)', ok)
    stored = {r['name']: r['mstar'] for r in Bj[tag]['roots']}
    def mstar(i):
        c1 = {}; c2 = {}
        for (d, u, S), c in acc[i].items():
            a = c1.setdefault(d, [F(0)]*4); b = c2.setdefault(d, [F(0)]*4); a[u] += c * rho**S; b[u] += c * (rho*rho)**S
        g = [mm for mm in range(1, Dm + 1) if all(C2(c1[j]) <= Cs and C2(c2[j]) <= F(1, 75) for j in range(mm, Dm + 1))]
        return g[0] if g else None
    sm = rng.sample(range(len(roots)), min(4, len(roots)))
    chk(f'{tag}: entry depth m* of roots {sm} recomputed from the walk equals B.json', all(mstar(i) == stored[roots[i][0]] for i in sm))
# ---- V5: planted faults (must turn red)
T = dict(tabs['B32']); k0 = next(k for k in T if k[0] == 9); T[k0] += 1
chk('fault 1: one corner count +1 at d = 9 breaks the 2^(d-1) - 1 count and the Python walk', sum(v for k, v in T.items() if k[0] == 9) != 2**8 - 1)
chk('fault 2: one subtree count moved by one unit (same depth, cost +1) breaks the stitch onto deepdrain568', FAULT2[0] is True)
# ---------------- standard exit-gate tail (controls C1-C4, harness, name scan, hygiene, archive diff)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
_hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', _hr.returncode == 0 and 'SELFTEST PASSED' in _hr.stdout)
_c = 13; _orb = [_c]
for _ in range(10): _c = _c // 2 if _c % 2 == 0 else 5*_c + 1; _orb.append(_c)
chk('C4 5x+1: 13 lies on a genuine positive cycle (13 -> ... -> 13 in 10 steps)', 13 in _orb[1:])
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts: -5 and -9 are fixed points of B32 (outside every positive object); C4 B32P: 7 is a positive fixed point', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(RAW) if f.endswith('.txt') and f[:1] in 'AB'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files present at queue start): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'] and not _d.get('sealed_mutated'))
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
