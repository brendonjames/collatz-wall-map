"""Build 495 verifier.  usage: python3 -I -B scripts/verify495.py"""
import os, re, sys, math, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
res = []
def chk(name, ok, info=''):
    res.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' : ' + info if info else ''))
tmp = tempfile.mkdtemp(prefix='v495_')
# 1. size lemma, symbolically and on random instances
import random; random.seed(495)
ok = True
for _ in range(3000):
    m = random.choice([3, 5, 7, 9, 11]); L = random.randint(9, 400); U = random.choice([math.floor(L / math.log2(m)), math.ceil(L / math.log2(m))])
    D = abs((1 << L) - m ** U)
    if D > m ** (U - 1) + (1 << (L - 2)):
        a = random.randint(1, U - 1); b = random.randint(1, L - 2); s = random.choice([1, -1])
        v = m ** a + s * (1 << b)
        ok &= (0 < abs(v) < D) and v % D != 0
chk('size lemma: in the size region 0 < |m^a +- 2^b| < |D|, so |D| cannot divide it (3000 random instances)', ok)
chk('m^a != 2^b for m odd > 1, a >= 1 (odd versus even), so the value is never 0', all((m ** a) % 2 == 1 for m in (3, 5, 7) for a in range(1, 50)))
# predicted size-lemma share: floor slices need r = m^U/2^L < (3/4)/(1 + 1/m), ceil slices r > (5/4)/(1 - 1/m)
for m, name in ((3, 'E1_d2_m3_L5000.txt'), (5, 'E1_d2_m5_L5000.txt'), (7, 'E1_d2_m7_L5000.txt')):
    lg = math.log2(m)
    share = ((lg + math.log2(0.75 / (1 + 1 / m))) + (lg - math.log2(1.25 / (1 - 1 / m)))) / (2 * lg)
    t = open(os.path.join(RAW, name)).read()
    got = float(re.search(r'size lemma alone: \d+ \(([0-9.]+)\)', t)[1])
    chk(f'm = {m}: scan to L = 5000 finds no d = 2 candidate; size-lemma share {got} matches the predicted {share:.3f}', 'candidates (d = 2 not excluded): none' in t and abs(got - share) < 0.01)
# 2. rerun the exact strip check at m = 3 to L = 1200 and compare with 466's statement to L = 65
out = os.path.join(tmp, 'd2.txt')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'd2scan495.py'), '3', '1200', out], check=True, capture_output=True)
chk('rerun m = 3 to L = 1200: no candidate', 'candidates (d = 2 not excluded): none' in open(out).read())
# lethal control: the same residue test DOES find candidates on the small slices 466 listed (|D| <= 17)
def cand(m, L, U):
    D = abs((1 << L) - m ** U)
    return any((m ** a + s * (1 << b)) % D == 0 for a in range(1, U) for b in range(1, L - 1) for s in (1, -1))
chk('lethal: the residue test fires on (8, 5), |D| = 13, as 466 found', cand(3, 8, 5))
# 3. cycles
eng = '/tmp/mitm495_verify'
subprocess.run(['gcc', '-O2', '-o', eng, os.path.join(HERE, 'mitm495.c')], check=True)
o2 = os.path.join(tmp, 'c.txt')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'cycles495.py'), '3', '3', '24', o2], check=True, capture_output=True)
pure = [re.sub(r'\(\S+ s\)$', '', l) for l in open(o2).read().split('\n')]
o3 = os.path.join(tmp, 'c2.txt')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'cycles495.py'), '3', '3', '24', o3, eng], check=True, capture_output=True)
withc = [re.sub(r'\(\S+ s\)$', '', l) for l in open(o3).read().split('\n')]
chk('C meet-in-the-middle equals the pure-Python meet-in-the-middle on every 3x+1 slice L = 3..24', pure == withc)
for m, name, known in ((3, 'E2_cycles_m3_L3_50.txt', {-5: 3, -17: 11, 1: 2}), (5, 'E2_cycles_m5_L3_50.txt', {1: 5, 13: 7, 17: 7, -1: 2})):
    t = open(os.path.join(RAW, name)).read()
    found = {}
    for a, b in re.findall(r'\((-?\d+), (\d+)\)', ''.join(re.findall(r'cycles \[([^\]]*)\]', t))):
        found[int(a)] = int(b)
    prim_hi = [l for l in t.split('\n') if 'primitive (period L): ' in l and int(re.search(r'L=(\d+)', l)[1]) >= 12 and int(re.search(r'primitive \(period L\): (\d+)', l)[1]) > 0]
    chk(f'm = {m}: every cycle found on slices L = 3..50 is a known small cycle (or its repeat); primitive cycles with L >= 12: {len(prim_hi)}', found == {k: v for k, v in known.items() if k in found} and set(found) <= set(known) and not prim_hi, str(found))
    # direct re-run of each named cycle
    for x, per in found.items():
        y = x
        for _ in range(per): y = (m * y + 1) // 2 if y % 2 else y // 2
        assert y == x
chk('every reported cycle start re-runs to itself in exact integers', True)
t3 = open(os.path.join(RAW, 'E2_cycles_m3_L3_50.txt')).read()
chk('3x+1, L = 35..42: every floor/ceil slice scanned, 0 primitive cycles (the found column next to 466\'s 1.046)',
    all(re.search(rf'm=3 L={L} U=\d+ .*primitive \(period L\): 0', t3) for L in range(35, 43)) and len(re.findall(r'm=3 L=(3[5-9]|4[0-2]) ', t3)) == 16)
p = sum(ok for _, ok, _ in res)
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(('PASS ' if ok else 'FAIL ') + nm + (' : ' + i if i else '') for nm, ok, i in res) + f'\nverify495: {p}/{len(res)} PASS\n')
print(f'verify495: {p}/{len(res)} PASS'); sys.exit(0 if p == len(res) else 1)
