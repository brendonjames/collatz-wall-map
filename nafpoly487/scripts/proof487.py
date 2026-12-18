#!/usr/bin/env python3
"""proof487.py -- turns every masked-reach polynomial of Build 456 into a statement for ALL even n.
For each (r, mask): build the carry automaton (reachauto487), minimise it to K states.  Then
  A(m) = s M^m acc  (count of accepted n-bit words, n = 2m) obeys the recurrence of the characteristic polynomial of M
  (order K, valid from m = 0).  P(2m) - 1 obeys (x - 1)^(r+1).  So D(m) = A(m) - (P(2m) - 1) obeys a recurrence of order
  K + r + 1 with leading coefficient 1: if D vanishes on K + r + 1 consecutive m >= m0, it vanishes for every m >= m0.
  The residue -1 contributes the indicator acc(state after (1,0)(0,0)^(m-1)); that walk is eventually periodic and the
  script checks the indicator is constant 1 from m0 on (tail + cycle).
  So R(n) = P(n) for every even n >= 2*m0 (PROVED, computer-assisted, exact integers).
usage: proof487.py OUT"""
import sys, re, json
sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fractions import Fraction as Fr
from reachauto487 import build, minimise
PF = '/mnt/project-files/reach65537_456/raw/P0_reachpoly.txt'
polys = {}
for line in open(PF):
    m = re.match(r'\s*(\d):(\w+): degree \d polynomial .*?agrees for every even n >= (\d+).*?P\(n\) = (.*)$', line)
    if m:
        terms = re.findall(r'\((-?\d+(?:/\d+)?)\) n\^(\d+)', m.group(4))
        polys[(int(m.group(1)), m.group(2))] = (int(m.group(3)), {int(e): Fr(c) for c, e in terms})
def maskbits(r, lab):
    if lab == 'any': return (1 << (r + 1)) - 1
    if lab == 'mod3': return sum(1 << o for o in range(r + 1) if (o - 2 * (r + 1)) % 3 == 0)   # 1 + (r - o) - o == 0 mod 3
    return 1 << int(lab)
def P(coef, n): return sum(c * n ** e for e, c in coef.items())
out = open(sys.argv[1], 'w')
def w(x=''): out.write(x + '\n'); out.flush(); print(x, flush=True)
res = {}
RMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4
for (r, lab), (n456, coef) in sorted(polys.items()):
    if r > RMAX: continue
    MASK = maskbits(r, lab)
    tr, A = build(r, MASK); T, AA, s0 = minimise(tr, A); K = len(T)
    # -1 indicator: walk from T[s0][2] on symbol 0
    seen = {}; st = T[s0][2]; seq = []
    while st not in seen: seen[st] = len(seq); seq.append(st); st = T[st][0]
    mu = seen[st]                       # tail length; indicator for m is AA[seq[m-1]] if m-1 < len(seq) else cycle
    ind = lambda m: AA[seq[m - 1]] if m - 1 < len(seq) else AA[seq[mu + (m - 1 - mu) % (len(seq) - mu)]]
    L = K + r + 1
    MM = n456 // 2 + L + 5
    vec = [0] * K; vec[s0] = 1; Avals = {}
    for m in range(1, MM + 1):
        nv = [0] * K
        for s, c in enumerate(vec):
            if c:
                for t in T[s]: nv[t] += c
        vec = nv; Avals[m] = sum(c for s, c in enumerate(vec) if AA[s])
    full = {m: Avals[m] + int(ind(m)) for m in Avals}
    # smallest m0 such that P holds for all m >= m0 up to MM (and then for ever, by the recurrence)
    good = [m for m in range(1, MM + 1) if Fr(full[m]) == P(coef, 2 * m)]
    m0 = MM
    while m0 - 1 >= 1 and Fr(full[m0 - 1]) == P(coef, 2 * (m0 - 1)): m0 -= 1
    run = MM - m0 + 1
    ivals = set(ind(m) for m in range(m0, len(seq) + 2)) | set(AA[s] for s in seq[mu:])
    ind_ok = len(ivals) == 1
    proved = run >= L and ind_ok
    d16 = full[8]
    w(f'({r}, {lab:>4}) mask {MASK:3d}: subset DFA {len(tr):5d}, minimal K = {K:4d}; P(n) holds for every even n >= {2 * m0:2d} '
      f'(checked {run} consecutive m >= {L} = K + r + 1 needed; -1 indicator constant {ind_ok}) -> {"PROVED for all even n >= " + str(2 * m0) if proved else "NOT PROVED"}; '
      f'456 claimed n >= {n456}; R(16) = {d16}')
    res[f'{r}:{lab}'] = {'K': K, 'subset': len(tr), 'n0': 2 * m0, 'proved': proved, 'n456': n456, 'R16': d16, 'R8': full[4],
                         'small': {2 * m: full[m] for m in range(1, 14)}}
json.dump(res, open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
w(f'ALL PROVED: {all(v["proved"] for v in res.values())}; every proof start <= the 456 checked start: {all(v["n0"] <= v["n456"] for v in res.values())}')
