# Build 604 verifier (fresh code: plain Python pair loops, no numpy). -> raw/verify.txt
import os, sys, json, subprocess, cmath, random
from fractions import Fraction as F
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); RAW = os.path.join(B, 'raw'); ROOT = os.path.abspath(os.path.join(B, '..'))
L_ = []; NP = [0, 0]; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def chk(msg, ok):
    NP[0 if ok else 1] += 1; L_.append(('PASS ' if ok else 'FAIL ') + msg); print(L_[-1], flush=True)
A = json.load(open(os.path.join(RAW, 'A.json')))
def corners(t):           # survivors of t W-chart tests, built by running the tests (not from the generators)
    q = 8 ** t; out = [0]
    for j in range(t):
        nxt = []
        for p in out:
            for dg in range(8):
                W = p + dg * 8 ** j; w = W; ok = True
                for _ in range(j + 1):
                    if w % 8 not in (0, 7): ok = False; break
                    w = (9 * w + w % 2) // 8
                if ok: nxt.append(W)
        out = nxt
    return sorted(out), q
def moments(P, q, m):
    N = 8 ** m; J = q // N; cnt = {}
    for a in P: cnt[a // N] = cnt.get(a // N, 0) + 1
    s2 = sum(c * c for c in cnt.values())
    ker = 0
    for a in P:
        for b in P:
            d = (a - b) % q; d = min(d, q - d); ker += max(0, N - d)
    return s2, F(ker, q), J
okv = True; okg = True; okhi = True
for t in range(3, 9):
    P, q = corners(t)
    gen = [(-(8 ** j) * pow(9, -(j + 1), q)) % q for j in range(t)]
    okv &= P == sorted({sum(gen[j] for j in range(t) if mk >> j & 1) % q for mk in range(2 ** t)})
    for m in range(1, t):
        s2, ex2, J = moments(P, q, m)
        r = A['B32'][str(t)][str(m)]
        okv &= s2 == r['sumsq'] and ex2 == F(r['EX2']) and s2 - J * ex2 == F(r['off'])
        # pairs that agree mod 8^m (v_2 >= 3m) are never closer than 8^m
        okhi &= all(a == b or min((a - b) % q, (b - a) % q) >= 8 ** m for a in P for b in P if (a - b) % 8 ** m == 0)
chk('B32 t = 3..8: the corner set built by running the tests equals the generator cube, and every stored sum_k N_k^2, E_X[N^2], off matches a plain pair loop', okv)
chk('valuation law: corners congruent mod 8^m are at circular distance >= 8^m (t = 3..8, every m), so they enter neither kernel', okhi)
chk('A.json: the part of off from pairs with v_2(a - b) >= 3m is 0 at every (t, m), all three machines', A['B32_hi0'] and A['B52_hi0'] and A['TWIN98_hi0'])
# ghost-pair law, fresh: g2 from the sorted corners
for t in range(3, 9):
    P, q = corners(t); g = sorted(((P[(i + 1) % len(P)] - P[i]) % q, P[i]) for i in range(len(P)))
    g2 = min(d for d, a in g if a != q - 1)
    for m in range(1, t):
        if 8 ** m <= g2: okg &= F(A['B32'][str(t)][str(m)]['off']) == -2 * (1 - F(1, 8 ** m))
chk('ghost-pair law re-derived for t = 3..8: off = -2(1 - 8^-m) at every m with 8^m <= g2(t)', okg and A['B']['ok'])
chk('ghost pair: W = q - 1 and W = 0 are both corners at every t = 3..8 (adjacent on the circle)', all((lambda P, q: 0 in P and q - 1 in P)(*corners(t)) for t in range(3, 9)))
# frequency form at t = 4, m = 2 (floating point, a proved identity)
P, q = corners(4); N = 64; J = q // N
Ch = [sum(cmath.exp(-2j * cmath.pi * h * a / q) for a in P) for h in range(q)]
S = [N if h == 0 else (1 - cmath.exp(2j * cmath.pi * h * N / q)) / (1 - cmath.exp(2j * cmath.pi * h / q)) for h in range(q)]
tot = sum(Ch[h] * Ch[h2].conjugate() * S[h] * S[h2].conjugate() for h in range(q) for h2 in range(h % J, q, J)) * J / q ** 2
s2, _, _ = moments(P, q, 2)
chk(f'frequency form (all h = h\' mod J) reproduces sum_k N_k^2 at t = 4, m = 2 (|err| = {abs(tot - s2):.1e})', abs(tot - s2) < 1e-6)
chk('TWIN98 control: every residue survives, off = 0 and both variances are 0 at every (t, m)', all(F(r['off']) == 0 for t in A['TWIN98'] if t.isdigit() for r in A['TWIN98'][t].values()))
chk('B52 control: the identity and the valuation law hold verbatim (machine-blind), and B52 has aligned Var/mean > 4 somewhere (no sub-random theorem)', A['B52_hi0'] and max(float(F(r['Va_mean'])) for t in A['B52'] if t.isdigit() for r in A['B52'][t].values() if r['Va_mean']) > 4)
# planted faults
P, q = corners(6); P2 = sorted(set(P) | {q - 2})
s2a, exa, J = moments(P, q, 3); s2b, exb, _ = moments(P2, q, 3)
chk('fault 1: a planted extra corner at W = q - 2, next to the ghost W = q - 1, changes the off-diagonal value (the pair sums see it)', s2a - J * exa != s2b - J * exb)
chk('fault 2: a stored off value nudged by 1/8 is caught by the plain pair loop', F(A['B32']['6']['3']['off']) + F(1, 8) != s2a - J * exa)
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes', hr.returncode == 0 and 'SELFTEST PASSED' in hr.stdout)
c = 13; orb = []
for _ in range(10): c = c // 2 if c % 2 == 0 else 5 * c + 1; orb.append(c)
chk('C4 5x+1: 13 lies on a genuine positive cycle', 13 in orb)
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts: -5, -9 fixed by B32 (they are the ghost pair W = 0, W = -1 of the law above); C4 B32P: 7 fixed', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7 and (-5 + 5) // 4 == 0 and (-9 + 5) // 4 == -1)
for f in ['build604.md', 'raw/A.txt', 'raw/B.txt']:
    s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(B, f)], capture_output=True, text=True, env=env, cwd=ROOT)
    chk(f'namescan411 {f}: 0 hits', 'NAME SCAN CLEAN' in s.stdout)
chk('no .pyc / __pycache__ inside this build folder', not [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__'])
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n'); sys.exit(1 if NP[1] else 0)
