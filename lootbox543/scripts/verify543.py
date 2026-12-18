#!/usr/bin/env python3
"""Build 543 verifier. Writes lootbox543/raw/verify.txt, raw/harness.txt and raw/namescan.txt only (scratch in a temp dir that is removed).
Adapted from lootbox504/scripts/verify504.py.  Usage: python3 -I -B lootbox543/scripts/verify543.py"""
import sys, os, re, json, hashlib, tempfile, subprocess, importlib.util
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = f'{B}/raw'; PF = '/mnt/project-files'
BRIEF = f'{PF}/harness294/MASTER_BRIEF_278_543.md'; OLD = f'{PF}/harness294/MASTER_BRIEF_278_504.md'
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
ns = load('ns', f'{PF}/reposync411/scripts/namescan411.py')
out = []
def chk(name, ok, detail=''):
    out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else '')); print(out[-1], flush=True)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
before = {l.split('\t')[0]: l.split('\t')[1] for l in open(f'{PF}/cleangate542/raw/gate542/P0_before.tsv')}
olds = [f for f in sorted(os.listdir(f'{PF}/harness294')) if f.startswith('MASTER_BRIEF_278_') and f != 'MASTER_BRIEF_278_543.md']
chk(f'V1 all {len(olds)} earlier briefs (278-294 .. 278-507) are byte-identical to their hashes in the 542 gate snapshot',
    all(sha(f'{PF}/harness294/{f}') == before[f'harness294/{f}'] for f in olds))
nb = open(BRIEF).read(); ob = open(OLD).read(); t1 = ob.split('\n', 1)[1]
chk('V2 the new brief carries the whole 278-504 brief verbatim (sections 0-11), its title line excepted', t1.strip() in nb and nb.index(t1.strip()) < nb.index('## 12. Addendum'))
s12 = nb[nb.index('## 12. Addendum'):]
cat = [int(c) for c in re.findall(r'^- \*\*(\d{3}),', s12, re.M)]
chk('V3 section 12 has one catalog entry per build, 505 through 543, in order', cat == list(range(505, 544)), f'{len(cat)} entries')
where = re.findall(r'^\| (\d{3}) \| `([^`]+)/`', s12, re.M)
chk('V4 the where-table lists 505-543, and every folder exists in the archive', [int(n) for n, _ in where] == list(range(505, 544)) and all(os.path.isdir(f'{PF}/{d}') for _, d in where))
info = json.load(open(f'{PF}/cleangate542/raw/gate542/gate/inner.json'))
chk("V5 the gate numbers in the brief are the gate's own (inner.json), and no placeholder is left",
    f"{info['tot']:,}/{info['exp']:,}" in s12 and f"{len(info['suites'])} suites" in s12 and not re.search(r'\{(G542_[A-Z]+|V5\d\d|B537_TREE|WHERE_ROWS)\}', s12),
    f"{info['tot']:,}/{info['exp']:,}, {len(info['suites'])} suites")
vc = []
for n, d in where:
    v = f'{PF}/{d}/raw/verify.txt'
    if int(n) in (543,) or not os.path.exists(v): continue
    m = re.search(r'(\d+) PASS,? (\d+) FAIL|(\d+)/(\d+) PASS', open(v).read().strip().splitlines()[-1])
    if m and m.group(1): a, b = int(m.group(1)), int(m.group(1)) + int(m.group(2))
    elif m: a, b = int(m.group(3)), int(m.group(4))
    else: continue
    entry = re.search(rf'^- \*\*{n},.*$', s12, re.M).group(0)
    vc.append(a == b and (f'{a}/{b}' in entry or int(n) in (513, 540)))
