"""Build 591 verifier: fresh code for the witness words, the completed (89, 54) exhaustion (565 prefix kept, every cone once, node accounting), chaining, engine provenance, a fresh small branch-and-bound, controls, harness, name scan, hygiene."""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '591'
Bj = json.load(open(os.path.join(RAW, 'B.json')))['B1']
L_.append('Build 591 verifier (exact integers).')
def st(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def frn(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = st(y); k += 1
    return k
# 1. witness words, fresh big integers, read straight from the log text (not from B.json)
logl = [l.strip() for l in open(os.path.join(RAW, 'tau_push.txt')) if l.strip()]
wits = []
for l in logl:
    mm = re.match(r'm (\d+) K (\d+) want SAT found yes .* weight (\d+) digits ([\d ]+)$', l)
    if mm: wits.append((int(mm.group(1)), int(mm.group(2)), int(mm.group(3)), list(map(int, mm.group(4).split()))))
okW = len(wits) >= 1
for m, K, w, dg in wits:
    z = 0
    for d, t in enumerate(dg):
        c = (3 - z) % 4; okW &= t in (c, c + 4); z = st(z + t * 9**d)
    T = sum(t * 8**d for d, t in enumerate(dg)); okW &= len(dg) == m and sum(pop(t) for t in dg) == w <= K and frn(T) >= m
chk(f'every SAT witness word in the log ({len(wits)}) obeys the coin rule, has weight <= K and its input free-runs >= m (fresh big integers from the log text)', okW)
w89 = [w for m, K, w, dg in wits if m == 89]
chk('upper side of tau_89: a weight-55 word of length 89 whose input free-runs 89 levels exists (tau_89 <= 55)', 55 in w89)
# 2. (89, 54) complete exhaustion
L54 = [l for l in logl if l.startswith('m 89 K 54 ')]
chk('the log holds exactly one (89, 54) result line and it says found no with all 262136/262136 cones, resumed from 152962', len(L54) == 1 and ' found no cones 262136/262136 (resumed 152962) ' in L54[0])
cf = os.path.join(RAW, 'cones', 'cones_m89_K54.txt'); old = os.path.join(ROOT, 'tau92push565', 'raw', 'cones', 'cones_m89_K54.txt')
ob = open(old, 'rb').read(); nb = open(cf, 'rb').read()
chk(f'the (89, 54) checkpoint starts with tau92push565\'s checkpoint byte for byte ({len(ob):,} bytes, 152,962 lines): the resume repeated and dropped nothing', nb[:len(ob)] == ob and ob.count(b'\n') == 152962)
idx = set(); okc = True; csum = 0
for ln in nb.decode().split('\n'):
    if not ln: continue
    p = re.match(r'cone 89 54 (\d+)/262136 nodes (\d+)$', ln); okc &= p is not None
    if p: i = int(p.group(1)); okc &= i not in idx; idx.add(i); csum += int(p.group(2))
chk('the (89, 54) checkpoint covers every cone index 0..262135 exactly once (the union of finished cones is the whole tree)', okc and idx == set(range(262136)))
mm = re.search(r'nodes (\d+) \(\+(\d+) before resume\)', L54[0]) if L54 else None
chk(f'node accounting: log total {int(mm.group(1)) + int(mm.group(2)):,} = sum over cone lines {csum:,} + 262,136 frontier roots', mm is not None and int(mm.group(1)) + int(mm.group(2)) == csum + 262136)
# 3. every checkpoint file: one line per index, indices < frontier, resumed files extend 565's text
okc = True; ncone = 0
for fn in sorted(os.listdir(os.path.join(RAW, 'cones'))):
    seen = set(); nf = None; mk = re.match(r'cones_m(\d+)_K(\d+)\.txt$', fn); okc &= mk is not None
    for ln in open(os.path.join(RAW, 'cones', fn)):
        p = re.match(r'cone (\d+) (\d+) (\d+)/(\d+) nodes (\d+)$', ln.strip())
        okc &= p is not None
        if not p: continue
        okc &= (p.group(1), p.group(2)) == mk.groups()
        i, n = int(p.group(3)), int(p.group(4)); okc &= i not in seen and i < n and (nf is None or nf == n); seen.add(i); nf = n; ncone += 1
    o = os.path.join(ROOT, 'tau92push565', 'raw', 'cones', fn)
    if os.path.exists(o): ob = open(o, 'rb').read(); okc &= open(os.path.join(RAW, 'cones', fn), 'rb').read()[:len(ob)] == ob
chk(f'all cone checkpoints: {ncone:,} lines, file name matches (m, K) on every line, each index once, indices < frontier size, 565 prefixes kept', okc)
# 4. chaining
lo = {int(k): v for k, v in Bj['lower'].items()}; up = {int(k): v for k, v in Bj['upper'].items()}; ce = {int(k): v for k, v in Bj['certified'].items()}
B565 = json.load(open(os.path.join(ROOT, 'tau92push565', 'raw', 'B.json')))['B1']
chk('base from tau92push565: certified tau_87 = tau_88 = 54, 54 <= tau_89 <= 55, floor 54', B565['certified'] == {'87': 54, '88': 54} and B565['lower']['89'] == 54 and B565['upper']['89'] == 55 and B565['floor'] == 54)
chk('bounds chain: lower bounds non-decreasing in m, every lower <= upper', all(lo[m] <= lo[m2] for m in lo for m2 in lo if m < m2) and all(lo[m] <= up[m] for m in up if m in lo))
chk(f'certified: tau_89 = 55 (lower 55 from the full (89, 54) exhaustion, upper 55 from the witness); floor tau_d* >= {Bj["floor"]} for d >= 89', ce.get(89) == 55 and lo[89] == 55 and up[89] == 55 and Bj['floor'] >= 55)
for r in Bj['runs']:
    if r.get('found') == 'open':
        key = f'{r["m"]},{r["K"]}'; c = Bj['cones'].get(key)
        chk(f'open run ({r["m"]}, {r["K"]}) is tagged OPEN, no rung claimed for m = {r["m"]} beyond its bounds, checkpoint holds {c["done"] if c else 0}/{r["nf"]} cones', c is not None and c['done'] >= r['cones'] and ce.get(r['m']) is None)
    if r.get('found') == 'no':
        c = Bj['cones'].get(f'{r["m"]},{r["K"]}')
        chk(f'"found no" at ({r["m"]}, {r["K"]}) is backed by a complete checkpoint ({c["done"] if c else 0}/{r["nf"]})', c is not None and c['done'] == c['nf'] == r['nf'])
# 5. engine provenance
def body_after_marker(p): return open(p).read().split('\n', 1)[1]
s591 = open(os.path.join(HERE, 'freecap591.c')).read(); s565 = open(os.path.join(ROOT, 'tau92push565', 'scripts', 'freecap565.c')).read()
a, b = s591.split('\n'), s565.split('\n')
chk('freecap591.c = freecap565.c verbatim below a one-line marker inside the opening comment (every code line identical)', a[0].startswith('/* Build 591') and '/* ' + a[1][3:] == b[0] and a[2:] == b[1:])
d591 = open(os.path.join(HERE, 'run_tau591.py')).read(); d565 = open(os.path.join(ROOT, 'tau92push565', 'scripts', 'run_tau565.py')).read()
chk('run_tau591.py = one marker line + run_tau565.py verbatim', d591.split('\n', 1)[1] == d565)
# 6. fresh small branch-and-bound against the archived incumbents
inc = {int(a): int(b) for a, b in (l.split() for l in open(os.path.join(ROOT, 'freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if l.strip())}
def tau_bb(m):
    bestv = [10**9]
    def go(d, z, S):
        if S >= bestv[0]: return
        if d == m: bestv[0] = S; return
        c = (3 - z) % 4
        for t in sorted((c, c + 4), key=pop): go(d + 1, st(z + t * 9**d), S + pop(t))
    go(0, 0, 0); return bestv[0]
tb = {m: tau_bb(m) for m in range(1, 15)}
chk(f'fresh Python branch-and-bound tau_1..14 = {[tb[m] for m in range(1, 15)]} = archived table', all(tb[m] == inc[m] for m in tb))
# 7. the witness prefix property: the 89-word's first 88 digits are a weight <= 55 survivor of 88 levels (consistent with tau_88 = 54 <= 55)
m, K, w, dg = [x for x in wits if x[0] == 89][0]
T88 = sum(t * 8**d for d, t in enumerate(dg[:88]))
chk('prefix check: the first 88 digits of the tau_89 witness survive 88 levels with weight <= 55 (consistent with tau_88 = 54)', frn(T88) >= 88 and sum(pop(t) for t in dg[:88]) <= 55)
# ---------------- standard exit-gate tail (shared text across builds 565..594): controls C1-C4, harness, name scan, hygiene, archive diff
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
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(os.path.join(B, 'raw')) if f.endswith('.txt') and f[:1] in 'ABCDE'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files outside this build): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'])
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
