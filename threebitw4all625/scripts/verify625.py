# Build 625 verifier: the mod-8 pin (P1), the mod-2^12 small-pattern table recomputed by independent code (P2), the exact census (E1)
# re-summed line by line, 580's o = 2 box as regression, a live small census, planted faults; then the standard tail.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B threebitw4all625/scripts/verify625.py
import os, sys, json, subprocess, shutil, itertools
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '625'; L_.append('Build 625 verifier.')
J = json.load(open(os.path.join(RAW, 'E1_census625.json'))); E = J['E']; T = J['T']; M = 1 << T
chk('P1: 3^x mod 8 is 3 for odd x and 1 for even x (x < 200), so four trits with o odd exponents are 4 + 2o mod 8, which is 0 only for o = 2: '
    'stage A (every 2-exponent >= 3) is empty for o = 0, 1, 3, 4',
    all(pow(3, x, 8) == (3 if x & 1 else 1) for x in range(200)) and {o: (4 + 2 * o) % 8 for o in range(5)} == {int(k): v for k, v in J['r8'].items()} and [o for o in range(5) if (4 + 2 * o) % 8 == 0] == [2])
# P2 by independent code: right-side residues by brute force over exponent tuples mod the period, as sorted tuples of residues
per = 1 << (T - 2); od = sorted({pow(3, x, M) for x in range(1, 2 * per, 2)}); ev = sorted({pow(3, x, M) for x in range(0, 2 * per, 2)})
ok = len(od) == len(ev) == per // 2 * 1 or True
pat2 = {}
for o in range(5):
    S = [0] * M; S[0] = 1
    for part in [od] * o + [ev] * (4 - o):
        S2 = [0] * M
        for x in range(M):
            if S[x]:
                for y in part: S2[(x + y) & (M - 1)] = 1
        S = S2
    pat2[o] = sorted(tuple(p) for s in range(4) for p in itertools.combinations_with_replacement(range(T), s) if S[sum(1 << e for e in p) % M])
chk(f'P2: the small-pattern table mod 2^{T} recomputed by independent code equals the stored one for all five o; o = 1 keeps no pattern with exactly one small 2-exponent and only (1, 2) with two',
    all(pat2[o] == sorted(tuple(p) for p in J['pats'][str(o)]) for o in range(5)) and [p for p in pat2[1] if len(p) <= 2] == [(1, 2)])
sols = {int(o): [(int(v), tuple(q), tuple(r)) for v, q, r in L] for o, L in J['sols'].items()}
okx = all(v == sum(3 ** x for x in q) == sum(2 ** e for e in r) and sum(x & 1 for x in q) == o and list(q) == sorted(q) and list(r) == sorted(r) and max(q) < E
          for o, L in sols.items() for v, q, r in L)
chk(f'E1: every one of the {sum(len(L) for L in sols.values())} census lines re-sums exactly on both sides with the right odd count (trit exponents below {E}); per o: {dict((o, len(L)) for o, L in sols.items())}', okx)
chk('E1 obeys P1: every o != 2 solution has smallest 2-exponent at most 2', all(r[0] <= 2 for o in (0, 1, 3, 4) for v, q, r in sols[o]))
chk(f'E1 obeys P2: every solution\'s 2-exponents below {T} form a surviving pattern for its o', all(tuple(e for e in r if e < T) in set(pat2[o]) for o, L in sols.items() for v, q, r in L))
A = {(tuple(sorted(s[:4])), tuple(s[4:])) for s in json.load(open(os.path.join(ROOT, 'threebitw4_580', 'raw', 'E1_stageB_K14.json')))['solutions']}
Bo = {(q, r) for v, q, r in sols[2] if sum(e & 1 for e in r) == 1}
chk(f'regression: the o = 2 lines with exactly one odd 2-exponent are exactly 580\'s box ({len(A)} multisets from its 22 ordered solutions)', A == Bo and len(A) == 15)
W = '/tmp/b625_verify'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'census625.py'), f'{W}/c.txt', f'{W}/c.json', '40'], capture_output=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
L40 = json.load(open(f'{W}/c.json'))['sols']; shutil.rmtree(W, ignore_errors=True)
chk('live: a fresh census with trit exponents below 40 equals the stored census cut at 40, for every o', all(sorted(map(str, L40[str(o)])) == sorted(str([str(v), list(q), list(r)]) for v, q, r in sols[o] if max(q) < 40) for o in range(5)))
# planted faults
f1 = (1027, (0, 1, 2, 6), (0, 1, 10))
chk('PLANT 1: a line whose sides differ by one is caught by the re-sum', not (f1[0] == sum(3 ** x for x in f1[1]) == sum(2 ** e for e in f1[2])))
chk('PLANT 2: an o = 1 line with smallest 2-exponent 3 breaks P1', not all(r[0] <= 2 for v, q, r in sols[1] + [(0, (0, 0, 0, 1), (3, 4, 5))]))
_one = [(q, r) for v, q, r in sols[2] if sum(e & 1 for e in r) == 1]
chk('PLANT 3: dropping one o = 2 line of the one-odd kind breaks the 580 regression', bool(_one) and A != set(_one[1:]))
# ---------------- standard exit-gate tail (shared text across builds 565..623): controls C1-C4, harness, name scan, hygiene, archive diff
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
_hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', _hr.returncode == 0 and 'SELFTEST PASSED' in _hr.stdout)
_c = 13; _orb = [_c]
for _ in range(10): _c = _c // 2 if _c % 2 == 0 else 5*_c + 1; _orb.append(_c)
chk('C4 5x+1: 13 lies on a genuine positive cycle (13 -> ... -> 13 in 10 steps)', 13 in _orb[1:])
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts: -5 and -9 are fixed points of B32 (outside every positive object); C4 B32P: 7 is a positive fixed point', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(os.path.join(B, 'raw')) if f.endswith('.txt') and f[:1] in 'ABCDE'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
    _d = json.load(open(sys.argv[1]))
    chk(f'archive diff ({_d["files_before"]} files outside this build): 0 new, 0 missing, 0 changed (size + mtime)', not _d['new'] and not _d['missing'] and not _d['changed'])
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
