"""Build 630 verifier: the atlas (2.3 text carried word for word, the 19 new entries well formed and their pinned numbers found in their
origin builds' own reports), the lootbox (every count equal to that build's verify.txt), the clean-gate record, the Key 7.4 fault test
live, the exit gates of 601..629, /tmp hygiene, the queue log, and the standard exit-gate tail.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone630/scripts/verify630.py [ARCHIVE_DIFF_JSON]  -> raw/verify.txt"""
import os, sys, json, re, subprocess
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
BN = '630'; L_ = []; NP = [0, 0]
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
rd = lambda *p: open(os.path.join(*p)).read() if os.path.exists(os.path.join(*p)) else ''
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
FOLD = {}
for d in os.listdir(ROOT):
    m = re.search(r'(\d{3})$', d)
    if m and 601 <= int(m.group(1)) <= 629 and os.path.isdir(os.path.join(ROOT, d)): FOLD[int(m.group(1))] = d
chk(f'the queue folders 601..629 are all present ({len(FOLD)} of 29)', sorted(FOLD) == list(range(601, 630)))
md = lambda n: rd(ROOT, FOLD[n], f'build{n}.md')
# ---- the atlas
old = rd(ROOT, 'milestone600', 'ATLAS_1_599.md'); at = rd(B, 'ATLAS_1_629.md')
blocks_old = re.findall(r'^\*\*(?:I|II|III|IV|V)\.\d+ .*?\n\*Tag:\*.*$', old, re.M)
chk(f'atlas: all {len(blocks_old)} version-2.3 entries (statement + tag line) carried word for word', len(blocks_old) == 64 and all(b_ in at for b_ in blocks_old))
newids = ['II.19', 'II.20', 'II.21', 'II.22', 'II.23', 'II.24', 'II.25', 'III.19', 'III.20', 'III.21', 'III.22', 'III.23', 'III.24', 'IV.14', 'IV.15', 'V.18', 'V.19', 'V.20', 'V.21']
TAGS = {'PROVED', 'COMPUTER-ASSISTED'}
def entry_ok(text, e):
    m = re.search(rf'^\*\*{re.escape(e)} .*?\n\*Tag:\* (.*?)\. \*Origin:\* ([\d, ]+)\. \*Reproduce:\* (.*)$', text, re.M)
    if not m: return False, False
    tg = set(re.findall(r'PROVED|COMPUTER-ASSISTED|MEASURED|HEURISTIC|CONDITIONAL|OPEN', m.group(1)))
    ptr = all(os.path.exists(os.path.join(ROOT, p.split()[0])) for p in re.findall(r'`([^`]+)`', m.group(3)))
    return bool(tg) and tg <= TAGS, ptr
res = {e: entry_ok(at, e) for e in newids}
chk(f'atlas: the {len(newids)} new entries each have a statement, a tag from PROVED / COMPUTER-ASSISTED only, an origin and a pointer', all(r[0] for r in res.values()))
chk('atlas: every reproduce pointer of the new entries exists in the archive', all(r[1] for r in res.values()))
pins = [('II.19', 'τ₉₁ = 56', 602), ('II.20', '324870967240229926118287643148236746999934385620759', 603), ('II.21', '30,158,117,856', 605),
        ('II.22', '0.61492', 601), ('II.23', '−2(1 − 8^(−m))', 604), ('III.19', 'D − 46', 607), ('III.20', '432 / 432', 608),
        ('III.22', 'stage D slices 0 to 14', 613), ('III.23', '13 / 6 / 63 / 20 / 9', 625), ('III.24', '2¹⁶ + 1', 623),
        ('IV.14', '557,408,600,212', 618), ('IV.15', '25,161,129,681,864,775', 619), ('V.18', '2,570,278,795', 620),
        ('V.19', '⌊m/2⌋', 621), ('V.20', '0.898210', 622), ('V.21', '4,568,471', 624)]
def pins_ok(text):
    bad = []
    for e, p, n in pins:
        blk = re.search(rf'^\*\*{re.escape(e)} .*$', text, re.M)
        if not (blk and p in blk.group(0) and p in md(n)): bad.append(e)
    return bad
