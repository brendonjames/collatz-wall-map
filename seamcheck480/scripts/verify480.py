# Build 480 verifier: runs the Key 5.5 seam referee (with --full) and checks its score; writes raw/verify.txt and raw/seam55_full.txt.
import sys, os, re, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'seam55_check.py'), '--verify', '--full'], capture_output=True, text=True, timeout=900)
open(os.path.join(RAW, 'seam55_full.txt'), 'w').write(r.stdout + r.stderr)
L = []
def chk(ok, msg): L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1])
m = re.search(r'KEY 5.5 SEAM CHECK: (\d+)/(\d+) passed', r.stdout)
p, n = (int(m.group(1)), int(m.group(2))) if m else (0, 0)
chk(m is not None and p == n and n >= 30, f'seam55_check.py --verify --full: {p}/{n} (target >= 30/30)')
chk(r.returncode == 0, f'referee exit code {r.returncode}')
for tag in ('S475', 'S476', 'S477', 'S478', 'S479', 'L-', 'A-'):
    k = len(re.findall(rf'^\[PASS\] {re.escape(tag)}', r.stdout, re.M)); f = len(re.findall(rf'^\[FAIL\] {re.escape(tag)}', r.stdout, re.M))
    chk(k >= 4 and f == 0, f'lock {tag}: {k} PASS, {f} FAIL')
chk('A-key5' in r.stdout and '[PASS] A-key5' in r.stdout, 'Key 5.0 arena (key5arena450) still 55/55 inside the seam run')
q = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'seam55_check.py'), '--verify'], capture_output=True, text=True)
chk(q.returncode == 0 and re.search(r'SEAM CHECK: (\d+)/\1 passed', q.stdout) is not None, 'fast mode (no --full) also passes clean')
t = re.search(r'referee CPU ([\d.]+) s', q.stdout)
chk(t is not None and float(t.group(1)) < 30, f'fast mode CPU {t.group(1) if t else "?"} s < 30 s')
np_ = sum(l.startswith('[PASS]') for l in L)
L.append(f'\nverify480: {np_} PASS, {len(L) - np_} FAIL')
print(L[-1]); open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
