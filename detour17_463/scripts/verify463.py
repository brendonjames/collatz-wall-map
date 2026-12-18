"""Build 463 verifier -> detour17_463/raw/verify.txt only. Run: python3 -I -B verify463.py"""
import sys, re, json
sys.dont_write_bytecode = True
from fractions import Fraction as F
D = '/mnt/project-files/detour17_463'; H = F(3, 2)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
S = json.load(open(D + '/raw/E1_scan_2e5.json'))
ref = open('/mnt/project-files/gapblock430/raw/E1_gapset_3000.txt').read()
ref_list = [int(x) for x in re.search(r'forbidden: \[([^\]]*)\]', ref).group(1).split(',')]
mine = [j for j in S['forb'] if j <= 3000]
chk('E1: the one-parameter scan reproduces 430\'s exact forbidden list up to 3000 (136 values)', mine == ref_list, f'{len(mine)} vs {len(ref_list)}')
# independent multi-window engine (all windows tracked, 430 style) vs the one-parameter detour, for every 1-position q < 400
X = 3; g = []; states = []; r = H; ws = []
for i in range(420):
    states.append((r, tuple(ws))); e = 1 if r >= 1 else 0; g.append(e)
    r = H * (r - e); ws = [x for x in (H * (w - e) for w in ws + [H]) if x < 3]
def step(st, e):
    r0, ws = st; nr0 = H * (r0 - e)
    if nr0 >= 3: return 'dead'
    nws = [H * (w - e) for w in ws] + [H * (H - e)]
    if nr0 <= 0 or any(w <= 0 for w in nws): return 'cross'
    return (nr0, tuple(sorted(w for w in nws if w < 3)))
def multi(q):
    s = step(states[q], 0); J = set(); front = {s}; d = q + 1
    while front:
        nf = set()
        for st in front:
            for b in (0, 1):
                t = step(st, b)
                if t == 'cross': J.add(d + 1)
                elif t != 'dead': nf.add(t)
        front = nf; d += 1
    return sorted(j - q for j in J)
def one(r):
    J = set(); stack = [(H * r, H, 1)]
    while stack:
        R0, mu, i = stack.pop()
        if H * R0 < 3: stack.append((H * R0, min(H * mu, H), i + 1))
        if min(R0, mu) <= 1: J.add(i + 1)
        elif H * (R0 - 1) < 3: stack.append((H * (R0 - 1), min(H * (mu - 1), H), i + 1))
    return sorted(J)
ones = [q for q in range(400) if g[q] == 1]
dis = sum(1 for q in ones if multi(q) != one(states[q][0]))
chk(f'P0 reduction: the full multi-window detour equals the one-parameter detour (R0 = 3r/2, mu = 3/2) at all {len(ones)} one-positions q < 400', dis == 0, f'{dis} disagreements')
# lethal control: forget the fresh window (mu starts at 9/4 and is not capped): must disagree somewhere
def one_bad(r):
    J = set(); stack = [(H * r, F(9, 4), 1)]
    while stack:
        R0, mu, i = stack.pop()
        if i > 60: break
        if H * R0 < 3: stack.append((H * R0, H * mu, i + 1))
        if min(R0, mu) <= 1: J.add(i + 1)
        elif H * (R0 - 1) < 3: stack.append((H * (R0 - 1), H * (mu - 1), i + 1))
    return sorted(J)
chk('CONTROL (lethal): dropping the fresh windows breaks the reduction', any(multi(q) != one_bad(states[q][0]) for q in ones[:40]))
LB = open(D + '/raw/E1_life_by_L.txt').read()
ks = [int(k) for k in re.findall(r'= L \+ (\d+)', LB)]
chk('E1 lifetime law: exact trees on I_L for L = 1..150 give max lifetime L + 3 or L + 4 (the theorem says <= L + 4)', len(ks) == 150 and set(ks) <= {3, 4})
r3344 = None
X = 3
for q in range(3345):
    e = 1 if X >= (1 << (q + 1)) else 0
    if q == 3344: r3344 = F(X, 1 << (q + 1)); assert e == 1
    X = 3 * (X - e * (1 << (q + 1)))
J = one(r3344)
chk('E1 breaking point: the undershoot at q = 3344 crosses at offset 19 > 17 (exact)', max(J) == 19, f'J - q = {J}')
O = open(D + '/raw/E1_offsets_d400.txt').read()
never = [int(x) for x in re.search(r'NEVER occur for any r: \[([^\]]*)\]', O).group(1).split(',')]
F399 = [j for j in S['forb'] if j <= 399]
chk('E1 self-similarity: offsets <= 400 that no detour can produce are exactly {2} and (forbidden gaps <= 399) + 1', never == [2] + [f + 1 for f in F399 if f + 1 != 2], f'{never[:8]}...')
R = open(D + '/raw/E1_rule.txt').read()
chk('E1 two-neighbour rule: 0 disagreements with the exact scan', re.search(r'disagreements 0', R) is not None and re.search(r'(\d+) one-positions p checked', R) and int(re.search(r'(\d+) one-positions p checked', R).group(1)) > 10000)
chk('E1 rule: zero runs of exactly 11 and 14 are never covered (share 0.0000), and those are offsets 13, 16', 'L=11: 0.0000' in R and 'L=14: 0.0000' in R)
E2 = open(D + '/raw/E2_eta.txt').read()
chk('E2: eta in (0, 1) dies at the first passage of 2/3 (all tested)', 'first 60 odd B coprime to 6: True' in E2)
chk('E2: the lift construction gives a >= 64-step survivor for all 333 odd B <= 999', 'failures 0' in E2 and '333 odd B' in E2)
# independent recheck of the construction for three B with Fractions
def life_frac(eta, cap):
    x = eta
    for t in range(cap):
        k = x.numerator // x.denominator; fr = x - k
        if not ((k % 2 == 0 and fr < F(2, 3)) or (k % 2 == 1 and fr >= F(1, 3))): return t
        x *= H
    return cap
okc = True
for B in (5, 805, 997):
    N = B + 1
    for t in range(40):
        x = F(3 ** t * N, (1 << t) * B); k = x.numerator // x.denominator; fr = x - k
        if (fr >= F(2, 3) and k % 2 == 0) or (fr < F(1, 3) and k % 2 == 1): N += (1 << t) * B
    okc &= life_frac(F(N, B), 45) >= 40
chk('E2: independent Fraction recheck of the lift construction (B = 5, 805, 997; 40 steps)', okc)
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n'); print('\n'.join(out)); print(f'{nok}/{nall} PASS')
