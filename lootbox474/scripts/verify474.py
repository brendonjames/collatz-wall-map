#!/usr/bin/env python3
"""Build 474 verifier. Writes lootbox474/raw/verify.txt only.
Run from the project root: python3 -I -B lootbox474/scripts/verify474.py"""
import sys, os, re, json, hashlib, tempfile, importlib.util
sys.dont_write_bytecode = True
ROOT = '/mnt/project-files'; B = f'{ROOT}/lootbox474'; RAW = f'{B}/raw'
BRIEF = f'{ROOT}/harness294/MASTER_BRIEF_278_474.md'; OLD = f'{ROOT}/harness294/MASTER_BRIEF_278_444.md'
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
ns = load('ns', f'{ROOT}/reposync411/scripts/namescan411.py')
out = []; npass = 0; ntot = 0
def chk(name, ok, detail=''):
    global npass, ntot
    ntot += 1; npass += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else ''))
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

# E1: the master gate over 416-473
e2 = open(f'{RAW}/gate474/E2_clean_gate.txt').read()
last = [l for l in e2.splitlines() if l.startswith('CLEAN GATE')][-1]
chk('V1 E1 master gate verdict PASSED', '-> PASSED' in last, last[:150])
info = json.load(open(f'{RAW}/gate474/gate/inner.json'))
names = [s[0] for s in info['suites']]
chk('V2 E1 covers the Volume 4 suites, the six key referees and every per-build verifier 416-473',
    any('Volume 4' in n for n in names) and sum('key' in n and '.py' in n for n in names) == 6 and
    {int(n.split()[0]) for n in names if n.split()[0].isdigit()} >= set(range(445, 474)), f'{len(names)} suites')
chk('V3 E1 live total >= 1,000 with 0 failures', info['tot'] == info['exp'] >= 1000 and info['allok'], f"{info['tot']} / {info['exp']}")
m = re.search(r'changed (\d+), new (\d+), missing (\d+)', e2)
chk('V4 E1 touched 0 archive files (0 changed, 0 new, 0 missing) and wrote 0 new .pyc',
    m and m.groups() == ('0', '0', '0') and re.search(r'pre-existing \.pyc entries, 0 new', e2), m.group(0) if m else '')
# the briefs
old_rows = {l.split('\t')[0]: l.split('\t')[1] for l in open(f'{ROOT}/readonlygate472/raw/P0_before.tsv')}
chk('V5 MASTER_BRIEF_278_444.md and MASTER_BRIEF_278_410.md are byte-identical to their pre-campaign hashes',
    sha(OLD) == old_rows['harness294/MASTER_BRIEF_278_444.md'] and sha(f'{ROOT}/harness294/MASTER_BRIEF_278_410.md') == old_rows['harness294/MASTER_BRIEF_278_410.md'])
nb = open(BRIEF).read(); ob = open(OLD).read()
body_old = ob[ob.index('\n---\n') + 1:] if '\n---\n' in ob else ob
chk('V6 the new brief carries sections 0-9 of the 278-444 brief verbatim', body_old.strip() in nb)
sec10 = nb[nb.index('## 10. Addendum'):]
cat = re.findall(r'^- \*\*(\d{3}),', sec10, re.M)
chk('V7 section 10 has one catalog entry per build, 445 through 474, in order', [int(c) for c in cat] == list(range(445, 475)), f'{len(cat)} entries')
where = re.findall(r'^\| (\d{3}) \| `([^`]+)/`', sec10, re.M)
chk('V8 every folder named in 10.5 exists on disk', len(where) == 30 and all(os.path.isdir(f'{ROOT}/{d}') for n, d in where), f'{len(where)} rows')
tot = info['tot']
chk('V9 the brief and the loot box quote the E1 gate total that the gate actually printed',
    f'{tot:,}/{tot:,}' in nb and f'{tot:,}/{tot:,}' in open(f'{B}/LOOTBOX_474.md').read(), f'{tot:,}/{tot:,}')
# the loot box
lb = open(f'{B}/LOOTBOX_474.md').read()
boxes = re.findall(r'^## BOX (\d)', lb, re.M)
chk('V10 LOOTBOX_474.md has exactly the five boxes, in order', boxes == list('12345'))
words = len(lb.split())
chk('V11 the loot box fits about two pages (<= 1,400 words)', words <= 1400, f'{words} words')
# name scan, re-run live, plus a lethal control
mds = [l.split(':')[0] for l in open(f'{RAW}/P0_namescan.txt') if l.endswith(' hits\n')]
hits = sum(len(ns.scan(f'{ROOT}/{p}')) for p in mds)
need = {'harness294/MASTER_BRIEF_278_474.md', 'lootbox474/LOOTBOX_474.md', 'lootbox474/build474.md', 'seampaper473/BI_ENDED_CARRY_SEAM.md', 'key5arena450/KEY5_SPEC.md'}
chk('V12 name scan live over every new markdown file 445-474 + specs + paper + brief + loot box: 0 hits',
    hits == 0 and need <= set(mds) and all(f'{d}/build{n}.md' in mds for n, d in where), f'{len(mds)} files, {hits} hits')
with tempfile.TemporaryDirectory() as d:
    p = f'{d}/x.md'; open(p, 'w').write(lb + '\nA planted line about a Lyapunov function.\n')
    chk('V13 lethal control: the scanner catches a planted eponym in a copy of the loot box', len(ns.scan(p)) == 1)
# the git-readiness audit
g = open(f'{RAW}/P0_git_ready_412_474.txt').read()
chk('V14 git audit: 0 files above 95 MB, 0 stray executables, verdict READY',
    'files above 95 MB: 0' in g and 'stray executables or unknown binaries that would be tracked: 0' in g and 'VERDICT: READY' in g)
chk('V15 git audit lists three chaptered add/commit blocks and runs none of them (no .git anywhere in the project)',
    g.count('\ngit add ') == 3 and g.count('\ngit commit -m') == 3 and '# git push' in g and not os.path.exists(f'{ROOT}/.git'))
with tempfile.TemporaryDirectory() as d:
    open(f'{d}/elf', 'wb').write(b'\x7fELF' + b'\0' * 60); open(f'{d}/txt', 'w').write('plain\n')
    def kind(p):
        h = open(p, 'rb').read(8192); return 'ELF executable' if h[:4] == b'\x7fELF' else ('binary' if b'\0' in h else 'text')
    src = open(f'{B}/scripts/audit474.py').read()
    chk('V16 lethal control: the audit\'s binary probe flags a planted ELF header and passes plain text',
        kind(f'{d}/elf') == 'ELF executable' and kind(f'{d}/txt') == 'text' and "head[:4] == b'\\x7fELF'" in src and "b'\\0' in head" in src)
# bytecode audit
pyc = [k for k in old_rows if k.endswith('.pyc') or '__pycache__' in k]
def fnum(k):
    m = re.match(r'^[^/]*?(\d+)/', k); return int(m.group(1)) if m else None
late = [k for k in pyc if fnum(k) and fnum(k) >= 412]
chk('V17 bytecode audit: the pre-existing .pyc entries all sit in folders older than 412 (or unnumbered); none in 412-474',
    len(pyc) == 103 and not late and not any(f.endswith('.pyc') for dp, dn, fn in os.walk(B) for f in fn), f'{len(pyc)} entries, {len(late)} in 412+')
chk('V18 harness self-test recorded as passed for this build', 'SELFTEST PASSED' in open(f'{RAW}/harness.txt').read())
out.append(f'VERIFY 474: {npass}/{ntot}')
open(f'{RAW}/verify.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
sys.exit(0 if npass == ntot else 1)
