# Build 519 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify519.py
import os, sys, json, subprocess, random
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
P = json.load(open(os.path.join(RAW, 'P0.json')))
chk(f'P0: v2(e7 - e3) = 2 on all {len(P)} relays of the grid e3 = 5 mod 8, e7 = 1 mod 8', len(P) == 36 and all(v['v2'] for v in P.values()))
chk('P0: D_t / 8^t = 4 mod 8 on every relay (t < 13)', all(v['D'] for v in P.values()))
chk('P0: general carry-relay identity y_t + e3 = 9^t (r - S_t)/8^t: 0 violations on 36 x 3900 checks', all(v['carry_bad'] == 0 for v in P.values()))
chk('P0: every relay has exactly 2^9 = 512 corners at K = 10', all(v['corners10'] == 512 for v in P.values()))
# the letter-swap conjugacy y -> y + 4 maps relay (e3, e7) to (e7 - 4, e3 - 4): fresh check of the map on 5,000 random y per pair
def step(y, e3, e7): return (9*y + (e7 if y % 8 == 7 else e3)) // 8
random.seed(519); ok = True
for e3, e7 in ((5, 9), (13, 1), (21, 1), (5, 17)):
    for _ in range(5000):
        y = random.randrange(3, 1 << 60, 4)
        ok &= step(y, e3, e7) + 4 == step(y + 4, e7 - 4, e3 - 4)
chk('P0: letter-swap conjugacy step_(e3,e7)(y) + 4 = step_(e7-4, e3-4)(y + 4) on 20,000 random free starts', ok)
def lad(e3, e7): return {int(l.split()[1]): int(l.split()[3]) for l in open(os.path.join(RAW, f'E1_ladder_{e3}_{e7}.txt')) if l.startswith('K ')}
a, b = lad(5, 9), lad(5, 1); c, d = lad(5, 17), lad(13, 1)
chk('E1: (+5, +1) ladder = (+5, +9) ladder + 4 at every K = 2..54 (the conjugacy, exactly)', all(b[K] - a[K] == 4 for K in a if K >= 2))
chk('E1: (+13, +1) ladder = (+5, +17) ladder + 4 at every K = 2..54 (conjugacy plus an 8-shift)', all(d[K] - c[K] == 4 for K in c if K >= 2))
E = json.load(open(os.path.join(RAW, 'E2.json')))
chk('E1: all five ladders reach K = 54, replay exactly, and are monotone', all(v['Kmax'] == 54 and v['replay'] and v['mono'] for v in E.values()))
chk('E2: every fitted slope over K = 20..54 lies in [1.96, 2.06]', all(1.96 <= v['slope'] <= 2.06 for v in E.values()))
chk('E2: every mean log2 m_K / K over K = 20..54 lies in [1.98, 2.00]', all(1.98 <= v['mean_ratio'] <= 2.0 for v in E.values()))
# regression: (+5, +9) is B32 itself: matches cubemitm508's ladder K = 20..54
R508 = {}
for fn in ('P0_ladder_B32.txt', 'E1_ladder_B32.txt'):
    for l in open(os.path.join(ROOT, 'cubemitm508', 'raw', fn)):
        if l.startswith('K '): R508[int(l.split()[1])] = int(l.split()[3])
chk('regression: the (+5, +9) ladder equals cubemitm508\'s B32 ladder at every shared K = 20..54', all(a[K] == R508[K] for K in range(20, 55)))
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
# lethal control: B32P (+5, -7) has v2 = 2 too, and its ladder is stuck at the ghost 7
y = 7; k = 0
while k < 1000 and y % 4 == 3: y = step(y, 5, -7); k += 1
chk('lethal control: B32P (+5, -7) passes the same v2 invariant but 7 free-runs 1000 steps (positivity, not the invariant, is the engine)', P['5,-7']['v2'] and k == 1000)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build519.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build519.md: 0 hits', 'NAME SCAN CLEAN' in ns)
L.append(f'\nverify519: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
