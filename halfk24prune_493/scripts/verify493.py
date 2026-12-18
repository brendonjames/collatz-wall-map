"""Build 493 verifier.  usage: python3 -I -B scripts/verify493.py"""
import os, re, sys, subprocess, tempfile
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
B464 = '/mnt/project-files/halfk23full_464/raw/P0_births_K18.txt'
res = []
def chk(name, ok, info=''):
    res.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' : ' + info if info else ''))
tmp = tempfile.mkdtemp(prefix='v493_')
def run(script, *args):
    out = os.path.join(tmp, os.path.basename(args[-1]))
    subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, script)] + list(args[:-1]) + [out], check=True, capture_output=True)
    return open(out).read()
P = run('p0birth493.py', B464, '11', 'P0_birthlaw.txt')
chk('P0 rerun reproduces raw/P0_birthlaw.txt', P == open(os.path.join(RAW, 'P0_birthlaw.txt')).read())
chk('closure lemma exact for j = 0..598', 'closure lemma checked exactly for j = 0..598: True' in P)
chk('464 census: 860,234,646 births to weight 19, 0 off-chain', '860234646 births, off-chain 0' in P)
chk('independent tree to weight 11: every paid child lands in the predicted room (0 mismatches)', 'predicted-room mismatches 0' in P)
chk('room-by-room counts equal 464\'s census to weight 11', 'equal 464\'s census for every weight 2..11: True' in P)
# lethal: a wrong cell rule (letter 0 without the cap: x -> 3x/2) leaves the chain at once
x = Fr(1, 2); y = Fr(3, 2) * x
g = [Fr(1, 2)]
for j in range(40):
    a = 1 if 3 * g[-1] > 1 else 0; g.append((3 * g[-1] - a) / 2)
chk('lethal: dropping the cap (letter 0: x -> 3x/2) sends 1/2 to 3/4, which is not a chain point', y == Fr(3, 4) and y not in g)
# lethal: predicting 'parent letter 1 -> room 0' without the fatal-step case is wrong
chk('lethal: the naive rule (opposite letter 0 always resets to room 0) fails at a fatal step: from g_1 = 1/4 (a_1 = 0), letter 0 gives 3/8 = g_2, not 1/2',
    min(3 * g[1], Fr(1)) / 2 == g[2] != g[0])
# witnesses
def T(bits):
    k = sum(1 << b for b in bits); x = Fr(1, 2); t = 0
    while True:
        e = k & 1
        if e:
            if 3 * x <= 1: return t + 1
            x = (3 * x - 1) / 2
        else: x = min(3 * x, Fr(1)) / 2
        k = (3 * k + e) // 2; t += 1
W24 = [0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126, 159, 164, 179, 201, 211, 213, 216, 218, 222]
W23 = [0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126, 159, 164, 179, 201, 211, 215, 221, 252]
chk('weight-24 incumbent (438 beam) walks to T = 275 exactly; the weight-23 record walks to 258', T(W24) == 275 and T(W23) == 258 and len(W24) == 24)
chk('the incumbent is a legal tree member: each prefix reaches past its next bit', all(T(W24[:i]) > W24[i] for i in range(1, 24)))
E = open(os.path.join(RAW, 'E1_gain_K13.txt')).read()
chk('E1: fitted remaining-bit bound from the weight-10 tree makes false prunes on the weight-13 tree', re.search(r'false prunes (\d+)', E) and int(re.search(r'false prunes (\d+)', E)[1]) > 0)
chk('E1: max post-top life grows with weight (48 at weight 13, against 3 at weight 1)', '13:48' in E.split('max post-top life')[1].split('\n')[0])
S = open(os.path.join(RAW, 'E2_K24_slice.txt')).read()
m = re.search(r'K 24 split 8 tasks (\d+) completed (\d+) priority\(438-skipped\) (\d+) priority_completed (\d+)', S)
chk('E2 slice: the run finished and reports its completed task count; the priority stem task completed', m and int(m[4]) == int(m[3]) == 1, m[0] if m else '')
w23 = re.search(r'w 23 ints (\d+) nodes (\d+) Hcell (\d+)', S); w24 = re.search(r'w 24 ints (\d+) nodes (\d+) Hcell (\d+) champ_bits([ 0-9]+)', S)
chk('E2 slice: the covered part tops out at the incumbent 275 or below (and contains the 258 record at weight 23)', w24 and int(w24[3]) <= 275 and w23 and int(w23[3]) == 258, f'w24 H {w24[3] if w24 else None}')
if w24:
    cb = [int(x) for x in w24[4].split()]
    chk('E2 slice: its weight-24 champion re-walks exactly to the reported depth', T(cb) == int(w24[3]), f'{cb}')
p = sum(ok for _, ok, _ in res)
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(('PASS ' if ok else 'FAIL ') + nm + (' : ' + i if i else '') for nm, ok, i in res) + f'\nverify493: {p}/{len(res)} PASS\n')
print(f'verify493: {p}/{len(res)} PASS'); sys.exit(0 if p == len(res) else 1)
