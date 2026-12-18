# Build 513 verifier. Writes raw/key61_fast.txt, raw/key61_full.txt, raw/verify.txt.   python3 -I -B scripts/verify513.py
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
DEPS = ['key6milestone500', 'key5arena450', 'seamcheck480', 'key4synthesis419']
def pycs():
    out = []
    for d in DEPS:
        for root, dirs, files in os.walk(os.path.join(ROOT, d)):
            out += [os.path.join(root, f) for f in files if f.endswith('.pyc')]
    return sorted(out)
before = pycs()
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
fast = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'key61_arena.py'), '--verify'], capture_output=True, text=True, env=env)
full = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'key61_arena.py'), '--verify', '--full'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'key61_fast.txt'), 'w').write(fast.stdout + fast.stderr); open(os.path.join(RAW, 'key61_full.txt'), 'w').write(full.stdout + full.stderr)
m = re.search(r'KEY 6.1 ARENA: (\d+)/(\d+) passed', fast.stdout); mf = re.search(r'KEY 6.1 ARENA: (\d+)/(\d+) passed', full.stdout)
chk(f'key61_arena.py --verify: {m.group(0) if m else "no summary"} (>= 135 required, all passing)', m and m.group(1) == m.group(2) and int(m.group(2)) >= 135 and fast.returncode == 0)
chk(f'key61_arena.py --verify --full: {mf.group(0) if mf else "no summary"}', mf and mf.group(1) == mf.group(2) and int(mf.group(2)) == int(m.group(2)) + 3 and full.returncode == 0)
t = re.search(r'referee CPU time ([\d.]+) s', fast.stdout)
chk(f'referee CPU time {t.group(1) if t else "?"} s < 1.5 s', t and float(t.group(1)) < 1.5)
l13 = re.search(r'\(layers 1-3: (\d+)/(\d+)\)', fast.stdout); n6 = int(l13.group(1)) if l13 and l13.group(1) == l13.group(2) else 0
n61 = len(re.findall(r'^\[PASS\] K61-', fast.stdout, re.M))
chk(f'layers 1-3 (Key 6.0 imported) contribute {n6} passing checks and layer 4 contributes {n61}', n6 >= 110 and n61 >= 35)
for tag in ('K61-5a-8', 'K61-5a-10', 'K61-5b-7', 'K61-5b-9', 'K61-F1', 'K61-F2', 'K61-SCORE', 'K61-L1', 'K61-L2'):
    chk(f'arena check {tag} present and passing', re.search(rf'^\[PASS\] {re.escape(tag)} ', fast.stdout, re.M) is not None)
chk('no .pyc files were written into the imported archive folders (key6milestone500, key5arena450, seamcheck480, key4synthesis419)', pycs() == before and before == [])
chk('full mode: harness294 --selftest passed inside the referee', '[PASS] K61-H ' in full.stdout)
for f in ('KEY6_1_SPEC.md', 'build513.md'):
    n = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', f)], capture_output=True, text=True)
    chk(f'namescan411 {f}: 0 hits', 'NAME SCAN CLEAN' in n.stdout and ': 0 hits' in n.stdout)
    open(os.path.join(RAW, 'namescan.txt'), 'a').write(n.stdout)
L.append(f'\nverify513: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