bad = pins_ok(at)
chk(f'atlas: {len(pins) - len(bad)} of {len(pins)} pinned numbers sit in their entry and in the origin build\'s own report ({bad})', not bad)
jl = lambda *p: [json.loads(l) for l in rd(*p).splitlines() if l.strip()]
new54 = sum(r['last'] - r['first'] + 1 for r in jl(ROOT, 'wt54batchE_626', 'raw', 'wt54_batchE.jsonl') if r.get('cleared'))
W54 = f'{10600 + new54:,}'
chk(f'atlas III.21: the weight-54 total {W54} = 615\'s 10,600 + {new54} parents from the cleared batches of 626\'s own ledger, and 626\'s report says so',
    f'**III.21 Weight 54 on {W54} cells.**' in at and W54 in md(626) and '10,600' in md(615))
fr = re.search(r'## Freshness.*?\n\n((?:\|.*\n)+)', at, re.S)
chk('atlas: the freshness table gains rows for the overtaken entries (II.19, II.20, II.25, III.19..22, IV.14, V.18, V.20, V.21)',
    bool(fr) and all(f'| {e} (' in fr.group(1) for e in ('II.19', 'II.20', 'II.25', 'III.19', 'III.20', 'III.21', 'III.22', 'IV.14', 'V.18', 'V.20', 'V.21')))
chk('atlas: Chapter VI rewritten where 601..629 moved it (VI.4 now H_max(26), VI.9 co-weight 13\'s last four leaves, VI.12 now tau_92)',
    '**VI.4 H_max(26).**' in at and '**VI.9 Co-weight 13\'s last four leaves.**' in at and '**VI.12 τ₉₂.**' in at and '**VI.4 H_max(25).**' not in at)
tb = re.search(r'## One table\n\n((?:\|.*\n)+)', at)
chk('atlas: the one table lists every new entry exactly once', bool(tb) and all(tb.group(1).count(f'| {e} |') == 1 for e in newids))
# ---- the lootbox
lb = rd(B, 'LOOTBOX_630.md')
def lb_ok(lb):
    okl = True; nrow = 0
    for n, d in FOLD.items():
        last = ([l for l in rd(ROOT, d, 'raw', 'verify.txt').splitlines() if l.strip()] or [''])[-1]
        v = re.search(r'(\d+) PASS, (\d+) FAIL', last); m = re.search(rf'^\| {n} \| `{d}/` \|.*\| (\d+) / (\d+) \|$', lb, re.M)
        okl &= bool(v) and bool(m) and m.groups() == v.groups() and v.group(2) == '0'; nrow += bool(m)
    return okl and nrow == 29, nrow
ok, nrow = lb_ok(lb)
chk(f'lootbox: {nrow} build rows (601..629), each count equal to that build\'s own verify.txt, all 0 FAIL', ok)
E2 = rd(RAW, 'gate630', 'E2_clean_gate.txt'); cg = [l for l in E2.splitlines() if l.startswith('CLEAN GATE:')]
import hashlib
def drift_ok(E2, gatedir):
    """the one allowed red suite: 507's V25 alone, flagging only key2audit400/raw/scoreboard_verify.txt, whose rewrite is shown by
    raw/drift630.json to predate the queue (mtime before the queue start, and identical to the queue-start snapshot) and which still
    matches that record now."""
    fails = re.findall(r'^   FAIL  (.*)$', E2 + '\n' + rd(gatedir, 'inner_gate.txt'), re.M)
    if len(fails) != 1 or not fails[0].startswith('507 v2release507: 24/25 '): return False
    v = rd(gatedir, 'verify507.txt'); fl = sorted(set(re.findall(r'^FAIL (V\d+) .*$', v, re.M)))
    mv = re.findall(r"moved \[(.*?)\]", v)
    try: d = json.loads(rd(RAW, 'drift630.json'))
    except ValueError: return False
    live = hashlib.sha256(open(os.path.join(ROOT, d['file']), 'rb').read()).hexdigest()
    return (fl == ['V25'] and mv and all(m == "'key2audit400/raw/scoreboard_verify.txt'" for m in mv) and d['rewritten_before_queue'] is True
            and d['now']['sha256'] == d['queue_start_snapshot']['sha256'] == live and d['snapshot_507']['size'] == d['now']['size'])
