#!/usr/bin/env python3
"""Build 542 verifier. Reads cleangate542/raw/gate542/ (the gate's own output, copied in after the post-gate re-hash) and writes
raw/verify.txt, raw/harness.txt and raw/namescan.txt.  Adapted from cleangate503/scripts/verify503.py.
Usage: python3 -I -B cleangate542/scripts/verify542.py"""
import sys, os, re, json, tempfile, subprocess, importlib.util
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = f'{B}/raw'; PF = '/mnt/project-files'
G = f'{RAW}/gate542'
out = []
def chk(name, ok, detail=''):
    out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else '')); print(out[-1], flush=True)
e2 = open(f'{G}/E2_clean_gate.txt').read(); info = json.load(open(f'{G}/gate/inner.json'))
last = [l for l in e2.splitlines() if l.startswith('CLEAN GATE')][-1]
chk('V1 gate verdict PASSED', '-> PASSED' in last, last[:160])
chk('V2 every suite passes and the live total is >= 2,350', info['allok'] and info['tot'] == info['exp'] >= 2350, f"{info['tot']:,} / {info['exp']:,}")
nums = {int(s[0].split()[0]) for s in info['suites'] if s[0].split()[0].isdigit()}
want = {int(d[-3:]) for d in os.listdir(PF) if re.search(r'(4\d\d|5\d\d)$', d) and 416 <= int(d[-3:]) <= 541
        and any(os.path.exists(f'{PF}/{d}/scripts/{n}{d[-3:]}.py') for n in ('verify', 'atlas_verify'))}
chk('V3 every per-build verifier 416-541 that exists in the archive ran live', want <= nums, f'{len(nums)} per-build suites + {len(info["suites"]) - len(nums)} core = {len(info["suites"])}')
new = sorted(n for n in nums if n >= 510)
chk('V4 the widened pattern reached the builds 503 could not see: 510-541 all ran', new == [n for n in range(510, 542) if n in want] and len(new) == 32, f'{len(new)} suites from 510 on')
core = {s[0]: s for s in info['suites'] if not s[0].split()[0].isdigit()}
k61 = core.get('key61arena513/scripts/key61_arena.py --verify --full'); k7 = core.get('key7arena521/scripts/key7_arena.py --verify --full')
chk('V5 the Key 6.1 (153/153) and Key 7.0 (197/197) referees ran in the core tier with --verify --full',
    k61 is not None and k61[1] == k61[2] == 153 and k61[3] and k7 is not None and k7[1] == k7[2] == 197 and k7[3])
m = re.search(r'real tree: (\d+) files; changed (\d+), new (\d+), missing (\d+)', e2)
chk('V6 the real archive was untouched: 0 changed, 0 new, 0 missing (SHA-256, size and mtime_ns on every file)', m and m.groups()[1:] == ('0', '0', '0'), m.group(0) if m else '')
chk('V7 no new bytecode in the real tree', re.search(r'pre-existing \.pyc entries, 0 new', e2) is not None)
chk('V8 four fault injections caught inside the copy (doctored verifier, doctored 432 raw file, doctored 478 certificate, doctored 516 log) + comparer self-test',
    info['fault_verifier'] and info['fault_raw'] and info['fault_478'] and info.get('fault_516') and 'comparer self-test' in e2 and '-> OK' in e2)
with tempfile.TemporaryDirectory() as d:
    r = subprocess.run([sys.executable, '-I', '-B', f'{HERE}/make_gate542.py', f'{PF}/cleangate503/scripts/clean_gate503.py', f'{d}/g.py'], capture_output=True, text=True)
    chk('V9 clean_gate542.py = the read-only 503 gate plus exactly the 21 anchored G542 edits (byte-identical regeneration)',
        r.returncode == 0 and '21 anchored edits' in r.stdout and open(f'{d}/g.py').read() == open(f'{HERE}/clean_gate542.py').read())
late = [d for d in os.listdir(PF) if re.search(r'(51\d|52\d|53\d|54[01])$', d)]
chk("V10 why the widening was needed: 503's pattern 4dd|50d matches none of the 510-541 folders", late and not any(re.search(r'(4\d\d|50\d)$', d) for d in late), f'{len(late)} folders invisible to it')
spec = importlib.util.spec_from_file_location('g542', f'{HERE}/clean_gate542.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
t7 = open(f'{G}/gate/key7_arena.py.txt').read()
chk('V11 the counter reads the Key 7.0 --full summary as 197/197, and a doctored copy with one FAIL line reads lower (lethal)',
    g.count(t7) == (197, 197) and g.count(t7.replace('197/197 passed', '196/197 passed')) == (196, 197))
chk('V12 the gate scratch root /tmp/cg542 was removed after the run', not os.path.exists('/tmp/cg542'))
before = {l.split('\t')[0] for l in open(f'{G}/P0_before.tsv')}
ours = [p for p in before if p.startswith(('cleangate542/',))]
chk('V13 the snapshot excluded the gate\'s own folder and covered the whole archive (folders 1-541, uploads and harness)', not ours and len(before) == int(m.group(1)), f'{len(before):,} files')
h = subprocess.run([sys.executable, '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
open(f'{RAW}/harness.txt', 'w').write(h.stdout[-3000:]); chk('V14 harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build542.md'], capture_output=True, text=True).stdout
open(f'{RAW}/namescan.txt', 'w').write(ns); chk('V15 namescan411 on build542.md: 0 hits', 'NAME SCAN CLEAN' in ns)
pyc = [os.path.join(dp, f) for dp, dn, fn in os.walk(B) for f in fn if f.endswith('.pyc')]
chk('V16 no bytecode in cleangate542/', not pyc)
np_ = sum(l.startswith('[PASS]') for l in out); out.append(f'\nverify542: {np_} PASS, {len(out) - np_} FAIL')
print(out[-1]); open(f'{RAW}/verify.txt', 'w').write('\n'.join(out) + '\n'); sys.exit(0 if np_ == len(out) - 1 else 1)
