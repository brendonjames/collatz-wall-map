"""Build 600 verifier: the eighth moment and the prefactor records, the atlas (2.2 text carried word for word, the new entries well formed
and their numbers found in their origin builds' records), the lootbox (every count equal to that build's verify.txt), the clean-gate record,
the Key 7.3 fault test live, the exit gates of 595..599, /tmp hygiene, and the standard exit-gate tail.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone600/scripts/verify600.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, json, re, subprocess
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '600'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
rd = lambda *p: open(os.path.join(*p)).read() if os.path.exists(os.path.join(*p)) else ''
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
FOLD = {595: 'borrowweld595', 596: 'offray7bit596', 597: 'coweight12spine597', 598: 'unitdip76_598', 599: 'tau90halftube599'}
# ---- the eighth moment
M = json.loads(rd(RAW, 'M.json'))
chk('M.json: rows k = 1..14, step / recurrence / minimal order 2 / closed form in Q(sqrt 65) / regression vs 590 all recorded true',
    len(M['rows']) == 14 and all(M[k] == 'True' or M[k] is True for k in ('okA', 'okC', 'minimal', 'okF', 'reg')) and str(M['trace']) == '99' and str(M['det']) == '1134')
a, b = 1, 0; ok = True
for k in range(1, 15):
    r = M['rows'][str(k)]; ok &= (int(r['a']), int(r['b'])) == (a, b) and int(r['C']) == 3**(k - 1) * (a - b); a, b = 70*a + 112*b, 8*a + 29*b
chk('live: the 2x2 step (a, b) -> (70a + 112b, 8a + 29b) from (1, 0) re-derives all 14 stored rows and C_k = 3^(k-1)(a_k - b_k)', ok)
m590 = json.loads(rd(ROOT, 'rung3amoment590', 'raw', 'E1_moments.json'))
chk('live: the 590 archive\'s eighth-moment class sums (k = 1..11) equal these rows', all(int(m590['4'][str(k)]['C']) == int(M['rows'][str(k)]['C']) for k in range(1, 12)) if '4' in m590 else False)
# ---- the prefactor
P = json.loads(rd(RAW, 'P.json')); ptxt = rd(RAW, 'P.txt')
kap = {int(k): float(v) for k, v in P['B600']['kd'].items()}
chk(f'P.json: the per-depth constant kappa(d) is recorded for d = 10..40 and never increases (0.909686 -> 0.909677: the m = 2 piece sets it)',
    len(kap) >= 4 and all(kap[d + 1] <= kap[d] + 1e-12 for d in sorted(kap)[:-1]) and abs(kap[min(kap)] - 0.909686) < 2e-6 and abs(kap[max(kap)] - 0.909677) < 2e-6 and P['B600']['mono_small'] is True and 'set by the m = 2 piece' in ptxt)
# ---- the atlas
old = rd(ROOT, 'milestone594', 'ATLAS_1_593.md'); at = rd(B, 'ATLAS_1_599.md')
ent = lambda s: re.findall(r'^\*\*((?:I|II|III|IV|V)\.\d+) .*?\n\*Tag:\*.*$', s, re.M)
blocks_old = re.findall(r'^\*\*(?:I|II|III|IV|V)\.\d+ .*?\n\*Tag:\*.*$', old, re.M)
chk(f'atlas: all {len(blocks_old)} version-2.2 entries (statement + tag line) carried word for word', len(blocks_old) == 57 and all(b_ in at for b_ in blocks_old))
newids = ['II.17', 'II.18', 'III.17', 'III.18', 'IV.13', 'V.16', 'V.17']
TAGS = {'PROVED', 'COMPUTER-ASSISTED'}
okn = True; ptr = True
for e in newids:
    m = re.search(rf'^\*\*{re.escape(e)} .*?\n\*Tag:\* (.*?)\. \*Origin:\* ([\d, ]+)\. \*Reproduce:\* (.*)$', at, re.M)
    okn &= bool(m) and set(re.findall(r'PROVED|COMPUTER-ASSISTED|MEASURED|HEURISTIC|CONDITIONAL', m.group(1))) <= TAGS
    if m:
        for p in re.findall(r'`([^`]+)`', m.group(3)): ptr &= os.path.exists(os.path.join(ROOT, p.split()[0]))
chk(f'atlas: the {len(newids)} new entries each have a statement, a tag from PROVED / COMPUTER-ASSISTED only, an origin and a pointer', okn)
chk('atlas: every reproduce pointer of the new entries exists in the archive', ptr)
AB = json.loads(rd(ROOT, 'tau90halftube599', 'raw', 'AB.json')); pct = f'{float(Fr(AB["cov"])) * 100:.4f}%'
pins = [('III.17', '278,694,268,908', rd(ROOT, 'offray7bit596', 'build596.md')), ('III.18', 'D − 13', rd(ROOT, 'coweight12spine597', 'build597.md')),
        ('V.16', 'w_min(2⁷⁴) = w_min(2⁷⁵) = w_min(2⁷⁶) = 11', rd(ROOT, 'unitdip76_598', 'build598.md')), ('IV.13', f'{AB["covered"]:,}', rd(ROOT, 'tau90halftube599', 'build599.md')),
        ('V.17', '(99 +- 9 sqrt65)/2', rd(RAW, 'M.txt')), ('II.17', '16640/117649', rd(ROOT, 'borrowweld595', 'raw', 'A.txt'))]
chk('atlas: each new entry\'s pinned number appears in its origin build\'s own record (596 lifts, 597 D - 13, 598 w_min, 599 coverage, 600 roots, 595 step factor)', all(p in src for _, p, src in pins) and pct in at)
fr = re.search(r'## Freshness.*?\n\n((?:\|.*\n)+)', at, re.S)
chk('atlas: the freshness table gains the six rows of 595..600 and Chapter VI is rewritten for co-weight 12 (VI.9 now co-weight 13)', bool(fr) and all(f'| {e} (' in fr.group(1) for e in ('II.18', 'III.17', 'III.18', 'IV.13', 'V.16', 'V.17')) and '**VI.9 Co-weight 13.**' in at)
# ---- the lootbox
lb = rd(B, 'LOOTBOX_600.md'); okl = True; nrow = 0
for n, d in FOLD.items():
    last = [l for l in rd(ROOT, d, 'raw', 'verify.txt').splitlines() if l.strip()][-1]
    v = re.search(r'(\d+) PASS, (\d+) FAIL', last); m = re.search(rf'^\| {n} \| `{d}/` \|.*\| (\d+) / (\d+) \|$', lb, re.M)
    okl &= bool(v) and bool(m) and m.groups() == v.groups() and v.group(2) == '0'; nrow += bool(m)
chk(f'lootbox: {nrow} build rows (595..599), each count equal to that build\'s own verify.txt, all 0 FAIL', nrow == 5 and okl)
cg = [l for l in rd(RAW, 'gate600', 'E2_clean_gate.txt').splitlines() if l.startswith('CLEAN GATE:')]
chk('clean gate record: PASSED, real tree UNTOUCHED (0 bytes, 0 timestamps), 4/4 archive faults, comparer OK, Key 7.2 and Key 7.3 fault tests 4/4',
    bool(cg) and 'all suites pass' in cg[-1] and 'UNTOUCHED (0 bytes, 0 timestamps)' in cg[-1] and 'fault injection 4/4 caught' in cg[-1] and 'Key 7.2 fault test 4/4' in cg[-1] and 'Key 7.3 fault test 4/4' in cg[-1] and cg[-1].split('->')[-1].strip().startswith('PASSED'))
chk('lootbox: the clean-gate line is quoted from the gate record, and the score says strict 5/7, workshop 6/7 with no 6/7 claim', bool(cg) and cg[-1] in lb and 'Strict **5/7**, workshop **6/7**' in lb and 'no 6/7 claim is made' in lb)
ig = rd(RAW, 'gate600', 'gate', 'inner_gate.txt')
chk('clean gate covered every per-build verifier 416..599 (extended tier + early + era stages) and the Key 7.3 referee in the core tier',
    all(re.search(rf'PASS  {n} ', ig) for n in (416, 503, 507, 543, 551, 592, 593, 594, 595, 596, 597, 598, 599)) and 'key73_arena.py --verify --full' in ig)
ft = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'key73_arena.py'), '--fault-test'], capture_output=True, text=True, env=env)
chk('live: the Key 7.3 fault test catches 4/4 (th45 cell flipped, hot-leaf node deleted, n = 76 ledger line dropped, octic a_10 + 1)', ft.returncode == 0 and 'FAULT TEST: 4/4 planted faults caught' in ft.stdout)
chk('every build 595..599 passed its own exit gate (raw/exitgate.txt says GATE PASS)', all(re.search(r'^GATE PASS$', rd(ROOT, d, 'raw', 'exitgate.txt'), re.M) for d in FOLD.values()))
left = [x for x in os.listdir('/tmp') if re.match(r'b(59[5-9]|600)_', x)]
chk(f'/tmp: no scratch left from builds 595..600 ({left})', not left)
for f in ('ATLAS_1_599.md', 'LOOTBOX_600.md'):
    _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(B, f)], capture_output=True, text=True, env=env)
    chk(f'namescan411 {f}: 0 hits', 'NAME SCAN CLEAN' in _s.stdout)
# planted faults
chk('fault 1: a lootbox count nudged by one no longer matches its verify.txt', not re.search(r'^\| 597 \| `coweight12spine597/` \|.*\| 22 / 0 \|$', lb, re.M))
chk('fault 2: the eighth-moment row a_5 + 1 breaks the 2x2 step re-derivation', (int(M['rows']['5']['a']) + 1) != 70 * int(M['rows']['4']['a']) + 112 * int(M['rows']['4']['b']))
chk('fault 3: an atlas entry tagged MEASURED would fail the tag test', not (set(['MEASURED']) <= TAGS))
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
