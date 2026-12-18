#!/usr/bin/env python3
"""Build 504 verifier. Writes lootbox504/raw/verify.txt only (scratch in a temp dir that is removed).
Usage: python3 -I -B lootbox504/scripts/verify504.py"""
import sys, os, re, json, hashlib, tempfile, importlib.util
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = f'{B}/raw'; PF = '/mnt/project-files'
BRIEF = f'{PF}/harness294/MASTER_BRIEF_278_504.md'; OLD = f'{PF}/harness294/MASTER_BRIEF_278_474.md'
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
ns = load('ns', f'{PF}/reposync411/scripts/namescan411.py')
out = []
def chk(name, ok, detail=''):
    out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else '')); print(out[-1])
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
before = {l.split('\t')[0]: l.split('\t')[1] for l in open(f'{PF}/cleangate503/raw/gate503/P0_before.tsv')}
chk('V1 the three earlier briefs (278-410, 278-444, 278-474) are byte-identical to their hashes in the 503 gate snapshot',
    all(sha(f'{PF}/harness294/{f}') == before[f'harness294/{f}'] for f in ('MASTER_BRIEF_278_410.md', 'MASTER_BRIEF_278_444.md', 'MASTER_BRIEF_278_474.md')))
nb = open(BRIEF).read(); ob = open(OLD).read(); t1 = ob.split('\n', 1)[1]
chk('V2 the new brief carries the whole 278-474 brief verbatim (sections 0-10), its title line excepted', t1.strip() in nb and nb.index(t1.strip()) < nb.index('## 11. Addendum'))
s11 = nb[nb.index('## 11. Addendum'):]
cat = [int(c) for c in re.findall(r'^- \*\*(\d{3}),', s11, re.M)]
chk('V3 section 11 has one catalog entry per build, 475 through 504, in order', cat == list(range(475, 505)), f'{len(cat)} entries')
where = re.findall(r'^\| (\d{3}) \| `([^`]+)/`', s11, re.M)
chk('V4 the where-table lists 475-504, and every folder exists in the archive', [int(n) for n, _ in where] == list(range(475, 505)) and all(os.path.isdir(f'{PF}/{d}') for _, d in where))
info = json.load(open(f'{PF}/cleangate503/raw/gate503/gate/inner.json'))
chk('V5 the gate numbers in the brief are the gate\'s own (inner.json): live checks, suites', f"{info['tot']:,}/{info['exp']:,}" in s11 and f"{len(info['suites'])} suites" in s11 and not re.search(r'\{(GATE_[A-Z]+|WHERE_ROWS)\}', s11),
    f"{info['tot']:,}/{info['exp']:,}, {len(info['suites'])} suites")
lb = open(f'{B}/LOOTBOX_504.md').read()
boxes = re.findall(r'^## BOX (\d): (.*)$', lb, re.M)
want = ['NEW PROVED THEOREMS AND CLOSURES', 'KEY 5.0 → KEY 6.0 SEAM SCOREBOARD', '#406, HALF-TUBE, CONE AND RUNG 3a', 'SURPRISES AND PLOT TWISTS', 'ZENODO V2 UPLOAD NOTE']
chk('V6 the loot box has the five boxes in order', [b[0] for b in boxes] == list('12345') and all(w in b[1] for w, b in zip(want, boxes)))
words = len(lb.split())
chk('V7 the loot box is about two pages (<= 1,300 words) and quotes the gate total', words <= 1300 and f"{info['tot']:,}/{info['exp']:,}" in lb, f'{words} words')
p0 = open(f'{RAW}/P0_namescan.txt').read()
chk('V8 P0 name scan: every .md/.tex in 475-504 and the new brief, 0 hits', p0.rstrip().endswith('NAME SCAN CLEAN') and 'MASTER_BRIEF_278_504.md: 0 hits' in p0, re.search(r'files scanned: (\d+)', p0).group(0))
with tempfile.TemporaryDirectory() as d:
    p = f'{d}/planted.md'; open(p, 'w').write(lb + '\nA planted Markov chain and a Fermat quotient.\n')
    chk('V9 lethal: the same scanner catches two planted eponyms in a copy of the loot box', len(ns.scan(p)) == 2)
g = open(f'{RAW}/P0_git_ready_475_504.txt').read()
chk('V10 git audit: verdict READY, 0 files above 95 MB, 0 .pyc; commands are printed, not run (no .git in the project)', 'VERDICT: READY' in g and 'files above 95 MB: 0' in g and '.pyc / __pycache__ entries: 0' in g and not os.path.exists(f'{PF}/.git'))
man = [l.split('  ', 1) for l in open(f'{RAW}/E3_zenodo_v2_manifest.txt') if re.match(r'^[0-9a-f]{64}  ', l)]
bad = [f for h, f in man if sha(f'{PF}/{f.strip()}') != h and not f.strip().startswith('lootbox504/')]
chk('V11 the Zenodo v2 manifest re-hashes clean (files outside this folder), and names both DOIs and the author',
    len(man) >= 40 and not bad and all(x in open(f'{RAW}/E3_zenodo_v2_manifest.txt').read() for x in ('10.5281/zenodo.25303789', '10.5281/zenodo.25303790', 'Brendon James Thomson')), f'{len(man)} files; bad {bad}')
h0, f0 = man[0]; chk('V12 lethal: a manifest line with one flipped hex digit fails the re-hash', sha(f'{PF}/{f0.strip()}') != (('0' if h0[0] != '0' else '1') + h0[1:]))
w = open(f'{B}/WRITEUPS_475_504.md').read()
F = re.findall(r'^- Build (\d{3}): `([^`]+)/`', w, re.M)
ok = [int(n) for n, _ in F] == list(range(475, 505))
for n, d in F:
    src = open(f'{B}/build504.md' if d == 'lootbox504' else f'{PF}/{d}/build{n}.md').read().rstrip('\n')
    ok &= src in w
pos = [w.index(f'# Build {n}') for n, _ in F]
chk('V13 WRITEUPS_475_504.md: contents 475-504, and each buildNNN.md verbatim, in order', ok and pos == sorted(pos), f'{len(F)} reports, {len(w):,} chars')
np_ = sum(l.startswith('[PASS]') for l in out); out.append(f'\nverify504: {np_} PASS, {len(out) - np_} FAIL')
print(out[-1]); open(f'{RAW}/verify.txt', 'w').write('\n'.join(out) + '\n'); sys.exit(0 if np_ == len(out) - 1 else 1)
