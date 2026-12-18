#!/usr/bin/env python3
"""Build 472 verifier. Writes readonlygate472/raw/verify.txt only.
Run from the project root: python3 -I -B readonlygate472/scripts/verify472.py
It does not re-run the 20-minute gate; it re-checks the gate's records and re-runs the pieces that are cheap:
the comparer on a fresh synthetic tree (lethal controls), the --inner refusal outside the copy, and a live re-hash
of 300 archive files against the snapshot taken before the gate."""
import sys, os, re, json, random, hashlib, subprocess, tempfile, importlib.util
sys.dont_write_bytecode = True
ROOT = '/mnt/project-files'; B = f'{ROOT}/readonlygate472'; RAW = f'{B}/raw'
spec = importlib.util.spec_from_file_location('cg', f'{B}/scripts/clean_gate472.py'); cg = importlib.util.module_from_spec(spec); spec.loader.exec_module(cg)
out = []; npass = 0; ntot = 0
def chk(name, ok, detail=''):
    global npass, ntot
    ntot += 1; npass += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else ''))

e2 = open(f'{RAW}/E2_clean_gate.txt').read()
last = [l for l in e2.splitlines() if l.startswith('CLEAN GATE')][-1]
chk('V1 the gate verdict line reads PASSED', last.rstrip().endswith(')') and '-> PASSED' in last, last[:160])
m = re.search(r'changed (\d+), new (\d+), missing (\d+)', e2)
chk('V2 real tree after the gate: 0 changed, 0 new, 0 missing', m and m.groups() == ('0', '0', '0'), m.group(0) if m else 'no line')
m = re.search(r'(\d+) pre-existing \.pyc entries, (\d+) new', e2)
chk('V3 no new bytecode anywhere in the real tree', m and m.group(2) == '0', m.group(0) if m else 'no line')
info = json.load(open(f'{RAW}/gate/inner.json'))
chk('V4 every suite green inside the copy', info['allok'] and all(s[3] for s in info['suites']), f"{sum(s[3] for s in info['suites'])}/{len(info['suites'])} suites")
chk('V5 live check total equals the expected total, and is above 1,000', info['tot'] == info['exp'] and info['tot'] >= 1000, f"{info['tot']} / {info['exp']}")
chk('V6 the two in-copy fault injections turned their suites red', info['fault_verifier'] and info['fault_raw'])
m = re.search(r'copied (\d+) files .*byte-identical to the snapshot: (\w+)', e2)
chk('V7 the scratch copy was byte-identical to the snapshot before the suites ran', m and m.group(2) == 'True', m.group(0) if m else '')
# live re-hash of 300 random archive files against P0_before.tsv
rows = [l.rstrip('\n').split('\t') for l in open(f'{RAW}/P0_before.tsv')]
arch = [r for r in rows if re.match(r'^[a-z0-9_]*?(\d+)/', r[0]) and not r[0].startswith(('seampaper473/', 'lootbox474/'))
        and int(re.match(r'^[a-z0-9_]*?(\d+)/', r[0]).group(1)) <= 471 and r[1] != 'LINK']
random.seed(472); sample = random.sample(arch, min(300, len(arch)))
bad = [r[0] for r in sample if cg._hash(f'{ROOT}/{r[0]}')[0] != r[1]]
chk('V8 300 random archive files (folders up to 471) still hash to their pre-gate SHA-256', not bad and len(sample) == 300, f'{len(sample)} re-hashed, {len(bad)} differ')
chk('V9 the snapshot covers the whole archive (>= 7,000 files, SHA-256 hex on every row)', len(rows) >= 7000 and all(re.fullmatch(r'[0-9a-f]{64}|LINK', r[1]) for r in rows), f'{len(rows)} rows')
# lethal controls on a fresh synthetic tree
with tempfile.TemporaryDirectory() as d:
    for i in range(6): open(f'{d}/f{i}', 'w').write(f'line {i}\n')
    os.makedirs(f'{d}/sub'); open(f'{d}/sub/g', 'w').write('g\n')
    s0 = cg.snapshot(d)
    s0b = cg.snapshot(d)
    chk('V10 control: an untouched tree compares clean', cg.compare(s0, s0b) == ([], [], []))
    open(f'{d}/f2', 'r+').write('L')
    s1 = cg.snapshot(d); chk('V11 lethal control: a one-byte overwrite (same size) is caught', cg.compare(s0, s1)[0] == ['f2'])
    st = os.stat(f'{d}/f4'); os.utime(f'{d}/f4', ns=(st.st_atime_ns, st.st_mtime_ns + 1000))
    s2 = cg.snapshot(d); chk('V12 lethal control: a timestamp-only touch is caught', cg.compare(s1, s2)[0] == ['f4'])
    open(f'{d}/sub/new.pyc', 'wb').write(b'\0'); os.remove(f'{d}/f5')
    s3 = cg.snapshot(d); c = cg.compare(s2, s3)
    chk('V13 lethal control: a new .pyc and a deleted file are both caught', c[1] == ['sub/new.pyc'] and c[2] == ['f5'])
# the inner gate must refuse to run on anything that is not the scratch copy. The test points a private copy of the
# gate at an empty directory (no marker), so it can never start a suite, inside or outside a gate run.
IN_COPY = os.path.exists(f'{ROOT}/.cg472_copy_marker')
with tempfile.TemporaryDirectory() as d:
    os.makedirs(f'{d}/empty'); src = open(f'{B}/scripts/clean_gate472.py').read()
    open(f'{d}/cg.py', 'w').write(src.replace("REAL = '/mnt/project-files'", f"REAL = '{d}/empty'", 1))
    r = subprocess.run(['python3', '-I', '-B', f'{d}/cg.py', '--inner', f'{d}/res'], capture_output=True, text=True, cwd=d)
    chk('V14 lethal control: --inner on a tree without the copy marker refuses before running any suite',
        r.returncode != 0 and 'refusing to run' in r.stderr and not os.path.exists(f'{d}/res/inner.json'), f'rc {r.returncode}')
chk('V15 the scratch root /tmp/cg472 was removed after the gate' + (' (skipped: running inside a gate copy, where it must exist)' if IN_COPY else ''),
    IN_COPY or not os.path.exists('/tmp/cg472'))
out.append(f'VERIFY 472: {npass}/{ntot}')
open(f'{RAW}/verify.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
sys.exit(0 if npass == ntot else 1)
