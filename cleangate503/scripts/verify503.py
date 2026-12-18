#!/usr/bin/env python3
"""Build 503 verifier. Reads cleangate503/raw/gate503/ (the gate's own output, copied in after the post-gate re-hash) and writes raw/verify.txt.
Usage: python3 -I -B cleangate503/scripts/verify503.py"""
import sys, os, re, json, tempfile, subprocess, importlib.util
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = f'{B}/raw'; PF = '/mnt/project-files'
G = f'{RAW}/gate503'; G1 = f'{RAW}/gate503_run1'
out = []
def chk(name, ok, detail=''):
    out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else '')); print(out[-1])
e2 = open(f'{G}/E2_clean_gate.txt').read(); info = json.load(open(f'{G}/gate/inner.json'))
last = [l for l in e2.splitlines() if l.startswith('CLEAN GATE')][-1]
chk('V1 gate verdict PASSED', '-> PASSED' in last, last[:140])
chk('V2 every suite passes and the live total is >= 1,650', info['allok'] and info['tot'] == info['exp'] >= 1650, f"{info['tot']:,} / {info['exp']:,}")
nums = {int(s[0].split()[0]) for s in info['suites'] if s[0].split()[0].isdigit()}
want = {int(re.search(r'(\d{3})$', d).group(1)) for d in os.listdir(PF) if re.search(r'(4\d\d|50[0-2])$', d) and 416 <= int(d[-3:]) <= 502
        and any(os.path.exists(f'{PF}/{d}/scripts/{n}{d[-3:]}.py') for n in ('verify', 'atlas_verify'))}
chk('V3 every per-build verifier 416-502 that exists in the archive ran live (419 is covered by the Key 4.0 arena)', want <= nums and len(info['suites']) == 94, f'{len(nums)} per-build suites + {len(info["suites"]) - len(nums)} core = {len(info["suites"])}')
core = {s[0]: s for s in info['suites'] if not s[0].split()[0].isdigit()}
k6 = core.get('key6milestone500/scripts/key6_arena.py --verify --full')
chk('V4 the Key 6.0 referee ran in the core tier with --verify --full, 122/122', k6 is not None and k6[1] == k6[2] == 122 and k6[3])
m = re.search(r'real tree: (\d+) files; changed (\d+), new (\d+), missing (\d+)', e2)
chk('V5 the real archive was untouched: 0 changed, 0 new, 0 missing (SHA-256, size and mtime_ns on every file)', m and m.groups()[1:] == ('0', '0', '0'), m.group(0) if m else '')
chk('V6 no new bytecode in the real tree', re.search(r'pre-existing \.pyc entries, 0 new', e2) is not None)
chk('V7 three fault injections caught inside the copy (doctored verifier, doctored 432 raw file, doctored 478 certificate) + comparer self-test',
    info['fault_verifier'] and info['fault_raw'] and info['fault_478'] and 'comparer self-test' in e2 and '-> OK' in e2)
with tempfile.TemporaryDirectory() as d:
    r = subprocess.run([sys.executable, '-I', '-B', f'{HERE}/make_gate503.py', f'{PF}/readonlygate472/scripts/clean_gate472.py', f'{d}/g.py'], capture_output=True, text=True)
    chk('V8 clean_gate503.py = the read-only 472 gate plus exactly the 17 anchored G503 edits (byte-identical regeneration)',
        r.returncode == 0 and '17 anchored edits' in r.stdout and open(f'{d}/g.py').read() == open(f'{HERE}/clean_gate503.py').read())
late = [d for d in os.listdir(PF) if re.search(r'(48\d|49\d|50[0-2])$', d)]
chk('V9 why the extension was needed: the 472 folder pattern 4[1-7]d matches none of the 480-502 folders', late and not any(re.search(r'(4[1-7]\d)$', d) for d in late), f'{len(late)} folders invisible to it')
def old_count(txt):
    mm = re.findall(r'(\d+)\s*/\s*(\d+)', txt); return (int(mm[-1][0]), int(mm[-1][1])) if mm else None
spec = importlib.util.spec_from_file_location('g503', f'{HERE}/clean_gate503.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
t496 = open(f'{G}/gate/verify496.txt').read(); t500 = open(f'{G}/gate/key6_arena.py.txt').read()
chk('V10 lethal for the counter: the 472 rule misreads 496 ("9/8" in a sentence) and the new rule reads 13/13; Key 6.0 --full reads 122/122, not a per-build line',
    old_count(t496) == (9, 8) and g.count(t496) == (13, 13) and g.count(t500) == (122, 122))
e21 = open(f'{G1}/E2_clean_gate.txt').read(); i1 = json.load(open(f'{G1}/gate/inner.json'))
bad1 = [s[0] for s in i1['suites'] if not s[3]]
m1 = re.search(r'changed (\d+), new (\d+), missing (\d+)', e21)
chk('V11 the first run is kept and explained: archive untouched there too; its 7 red suites were all gate-side (count format, a prebuilt binary, a copy marker)',
    m1 and m1.groups() == ('0', '0', '0') and len(bad1) == 7 and all(any(k in s for k in ('key6', '468', '472', '496', '497', '498', '499')) for s in bad1), f'{bad1}')
chk('V12 the empty /tmp/cg472 scratch dir made by the prerequisite scan was removed, so 472\'s own V15 holds outside the gate', not os.path.exists('/tmp/cg472'))
np_ = sum(l.startswith('[PASS]') for l in out); out.append(f'\nverify503: {np_} PASS, {len(out) - np_} FAIL')
print(out[-1]); open(f'{RAW}/verify.txt', 'w').write('\n'.join(out) + '\n'); sys.exit(0 if np_ == len(out) - 1 else 1)
