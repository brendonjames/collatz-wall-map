"""Build 492 verifier: regenerates g exactly (into a temp dir), re-runs the decomposition and return scans, checks the
non-periodicity lemma's arithmetic, and runs lethal controls.  usage: python3 -I -B scripts/verify492.py"""
import os, re, sys, json, subprocess, tempfile, hashlib
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
J463 = '/mnt/project-files/detour17_463/raw/E1_scan_2e5.json'
res = []
def chk(name, ok, info=''):
    res.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' : ' + info if info else ''))
tmp = tempfile.mkdtemp(prefix='v492_'); pre = os.path.join(tmp, 'g')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'g492.py'), '1000000', '200000', pre], check=True, capture_output=True)
txt = open(pre + '.ones').read(); ones = [int(x) for x in txt.split()]
# 1. g itself
S = json.load(open(J463))
chk('g matches 463\'s exact scan on its first 5000 ones', ones[:5000] == S['ones'])
r = F(3, 2); g = []
for t in range(3000):
    e = 1 if r >= 1 else 0; g.append(e); r = F(3, 2) * (r - e)
chk('g matches a Fraction-only rebuild on 3000 letters', [t for t in range(3000) if g[t]] == [q for q in ones if q < 3000])
ret = open(os.path.join(RAW, 'E2_returns_1e6.txt')).read()
chk('the 10^6-letter 1-position list hashes to the value in E2_returns_1e6.txt', hashlib.sha256(txt.encode()).hexdigest()[:16] in ret)
# 2. the non-periodicity lemma: N_t odd for every t (so r_t has exact denominator 2^(t+1)); spot-check exactly
N = 3; odd_ok = True
for t in range(20000):
    if N % 2 == 0: odd_ok = False; break
    e = 1 if N >= (1 << (t + 1)) else 0; N = 3 * (N - e * (1 << (t + 1)))
chk('lemma arithmetic: N_t is odd for t < 20000 (r_t = N_t / 2^(t+1) in lowest terms)', odd_ok)
chk('lemma induction step: N odd => 3 (N - e 2^(t+1)) odd, for both letters (symbolic: odd minus even, times 3)', all((3 * (n - e * 2 ** (t + 1))) % 2 == 1 for n in (1, 3, 5, 7) for e in (0, 1) for t in range(5)))
# lethal control: a start value whose greedy word IS eventually periodic -- the fixed point of (1 0^3) -- has no 2-adic growth
c = F(3, 2) ** 4; r = c / (c - 1); w = []
for t in range(200):
    e = 1 if r >= 1 else 0; w.append(e); r = F(3, 2) * (r - e)
chk('lethal: start r = (3/2)^4 / ((3/2)^4 - 1) = 81/65 gives the periodic word (1000)^inf; the lemma fails because 81/65 has odd denominator', w == [1, 0, 0, 0] * 50 and (81 % 2 == 1 and 65 % 2 == 1))
# 3. decomposition
out = os.path.join(tmp, 'E1_decomp.txt')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'decomp492.py'), pre + '.ones', pre + '.rtop', J463, out], check=True, capture_output=True)
D = open(out).read(); D0 = open(os.path.join(RAW, 'E1_decomp.txt')).read()
chk('decomposition rerun reproduces raw/E1_decomp.txt byte for byte', D == D0)
chk('rule re-derives 463\'s forbidden list on [2, 199600] with nothing missing, nothing extra, no undecided interval test',
    'missing [], extra [], undecided interval tests 0' in D)
m = re.search(r'\[1, 199601\): (\d+) / (\d+) / (\d+)', D)
chk('every forbidden gap is seeded, partial or the base gap 1 (541 + 8970 + 1 = 9512)', m and sum(map(int, m.groups())) == 9512, m[0] if m else '')
chk('every run of exactly 11 or 14 zeros is forbidden; no fully covered class ever is', 'every seeded-class run is forbidden: True; no fully-covered-class run is forbidden: True' in D)
mm = re.search(r'L1= 2: runs\s+(\d+)\s+forbidden\s+(\d+)', D)
chk('the L1 = 2 class alone carries 8002 of 9512 forbidden gaps, at rate 0.751 against uncovered share 3/4', mm and int(mm[2]) == 8002)
# lethal: pretend every L = 2 run is forbidden -> the rule overshoots badly
chk('lethal: calling every L1 = 2 run forbidden would add 2649 gaps that are reachable', int(mm[1]) - int(mm[2]) == 2649)
# 4. returns
R = os.path.join(tmp, 'E2.txt')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'ret492.py'), pre + '.ones', '1000000', R], check=True, capture_output=True)
chk('return scan rerun reproduces raw/E2_returns_1e6.txt', open(R).read() == ret)
chk('1978 runs of exactly 11 zeros in 10^6 letters, longest avoidance 3646 letters', 'runs of exactly 11 zeros: 1978 visits' in ret and 'max 3646' in ret)
# exact membership: every q below 2e5 followed by exactly 11 zeros has r_q in I_11 (top 256 bits suffice, no endpoint ties)
rt = {}
for line in open(pre + '.rtop'):
    q, v = line.split(); rt[int(q)] = int(v)
lo = (1 + F(2, 3) ** 12) * 2 ** 256; hi = (1 + F(2, 3) ** 11) * 2 ** 256
v11 = [ones[k - 1] for k in range(1, len(ones)) if ones[k] < 200000 and ones[k] - ones[k - 1] - 1 == 11]
chk('every visit below 2e5 really has r_q in I_11 (exact interval test)', v11 and all(lo <= rt[q] and rt[q] + 1 <= hi for q in v11), f'{len(v11)} visits')
p = sum(ok for _, ok, _ in res)
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(('PASS ' if ok else 'FAIL ') + nm + (' : ' + i if i else '') for nm, ok, i in res) + f'\nverify492: {p}/{len(res)} PASS\n')
print(f'verify492: {p}/{len(res)} PASS'); sys.exit(0 if p == len(res) else 1)
