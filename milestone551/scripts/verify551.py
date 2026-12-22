#!/usr/bin/env python3
"""Build 551 verifier. Writes milestone551/raw/verify.txt, raw/harness.txt and raw/namescan.txt only.
Adapted from lootbox543/scripts/verify543.py.  Usage: python3 -I -B milestone551/scripts/verify551.py"""
import sys, os, re, json, hashlib, tempfile, subprocess, importlib.util, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = f'{B}/raw'; ARCH = os.path.abspath(os.path.join(B, '..'))
PF = '/mnt/project-files'
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join(PF, *a)
BRIEF = A('harness294', 'MASTER_BRIEF_278_551.md'); OLD = A('harness294', 'MASTER_BRIEF_278_543.md')
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
ns = load('ns', A('reposync411', 'scripts', 'namescan411.py'))
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
out = []
def chk(name, ok, detail=''):
    out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else '')); print(out[-1], flush=True)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
G = f'{RAW}/gate551'
before = {l.split('\t')[0]: l.split('\t')[1] for l in open(f'{G}/P0_before.tsv')}
olds = [f for f in sorted(os.listdir(A('harness294'))) if f.startswith('MASTER_BRIEF_278_') and f != 'MASTER_BRIEF_278_551.md']
chk(f'V1 all {len(olds)} earlier briefs (278-294 .. 278-543) are byte-identical to their hashes in the 551 gate snapshot',
    all(sha(A('harness294', f)) == before[f'harness294/{f}'] for f in olds))
nb = open(BRIEF).read(); ob = open(OLD).read(); t1 = ob.split('\n', 1)[1]
chk('V2 the new brief carries the whole 278-543 brief verbatim (sections 0-12), its title line excepted', t1.strip() in nb and nb.index(t1.strip()) < nb.index('## 13. Addendum'))
s13 = nb[nb.index('## 13. Addendum'):]
cat = [int(c) for c in re.findall(r'^- \*\*(\d{3}),', s13, re.M)]
chk('V3 section 13 has one catalog entry per build, 544 through 551, in order', cat == list(range(544, 552)), f'{len(cat)} entries')
where = re.findall(r'^\| (\d{3}) \| `([^`]+)/`', s13, re.M)
chk('V4 the where-table lists 544-551, and every folder exists', [int(n) for n, _ in where] == list(range(544, 552)) and all(os.path.isdir(A(d)) for _, d in where))
info = json.load(open(f'{G}/gate/inner.json'))
chk("V5 the gate numbers in the brief are the gate's own (inner.json), and no placeholder is left",
    f"{info['tot']:,}/{info['exp']:,}" in s13 and f"{len(info['suites'])} suites" in s13 and not re.search(r'GATE_|\?/\?|\{\{', s13), f"{info['tot']:,}/{info['exp']:,}, {len(info['suites'])} suites")
vc = []
for n, d in where:
    if int(n) == 551: continue
    v = A(d, 'raw', 'verify.txt'); m = re.search(r'(\d+) PASS,? (\d+) FAIL', open(v).read().strip().splitlines()[-1])
    a, b = int(m.group(1)), int(m.group(1)) + int(m.group(2)); entry = re.search(rf'^- \*\*{n},.*$', s13, re.M).group(0)
    vc.append(a == b and f'{a}/{b}' in entry)