base = bool(cg) and 'UNTOUCHED (0 bytes, 0 timestamps)' in cg[-1] and 'fault injection 4/4 caught' in cg[-1] and all(f'Key 7.{k} fault test 4/4' in cg[-1] for k in (2, 3, 4))
passed = base and 'all suites pass' in cg[-1] and cg[-1].split('->')[-1].strip().startswith('PASSED')
dev = base and not passed and drift_ok(E2, os.path.join(RAW, 'gate630', 'gate'))
chk('clean gate record: real tree UNTOUCHED (0 bytes, 0 timestamps), 4/4 archive faults, comparer OK, Key 7.2, 7.3 and 7.4 fault tests 4/4, and every suite passes'
    + (' except 507\'s V25, whose only flag is a Key 2 timing log rewritten before this queue began (raw/drift630.json): logged deviation' if dev else ''), passed or dev)
chk('lootbox: the clean-gate line is quoted from the gate record, and the score says strict 5/7, workshop 6/7 with no 6/7 claim',
    bool(cg) and cg[-1] in lb and 'Strict **5/7**, workshop **6/7**' in lb and 'no 6/7 claim is made' in lb)
ig = rd(RAW, 'gate630', 'gate', 'inner_gate.txt')
chk('clean gate covered per-build verifiers across 416..629 (extended tier + early + era stages) and the Key 7.4 referee in the core tier',
    all(re.search(rf'PASS  {n} ', ig) for n in (416, 503, 551, 592, 594, 600, 601, 615, 618, 620, 624, 626, 627, 628, 629)) and 'key74_arena.py --verify --full' in ig)
ft = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'key74arena629', 'scripts', 'key74_arena.py'), '--fault-test'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('live: the Key 7.4 fault test catches 4/4 (weight-54 batch dropped, K = 25 root twice, reach coefficient + 1, census exponent moved)', ft.returncode == 0 and 'FAULT TEST: 4/4 planted faults caught' in ft.stdout)
chk('every build 601..629 passed its own exit gate (raw/exitgate.txt says GATE PASS)', all(re.search(r'^GATE PASS$', rd(ROOT, d, 'raw', 'exitgate.txt'), re.M) for d in FOLD.values()))
ql = rd(RAW, 'queue_log.txt')
qb = sorted({int(x) for x in re.findall(r'build (\d{3}) \S+ GATE PASS', ql)})
chk(f'queue log: raw/queue_log.txt records GATE PASS for every build 601..629 ({len(qb)} builds)', qb == list(range(601, 630)))
left = [x for x in os.listdir('/tmp') if re.match(r'b(60\d|61\d|62\d)_', x)]
chk(f'/tmp: no scratch left from builds 601..629 ({left})', not left)
for f in ('ATLAS_1_629.md', 'LOOTBOX_630.md', 'build630.md'):
    _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(B, f)], capture_output=True, text=True, env=env)
    chk(f'namescan411 {f}: 0 hits', 'NAME SCAN CLEAN' in _s.stdout)
# planted faults (each feeds a mutated copy to the same check function used above)
lb_bad = re.sub(r'^(\| 618 \| `[^`]+` \|.*\| )(\d+)( / 0 \|)$', lambda m: f'{m.group(1)}{int(m.group(2)) + 1}{m.group(3)}', lb, count=1, flags=re.M)
chk('fault 1: the 618 lootbox count nudged by one -> the lootbox check rejects it', lb_bad != lb and not lb_ok(lb_bad)[0])
at_bad = at.replace('*Tag:* COMPUTER-ASSISTED. *Origin:* 588, 619.', '*Tag:* MEASURED. *Origin:* 588, 619.', 1)
chk('fault 2: entry IV.15 retagged MEASURED -> the tag test rejects it', at_bad != at and not entry_ok(at_bad, 'IV.15')[0])
at_bad2 = at.replace('2,570,278,795', '2,570,278,796', 1)
chk('fault 3: the n = 78 node count in V.18 nudged by one -> the pin test no longer finds it in 620\'s report', at_bad2 != at and 'V.18' in pins_ok(at_bad2))
at_bad3 = at.replace('*Reproduce:* `rungalattice622/scripts/verify622.py`', '*Reproduce:* `rungalattice622/scripts/verify6222.py`', 1)
chk('fault 4: a reproduce pointer to a file that does not exist -> the pointer test rejects it', at_bad3 != at and not entry_ok(at_bad3, 'V.20')[1])
if dev:
    chk('fault 5: a second red suite added to the gate record -> the 507 deviation no longer applies', not drift_ok(E2 + '\n   FAIL  589 cyclesL64_589: 25/26  (9 s, rc 1)\n', os.path.join(RAW, 'gate630', 'gate')))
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
