"""Build 594 verifier: the clean-gate record (verdict, untouched tree, faults, era and main namespaces, /tmp hygiene, suite coverage), ATLAS_1_593.md (word-for-word carry, pointers, pinned numbers), LOOTBOX_594.md (counts against each verify.txt), the queue log, then the shared gate tail."""
import os, sys, json, re, math, subprocess, random, itertools
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
BN = '594'
L_.append('Build 594 verifier: the clean-gate record, the atlas, the lootbox, the queue log and /tmp hygiene.')
G = os.path.join(RAW, 'gate594')
e2 = open(os.path.join(G, 'E2_clean_gate.txt')).read() if os.path.exists(os.path.join(G, 'E2_clean_gate.txt')) else ''
cg = [l for l in e2.splitlines() if l.startswith('CLEAN GATE:')]
chk(f'clean gate verdict: {cg[0] if cg else "missing"}', len(cg) == 1 and cg[0].rstrip().split('->')[-1].strip().startswith('PASSED'))
chk('real tree untouched across the whole gate: 0 changed, 0 new, 0 missing files (SHA-256 + size + mtime_ns, every file outside milestone594/)',
    re.search(r'real tree: \d+ files; changed 0, new 0, missing 0', e2) is not None and 'UNTOUCHED (0 bytes, 0 timestamps)' in e2)
chk('the scratch copy was byte-identical to the snapshot before the suites ran', 'content byte-identical to the snapshot: True' in e2)
chk('fault injection: 4/4 archive faults caught, comparer self-test OK, Key 7.2 fault test 4/4', 'fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4' in e2)
chk('the suites ran inside private mount namespaces (unshare -m, copy bound over the project path): both era stages and the main stage exited 0',
    re.search(r'namespace exit 0,', e2) is not None and len(re.findall(r'era stage \d+ .*namespace exit 0', e2)) == 2 and 'era stage done; copy restored' in e2)
chk('every /tmp entry the gate made was removed (0 left)', re.search(r'F\. /tmp scratch made by the gate: \d+ entries removed, 0 left', e2) is not None)
inn = json.load(open(os.path.join(G, 'gate', 'inner.json')))
nums = sorted(int(re.match(r'(\d+) ', s[0]).group(1)) for s in inn['suites'] if re.match(r'\d{3} ', s[0]))
chk(f'inner gate: {inn["tot"]:,} / {inn["exp"]:,} live checks across {len(inn["suites"])} suites, all suites pass', inn['allok'] and inn['tot'] == inn['exp'] and all(s[3] for s in inn['suites']))
chk(f'per-build verifiers run live: {len(nums)} suites from {nums[0] if nums else "?"} to {nums[-1] if nums else "?"}, each once, every build 565..593 and the era suites 543, 551 among them',
    len(nums) >= 170 and len(nums) == len(set(nums)) and all(n in nums for n in list(range(565, 594)) + [543, 551]))
k72 = [s for s in inn['suites'] if 'key72_arena.py' in s[0]]; k71 = [s for s in inn['suites'] if 'key71_arena.py' in s[0]]
chk(f'core tier: Key 7.1 {k71[0][1] if k71 else "?"}/{k71[0][2] if k71 else "?"} and Key 7.2 {k72[0][1] if k72 else "?"}/{k72[0][2] if k72 else "?"} with --full, both green', bool(k71 and k72 and k71[0][3] and k72[0][3] and k71[0][1] == 222 and k72[0][1] >= 288))
ns = [s for s in inn['suites'] if s[0].startswith('namescan411 over')]
chk(f'namescan over every .md in 552..594 inside the gate: {ns[0][1] if ns else "?"}/{ns[0][2] if ns else "?"} clean', bool(ns and ns[0][3] and ns[0][1] == ns[0][2] >= 40))
# atlas
at = open(os.path.join(B, 'ATLAS_1_593.md')).read(); old = open(os.path.join(ROOT, 'milestone551', 'ATLAS_1_550.md')).read()
oldent = [e for e in re.findall(r'^\*\*[IV]+\.\d+ .*?(?=\n\n)', old, re.M | re.S) if not e.startswith('**VI.')]
chk(f'atlas: all {len(oldent)} version-2.1 entries of chapters I-V are carried word for word (Chapter VI is updated on purpose)', len(oldent) == 55 and all(e in at for e in oldent))
newent = [e for e in re.findall(r'^\*\*[IV]+\.\d+ .*?(?=\n\n)', at, re.M | re.S) if e not in oldent and not e.startswith('**VI.')]
okp = True; bad = []
for e in newent:
    ptr = re.findall(r'`([A-Za-z0-9_]+/scripts/[A-Za-z0-9_]+\.py)', e)
    okp &= '*Tag:*' in e and '*Origin:*' in e and '*Reproduce:*' in e and len(ptr) >= 1
    for p in ptr:
        if not os.path.exists(os.path.join(ROOT, p)): okp = False; bad.append(p)