chk('V6 every catalog entry 544-550 quotes its build\'s own verifier count, and every one of those verifiers is all-PASS', len(vc) == 7 and all(vc), f'{sum(vc)}/{len(vc)}')
lb = open(f'{B}/LOOTBOX_551.md').read(); boxes = re.findall(r'^## BOX (\d): (.*)$', lb, re.M)
want = ['NEW PROVED THEOREMS AND CLOSURES', 'KEY 7.0 → KEY 7.1 SEAM SCOREBOARD', '#406 AND {2,3}-UNIT BENCHMARKS', 'SURPRISES AND PLOT TWISTS', 'THE GATE']
chk('V7 the loot box has the five boxes in order', [b[0] for b in boxes] == list('12345') and all(w in b[1] for w, b in zip(want, boxes)))
words = len(lb.split())
chk('V8 the loot box is about two pages (<= 1,300 words), quotes the gate total, and has no placeholder left', words <= 1300 and f"{info['tot']:,}/{info['exp']:,}" in lb and not re.search(r'GATE_|KEY71_|NCHUNK_|RESULT_', lb), f'{words} words')
t0 = time.process_time()
r = subprocess.run([sys.executable, '-I', '-B', f'{HERE}/key71_arena.py', '--verify', '--full'], capture_output=True, text=True, env=env)
m = re.search(r'KEY 7.1 ARENA: (\d+)/(\d+) passed', r.stdout)
chk('V9 live: key71_arena.py --verify --full passes every check (Key 7.0 layers + 544-550)', r.returncode == 0 and m and m.group(1) == m.group(2), m.group(0) if m else 'no summary')
r = subprocess.run([sys.executable, '-I', '-B', f'{HERE}/atlas_verify551.py'], capture_output=True, text=True, env=env)
m = re.search(r'atlas_verify551: (\d+) PASS, (\d+) FAIL', r.stdout)
chk('V10 live: atlas_verify551.py passes every check on ATLAS_1_550.md', r.returncode == 0 and m and m.group(2) == '0', m.group(0) if m else 'no summary')
g = open(f'{G}/E2_clean_gate.txt').read()
nums = {s[0].split()[0]: s for s in info['suites'] if re.match(r'^\d{3} ', s[0])}
new_ok = all(str(n) in nums and nums[str(n)][3] for n in range(544, 551))
chk('V11 clean gate: every suite PASS (544-550 included), real tree untouched (0 bytes, 0 timestamps), four fault injections caught',
    info['allok'] and 'UNTOUCHED (0 bytes, 0 timestamps)' in g and 'caught x4' in g and '-> PASSED' in g and new_ok,
    f"{info['tot']:,}/{info['exp']:,} across {len(info['suites'])} suites")
w = open(f'{B}/WRITEUPS_544_551.md').read(); F = re.findall(r'^- Build (\d{3}): `([^`]+)/`', w, re.M)
ok = [int(n) for n, _ in F] == list(range(544, 552))
for n, d in F: ok &= open(A(d, f'build{n}.md')).read().rstrip('\n') in w
pos = [w.index(f'# Build {n}') for n, _ in F]
chk('V12 WRITEUPS_544_551.md: contents 544-551, and each buildNNN.md verbatim, in order', ok and pos == sorted(pos), f'{len(F)} reports, {len(w):,} chars')
NEW = ['calendarzero544', 'rung3aclose545', 'coweight12close_546', 'dip70_72_547', 'threebitw4_close548', 'floors54_c_549', 'sevenbit_241_550', 'milestone551']
if os.path.isdir(f'{PF}/milestone551'):
    after = []
    for dp, dn, fn in os.walk(PF):
        rel = os.path.relpath(dp, PF)
        if rel.split(os.sep)[0] in NEW: dn[:] = []; continue
        after += [os.path.normpath(os.path.join(rel, f)) for f in fn]
    new_outside = sorted(f for f in after if f not in before)
    chk('V13 the only new file outside 544-551 since the gate snapshot is harness294/MASTER_BRIEF_278_551.md', new_outside == ['harness294/MASTER_BRIEF_278_551.md'], f'{new_outside[:5]}')
else:
    chk('V13 (working copy) the brief exists next to the archive copy of harness294', os.path.exists(BRIEF))
mds = [A(d, f) for d in NEW for f in sorted(os.listdir(A(d))) if f.endswith('.md')] + [BRIEF]
hits = {p: len(ns.scan(p)) for p in mds}
open(f'{RAW}/namescan.txt', 'w').write('\n'.join(f'{os.path.relpath(p, ARCH)}: {h} hits' for p, h in hits.items()) + ('\nNAME SCAN CLEAN\n' if not any(hits.values()) else '\n'))
chk('V14 name scan: every .md in 544-551 plus the new brief, 0 hits', not any(hits.values()), f'{len(mds)} files')
with tempfile.TemporaryDirectory() as d:
    p = f'{d}/planted.md'; open(p, 'w').write(lb + '\nA planted Markov chain and a Fermat quotient.\n')
    chk('V15 lethal: the same scanner catches two planted eponyms in a copy of the loot box', len(ns.scan(p)) == 2)
hs = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(f'{RAW}/harness.txt', 'w').write(hs.stdout[-3000:]); chk('V16 harness294 blindspot selftest passed', 'SELFTEST PASSED' in hs.stdout)
pyc = [os.path.join(dp, f) for d in NEW for dp, dn, fn in os.walk(A(d)) for f in fn if f.endswith('.pyc') or '__pycache__' in dp]
chk('V17 no bytecode in 544-551', not pyc, f'{len(pyc)} found')
np_ = sum(l.startswith('[PASS]') for l in out); out.append(f'\nverify551: {np_} PASS, {len(out) - np_} FAIL')
print(out[-1]); open(f'{RAW}/verify.txt', 'w').write('\n'.join(out) + '\n'); sys.exit(0 if np_ == len(out) - 1 else 1)
