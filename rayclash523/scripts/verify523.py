# Build 523 verifier -> raw/verify.txt.   python3 -I -B scripts/verify523.py
import sys, os, re, json, subprocess, itertools
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'ray16_483', 'scripts'))
from families483 import families
from fractions import Fraction as Fr
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
cnt = [len(families(k)) for k in range(2, 13)]
chk(f'P0: reverse-carry family counts k = 2..12 are {cnt} (sum {sum(cnt)}); every family folds to (3^e - 1)/2',
    cnt == [1, 2, 3, 5, 7, 12, 18, 30, 45, 73, 111] and sum(cnt) == 307 and all(sum(Fr(3) ** r for r in t) == Fr(3 ** e - 1, 2) for k in range(2, 13) for t, e in families(k)))
J = json.load(open(os.path.join(RAW, 'P0_sieve_six.json'))); R = J['res']
a1 = [v for kk, v in R.items() if kk.startswith('512|')]; a0 = [v for kk, v in R.items() if kk.startswith('0|')]
chk(f'P0 (six moduli, PIN 30240): all 307 families, {sum(v["tuples"] for v in a1):.3e} lifted tuples with a >= 1: 0 survive the joined lenses, 0 alive on every lens',
    len(a1) == 307 and all(v['after6'] == 0 and v['alive_all'] == 0 for v in a1))
chk('P0 control (a = 0): exactly one survivor per family on every lens, and it is the exact lift, 307/307 (the sieve does not over-kill)',
    len(a0) == 307 and all(v['alive_all'] == 1 and v['exact_lift'] for v in a0))
chk('P0: the 2^10 lens keeps exactly 1/4 of the lifted tuples in every family (a >= 1)', all(4 * v['after1024'] == v['tuples'] for v in a1))
big = [v for v in a1 if v['k'] >= 6]; rat = sum(v['after1024_257'] for v in big) / sum(v['after1024'] for v in big) * 257
chk(f'P0: 1024 x 257 alone does NOT kill: they leave {sum(v["after1024_257"] for v in a1):.3e} tuples, a fraction 1/257 x {rat:.4f} of the 1024 survivors (equidistribution, k >= 6)',
    abs(rat - 1) < 0.01 and all(v['after1024_257'] > 0 for v in a1 if v['k'] >= 5))
# live brute force: every lifted tuple of every k <= 4 family, explicitly, against the DP and MITM counts
PIN, CLK = 30240, 241920; useful = J['useful']; inv = pow(3, -13, 1024); ok = True; nt = 0
for k in (2, 3, 4):
    for rs, e in families(k):
        us = [[(r % PIN) + PIN * j for j in range(8)] for r in rs]; c1 = c2 = ca = 0
        for E in (e + 2 * PIN * j for j in range(4)):
            for tup in itertools.product(*us):
                nt += 1
                x1024 = (pow(3, E, 1024) - 1 - 2 * sum(pow(3, u, 1024) for u in tup)) % 1024
                if (pow(3, 13, 1024) * x1024) % 1024 != 512: continue
                c1 += 1
                if (pow(3, E, 257) - 1 - 2 * sum(pow(3, u, 257) for u in tup)) % 257: continue
                c2 += 1
                if all((pow(3, E, p) - 1 - 2 * sum(pow(3, u, p) for u in tup)) % p == 0 for p in useful): ca += 1
        v = R[f'512|{k}|{rs}|{e}']; ok &= (c1, c2, ca) == (v['after1024'], v['after1024_257'], v['alive_all'])
chk(f'P0 live brute force: all {nt:,} lifted tuples of the k = 2, 3, 4 families enumerated explicitly; counts after 1024, after 1024 x 257 and on every lens equal the DP / meet-in-the-middle', ok)
# E1 cone
def cone(fn):
    t = open(os.path.join(RAW, fn)).read(); return re.findall(r'L = (\d+): .*?key candidates (\d+), lens survivors (\d+), OFF exact ray (\d+); survivors == the (\d+) reverse-carry families: (\w+)', t)
c6a, c6b = cone('E1_cone_s6_split4_nofilter.txt'), cone('E1_cone_s6_split3_nofilter.txt')
chk('E1 regression: unfiltered s = 6 key-candidate counts 886, 14, 66048, 14, 46, 94120 (453/483) reproduced with both the 4 + 2 and 3 + 3 splits',
    [int(x[1]) for x in c6a] == [886, 14, 66048, 14, 46, 94120] == [int(x[1]) for x in c6b])
c9 = cone('E1_cone_s9_split5.txt')
chk('E1: cone at s = 9 (|Z| <= 18), 5 + 4 split, all six moduli 72..144: lens survivors = the 30 reverse-carry families, 0 off the exact ray',
    [x[0] for x in c9] == ['72', '84', '96', '108', '120', '144'] and all(x[2] == '30' and x[3] == '0' and x[4] == '30' and x[5] == 'True' for x in c9))
chk('VERDICT |Z| >= 19: no 2^n, n > 8, on the 2^8 shadow ray has 18 zeros (cone s = 9 pins every candidate to one of 30 families; the sieve kills all 30)',
    all(v['alive_all'] == 0 for v in a1 if v['k'] == 9) and len([v for v in a1 if v['k'] == 9]) == 30)
c10 = cone('E1_cone_s10_partial_72_84.log')
chk('E1 partial: cone at s = 10 on L = 72, 84 gives exactly the 45 families, 0 off-ray (L = 96 stopped; 108..144 not run)',
    [x[0] for x in c10] == ['72', '84'] and all(x[2] == '45' and x[3] == '0' and x[5] == 'True' for x in c10))
S3 = json.load(open(os.path.join(RAW, 'P0_sieve_72_84_96.json'))); r3 = [v for kk, v in S3['res'].items() if kk.startswith('512|10|')]
chk(f'why s = 10 needs more than three moduli: with pins mod 2016 (L = 72, 84, 96) the k = 10 sieve leaves {sum(v["alive_all"] for v in r3)} lifted tuples alive on all {len(S3["useful"])} lenses',
    sum(v['alive_all'] for v in r3) == 40)
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build523.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build523.md: 0 hits', 'NAME SCAN CLEAN' in ns)
pyc = [os.path.join(dp, f) for b in ('rayclash523', 'ray16_483') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
chk('no .pyc in rayclash523/ or ray16_483/', not pyc)
L.append(f'\nverify523: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