chk(f'atlas: {len(newent)} new entries, each with a tag, an origin and a reproduce pointer that exists in the archive (missing: {bad})', len(newent) == 14 and okp)
PIN = [('tau95final591/build591.md', '399,472,527,788'), ('tau95final591/build591.md', '262,136'), ('mitm84_571/build571.md', '117598356414881206494106421505722877262546725046263'),
       ('wt54batchB_578/build578.md', '9,500'), ('wt54batchB_578/build578.md', '160.5 billion'), ('unitmin71_585/build585.md', '67,772,318,132'), ('halftubeK25_587/build587.md', '36.1657%'),
       ('cyclesL64_589/build589.md', '61,454,877,920,834,717,463'), ('rung3amoment590/build590.md', '22,559,547,424,480'), ('desert45_574/build574.md', 'weight ≤ 46'), ('coweight12_575/build575.md', '(7, [3, 4])'),
       ('seamweld592/build592.md', '34 PASS, 0 FAIL')]
miss = [(f, v) for f, v in PIN if v not in open(os.path.join(ROOT, f)).read() or v not in at]
chk(f'atlas: {len(PIN)} pinned numbers appear both in the atlas and in their origin build\'s own report (missing: {miss})', not miss)
chk('atlas: the one table has a row for every new entry, and Chapter VI carries the new open sentences VI.12 (tau_90) and VI.13',
    all(f'| {re.match(r"[*][*]([IV]+[.][0-9]+)", e).group(1)} |' in at for e in newent) and '**VI.12 τ_90.**' in at and '**VI.13' in at)
# lootbox
lb = open(os.path.join(B, 'LOOTBOX_594.md')).read(); okl = True; nrow = 0
for m in re.finditer(r'^\| (5\d\d) \| `([^`]+)/` \|.*\| (\d+) / (\d+) \|$', lb, re.M):
    vt = open(os.path.join(ROOT, m.group(2), 'raw', 'verify.txt')).read().strip().split('\n')[-1]; vm = re.search(r'(\d+) PASS, (\d+) FAIL', vt)
    okl &= vm is not None and vm.groups() == (m.group(3), m.group(4)); nrow += 1
chk(f'lootbox: {nrow} build rows (565..593), each count equal to that build\'s own verify.txt', nrow == 29 and okl)
chk('lootbox: the clean-gate line is quoted from the gate record, and the score says strict 5/7, workshop 6/7 with no 6/7 claim', bool(cg) and cg[0] in lb and 'Strict **5/7**, workshop **6/7**' in lb and 'no 6/7 claim is made' in lb)
for f in ('ATLAS_1_593.md', 'LOOTBOX_594.md'):
    _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(B, f)], capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
    chk(f'namescan411 {f}: 0 hits', 'NAME SCAN CLEAN' in _s.stdout)
# queue log and hygiene
ql = os.path.join(RAW, 'queue_log.txt'); qt = open(ql).read() if os.path.exists(ql) else ''
gp = sorted(set(int(x) for x in re.findall(r'build (\d+) exit gate PASS', qt)))
chk(f'queue log copied to raw/queue_log.txt: exit gate PASS recorded for {len(gp)} builds, 565..593 all present', all(n in gp for n in range(565, 594)))
gdirs = [d for d in os.listdir(ROOT) if re.search(r'(56[5-9]|5[78]\d|59[0-3])$', d) and os.path.isdir(os.path.join(ROOT, d))]
chk(f'every build 565..593 passed its own exit gate: raw/exitgate.txt has GATE PASS in all {len(gdirs)} folders', len(gdirs) == 29 and all(re.search(r'^GATE PASS$', open(os.path.join(ROOT, d, 'raw', 'exitgate.txt')).read(), re.M) for d in gdirs))
left = [x for x in os.listdir('/tmp') if re.match(r'b5\d\d_', x) and not x.startswith('b594_')]
chk(f'/tmp: no scratch left from builds 565..593 ({left})', not left)
_ft = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'key72arena593', 'scripts', 'key72_arena.py'), '--fault-test'], capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
chk('live: the Key 7.2 fault test still catches 4/4', _ft.returncode == 0 and 'FAULT TEST: 4/4 planted faults caught' in _ft.stdout)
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
