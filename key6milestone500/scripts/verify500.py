"""Build 500 verifier: runs the Key 6.0 arena in fast and full modes, scores it per layer, writes raw/verify.txt and raw/key6_full.txt."""
import sys
sys.dont_write_bytecode = True
import os, re, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARENA = os.path.join(HERE, 'key6_arena.py')
out = []
def check(ok, msg): out.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(out[-1])
t0 = time.time()
f = subprocess.run([sys.executable, '-I', '-B', ARENA, '--verify'], capture_output=True, text=True)
m = re.search(r'KEY 6.0 ARENA: (\d+)/(\d+) passed', f.stdout)
check(f.returncode == 0 and m and m.group(1) == m.group(2) and int(m.group(2)) >= 68, f'fast mode: {m.group(0) if m else "no score"} (need >= 68)')
cpu = re.search(r'referee CPU time ([\d.]+) s', f.stdout)
check(cpu and float(cpu.group(1)) < 1.5, f'fast mode CPU {cpu.group(1) if cpu else "?"} s < 1.5 s')
lines = [l for l in f.stdout.splitlines() if l.startswith('[')]
for k, name in ((1, 'layer 1 (Key 5.0 arena: Locks 1-4, 5a/5b as of 5.0, Lock 6)'), (2, 'layer 2 (seam locks S475-S479 + seam lethals)')):
    mm = re.search(rf'\(layer {k}: (\d+)/(\d+)', f.stdout)
    check(mm and mm.group(1) == mm.group(2), f'{name}: {mm.group(1)}/{mm.group(2)}' if mm else f'{name}: missing')
for pre, name in (('[PASS] K6-5a', 'K6 Lock 5a'),
                  ('[PASS] K6-5b', 'K6 Lock 5b'), ('[PASS] K6-F', 'K6 flags'), ('[PASS] K6-L', 'K6 lethals')):
    fail = pre.replace('PASS', 'FAIL'); np_ = sum(l.startswith(pre) for l in lines); nf = sum(l.startswith(fail) for l in lines)
    check(np_ > 0 and nf == 0, f'{name}: {np_} PASS, {nf} FAIL')
check(sum(1 for l in lines if l.startswith('[PASS] L6-')) == 6, 'Lock 6 (sign-quadrant law) all 6 checks present and green')
check(re.search(r'Key 6\.0 +locks 1-4 4/4 .*strict 5/7  workshop 6/7', f.stdout) is not None, 'scoreboard printed, Key 6.0 strict 5/7')
g = subprocess.run([sys.executable, '-I', '-B', ARENA, '--verify', '--full'], capture_output=True, text=True)
open(os.path.join(RAW, 'key6_full.txt'), 'w').write(g.stdout)
m2 = re.search(r'KEY 6.0 ARENA: (\d+)/(\d+) passed', g.stdout)
check(g.returncode == 0 and m2 and m2.group(1) == m2.group(2), f'full mode: {m2.group(0) if m2 else "no score"} (harness selftest, five per-build verifiers, two namescans)')
# lethal control on the verifier itself: a broken arena copy must fail
src = open(ARENA).read().replace("bad == 0 and n == 254", "bad == 0 and n == 255")
tmp = os.path.join('/tmp', 'key6_arena_broken500.py'); open(tmp, 'w').write(src.replace("HERE = os.path.dirname(os.path.abspath(__file__))", f"HERE = {HERE!r}"))
b = subprocess.run([sys.executable, '-I', '-B', tmp, '--verify'], capture_output=True, text=True); os.remove(tmp)
check(b.returncode != 0 and 'KEY 6.0 ARENA: 113/114' in b.stdout, 'lethal: an arena with one wrong class count exits non-zero (113/114)')
np_ = sum(l.startswith('[PASS]') for l in out); nf = len(out) - np_
out.append(f'\nverify500: {np_} PASS, {nf} FAIL  ({time.time() - t0:.1f} s wall)')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(out) + '\n'); print(out[-1])
