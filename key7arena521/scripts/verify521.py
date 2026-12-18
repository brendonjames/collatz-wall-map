# Build 521 verifier. Writes raw/verify.txt (and raw/key7_fast.txt / raw/key7_full.txt, the referee's own output).
#   python3 -I -B scripts/verify521.py
import os, sys, subprocess, re
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
fast = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'key7_arena.py'), '--verify'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'key7_fast.txt'), 'w').write(fast.stdout)
m = re.search(r'KEY 7.0 ARENA: (\d+)/(\d+) passed', fast.stdout)
chk(f'key7_arena.py --verify: {m.group(0) if m else "no summary"} (exit {fast.returncode}); >= 185 required', m and m.group(1) == m.group(2) and int(m.group(1)) >= 185 and fast.returncode == 0)
t = re.search(r'referee CPU time ([\d.]+) s', fast.stdout)
chk(f'referee CPU time {t.group(1) if t else "?"} s < 1.5 s', t and float(t.group(1)) < 1.5)
full = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'key7_arena.py'), '--verify', '--full'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'key7_full.txt'), 'w').write(full.stdout)
mf = re.search(r'KEY 7.0 ARENA: (\d+)/(\d+) passed', full.stdout)
chk(f'key7_arena.py --verify --full: {mf.group(0) if mf else "no summary"} (selftest, two name scans, .pyc scan)', mf and mf.group(1) == mf.group(2) and full.returncode == 0)
tags = re.findall(r'\[PASS\] (K7-[A-Za-z0-9-]+)', fast.stdout)
chk(f'layer 5 contributes {len(tags)} checks (Lock 5a {sum(t.startswith("K7-5a") for t in tags)}, Lock 5b {sum(t.startswith("K7-5b") for t in tags)}, verifiers {sum(t.startswith("K7-V") for t in tags)}, lethals {sum(t.startswith("K7-L") for t in tags)})',
    len(tags) >= 40 and sum(t.startswith('K7-L') for t in tags) >= 5)
chk('score: Key 7.0 strict 5/7, workshop 6/7 (no all-K / all-d lock closed)', 'Key 7.0      locks 1-4 4/4  5a 1/2 5b 1/2 6 1    strict 5/7  workshop 6/7' in fast.stdout)
src = open(os.path.join(HERE, 'key7_arena.py')).read()
chk('the referee imports key61_arena read-only (no copy of its code) and opens no file for writing', 'import key61_arena as K61' in src and "open(" in src and not re.search(r"open\([^)]*'[wa]'", src))
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
out = []
for f in ('KEY7_SPEC.md', 'build521.md'):
    ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', f)], capture_output=True, text=True).stdout
    out.append(ns); chk(f'namescan411 on {f}: 0 hits', 'NAME SCAN CLEAN' in ns)
open(os.path.join(RAW, 'namescan.txt'), 'w').write('\n'.join(out))
pyc = [os.path.join(dp, f) for b in ('key7arena521', 'key61arena513', 'key6milestone500', 'key5arena') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
chk('no .pyc in key7arena521 / key61arena513 / key6milestone500', not pyc)
L.append(f'\nverify521: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
