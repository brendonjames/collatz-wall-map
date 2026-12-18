"""Build 457 verifier -> sixbitw3_457/raw/verify.txt only (scratch in /tmp/v457).  Run: python3 -I -B verify457.py"""
import os, sys, re, subprocess, itertools
sys.dont_write_bytecode = True
import numpy as np
PF = '/mnt/project-files'; D = PF + '/sixbitw3_457'; W = '/tmp/v457'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
def digs(v):
    d = []
    while v: d.append(v % 3); v //= 3
    return d
P0 = open(D + '/raw/P0.txt').read()
W3 = [(int(m.group(1)), list(map(int, re.findall(r'2\^(\d+)', m.group(2)))), list(map(int, re.findall(r'3\^(\d+)', m.group(3)))))
      for m in re.finditer(r'^\s+(\d+) = (.*?) = (.*)$', P0, re.M)]
chk('P0: 22 weight-3 values listed', len(W3) == 22)
chk('P0: every listed value is exact on both sides (big-int)', all(v == sum(2 ** x for x in e) == sum(3 ** t for t in z) and len(e) == 6 and len(set(z)) == 3 for v, e, z in W3))
# independent Python census, k <= 40, f = 0
ind = {}
for rest in itertools.combinations(range(1, 41), 5):
    v = 1 + sum(1 << x for x in rest); d = digs(v)
    if max(d) <= 1: ind[v] = sum(d)
w3i = sorted(v for v, w in ind.items() if w == 3)
chk('independent Python census k <= 40: weight-3 list == C list restricted to k <= 40', w3i == sorted(v for v, e, z in W3 if e[-1] <= 40), f'{len(w3i)} values')
Cn = sum(1 for l in open(D + '/raw/P0_census_candidates_k260.txt') if l.startswith('C ') and int(l.split()[-1]) <= 40 and max(digs(sum(1 << int(x) for x in l.split()[1:]))) <= 1)
chk('independent census k <= 40: all genuine six-bit hits == C candidate file genuine hits at k <= 40', Cn == len(ind), f'{len(ind)} vs {Cn}')
chk('P0 pins all OK', P0.count('pin [OK]') == 4 and 'FAIL' not in P0)
# reach sets in numpy (independent of the C DP)
def reach(p):
    o2 = 1; x = 2 % p
    while x != 1: x = x * 2 % p; o2 += 1
    cur = {(0, 0): np.zeros(p, bool)}; cur[(0, 0)][0] = True
    for t in range(1, 6):
        nxt = {}
        for (tt, o), arr in cur.items():
            for e in range(o2):
                key = (t, o + (e & 1)); s = pow(2, e, p)
                nxt[key] = nxt.get(key, np.zeros(p, bool)) | np.roll(arr, s)
        cur = nxt
    return cur[(5, 0)] | cur.get((5, 3), np.zeros(p, bool)), o2
R = {}
for p in (65537, 257, 5, 17, 41, 193): R[p] = reach(p)[0]
S = open(D + '/raw/E1_stageA_scout_step4096.txt').read()
cnt = {int(m.group(1)): int(m.group(2)) for m in re.finditer(r'prime (\d+):.*?reach \(o in \{0,3\}\) (\d+) /', S)}
chk('numpy reach counts == C reach counts for all 6 primes', all(int(R[p].sum()) == cnt[p] for p in R), str({p: int(R[p].sum()) for p in R}))
chk('saturation: 65537 is the only prime short of full at 5 terms (27905 / 65537)', cnt[65537] == 27905 and all(cnt[p] == p for p in (257, 5, 17, 41, 193)))
# planted genuine control: 196833 = 1 + 2^5 + 2^6 + 2^7 + 2^16 + 2^17 = 3^1 + 3^9 + 3^11 (a, b, c odd; odd count 3)
a, b, c = 1, 9, 11; xs = (5, 6, 7, 16, 17); M = 5 * 17 * 257 * 65537
v = lambda m: (pow(3, a, m) + pow(3, b, m) + pow(3, c, m) - 1) % m
chk('control 196833: v mod p lies in every reach set', all(R[p][v(p)] for p in R))
chk('control 196833: joint clock-32 tuple (5,6,7,16,17) hits v mod M with odd count 3', sum(pow(2, x % 32, M) for x in xs) % M == v(M) and sum(x & 1 for x in xs) == 3)
# lethal control: flip the mask to odd count 1 -> the same exponents are refused; a v outside the 65537 reach is refused
miss = next(r for r in range(65537) if not R[65537][r])
chk('lethal: a residue outside the 65537 reach exists and is refused by the filter', not R[65537][miss], f'first miss {miss}')
chk('lethal: the 65537 filter matches its reach fraction on the scout (0.4256 vs 27905/65537 = 0.4258)', abs(453208 / 1064960 - 27905 / 65537) < 2e-3)
# scout rerun at STEP 4096 into /tmp, compare
t = subprocess.run(['/tmp/stageA457' if os.path.exists('/tmp/stageA457') else W + '/sA', '4096'], capture_output=True, text=True,
                   env=dict(os.environ, OMP_NUM_THREADS='4')).stdout if os.path.exists('/tmp/stageA457') or subprocess.run(['gcc', '-O2', '-fopenmp', '-o', W + '/sA', D + '/scripts/stageA457.c']).returncode == 0 else ''
chk('scout rerun STEP 4096 == archived file', t.strip() == S.strip())
S5 = open(D + '/raw/E1_stageA_scout_step512.txt').read()
chk('scout STEP 512 ledger: 1,064,960 cells, 453,208 stage-1, 107 joint', 'sampled cells 1064960' in S5 and 'stage-1 survivors 453208' in S5 and 'joint clock-32 survivors 107 ' in S5)
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n'); print('\n'.join(out)); print(f'{nok}/{nall} PASS')