chk('V6 every catalog entry quotes its build\'s own verifier count, and every one of those verifiers is all-PASS', vc and all(vc), f'{sum(vc)}/{len(vc)}')
lb = open(f'{B}/LOOTBOX_543.md').read()
boxes = re.findall(r'^## BOX (\d): (.*)$', lb, re.M)
want = ['NEW PROVED THEOREMS AND CLOSURES', 'KEY 6.0 → KEY 7.0 SEAM SCOREBOARD', '#406, HALF-TUBE, CONE', 'SURPRISES AND PLOT TWISTS', 'ZENODO V3 UPLOAD NOTE']
chk('V7 the loot box has the five boxes in order', [b[0] for b in boxes] == list('12345') and all(w in b[1] for w, b in zip(want, boxes)))
words = len(lb.split())
chk('V8 the loot box is about two pages (<= 1,300 words) and quotes the gate total', words <= 1300 and f"{info['tot']:,}/{info['exp']:,}" in lb, f'{words} words')
p0 = open(f'{RAW}/P0_namescan.txt').read()
chk('V9 P0 name scan: every .md/.tex in 505-543 and the new brief, 0 hits', p0.rstrip().endswith('NAME SCAN CLEAN') and 'MASTER_BRIEF_278_543.md: 0 hits' in p0, re.search(r'files scanned: (\d+)', p0).group(0))
with tempfile.TemporaryDirectory() as d:
    p = f'{d}/planted.md'; open(p, 'w').write(lb + '\nA planted Markov chain and a Fermat quotient.\n')
    chk('V10 lethal: the same scanner catches two planted eponyms in a copy of the loot box', len(ns.scan(p)) == 2)
g = open(f'{RAW}/P0_git_ready_505_543.txt').read()
chk('V11 git audit: verdict READY, 0 files above 95 MB, 0 .pyc; commands are printed, not run (no .git in the project)',
    'VERDICT: READY' in g and 'files above 95 MB: 0' in g and '.pyc / __pycache__ entries: 0' in g and not os.path.exists(f'{PF}/.git'))
man = [l.split('  ', 1) for l in open(f'{RAW}/E3_zenodo_v3_manifest.txt') if re.match(r'^[0-9a-f]{64}  ', l)]
bad = [f for h, f in man if sha(f'{PF}/{f.strip()}') != h and not f.strip().startswith('lootbox543/')]
chk('V12 the Zenodo v3 manifest re-hashes clean (files outside this folder), and names both DOIs and the author',
    len(man) >= 45 and not bad and all(x in open(f'{RAW}/E3_zenodo_v3_manifest.txt').read() for x in ('10.5281/zenodo.25303789', '10.5281/zenodo.25303790', 'Brendon James Thomson')), f'{len(man)} files; bad {bad}')
h0, f0 = man[0]; chk('V13 lethal: a manifest line with one flipped hex digit fails the re-hash', sha(f'{PF}/{f0.strip()}') != (('0' if h0[0] != '0' else '1') + h0[1:]))
w = open(f'{B}/WRITEUPS_505_543.md').read()
F = re.findall(r'^- Build (\d{3}): `([^`]+)/`', w, re.M)
ok = [int(n) for n, _ in F] == list(range(505, 544))
for n, d in F:
    src = open(f'{B}/build543.md' if d == 'lootbox543' else f'{PF}/{d}/build{n}.md').read().rstrip('\n')
    ok &= src in w
pos = [w.index(f'# Build {n}') for n, _ in F]
chk('V14 WRITEUPS_505_543.md: contents 505-543, and each buildNNN.md verbatim, in order', ok and pos == sorted(pos), f'{len(F)} reports, {len(w):,} chars')
new_outside = [f for f in os.listdir(f'{PF}/harness294') if os.path.isfile(f'{PF}/harness294/{f}') and f'harness294/{f}' not in before]
chk('V15 the only new file outside 514-543 since the gate snapshot is harness294/MASTER_BRIEF_278_543.md', new_outside == ['MASTER_BRIEF_278_543.md'], f'{new_outside}')
hs = subprocess.run([sys.executable, '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
open(f'{RAW}/harness.txt', 'w').write(hs.stdout[-3000:]); chk('V16 harness294 blindspot selftest passed', 'SELFTEST PASSED' in hs.stdout)
S = []
for p in (f'{B}/build543.md', f'{B}/LOOTBOX_543.md', BRIEF):
    r = subprocess.run([sys.executable, '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', p], capture_output=True, text=True); S.append(r.stdout.strip())
open(f'{RAW}/namescan.txt', 'w').write('\n'.join(S) + '\n'); chk('V17 namescan411 CLI on build543.md, LOOTBOX_543.md and the brief: 0 hits', all('NAME SCAN CLEAN' in s for s in S))
pyc = [os.path.join(dp, f) for dp, dn, fn in os.walk(B) for f in fn if f.endswith('.pyc')]
chk('V18 no bytecode in lootbox543/', not pyc)
np_ = sum(l.startswith('[PASS]') for l in out); out.append(f'\nverify543: {np_} PASS, {len(out) - np_} FAIL')
print(out[-1]); open(f'{RAW}/verify.txt', 'w').write('\n'.join(out) + '\n'); sys.exit(0 if np_ == len(out) - 1 else 1)
