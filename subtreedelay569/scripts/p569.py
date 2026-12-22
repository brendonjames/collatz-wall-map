# Build 569 analysis (exact Fractions): entry depths of arbitrary-root subtrees into the two ceilings of agebound558,
#   (H2'-ceiling) C_2(pi^rho) <= C*   and   (H1'-ceiling) C_2(pi^(rho^2)) <= 1/75,   rho = 4/7,
# read from the walker outputs raw/walk_<tag>.txt.gz ("R idx d u S count", u = image mod 4) and the root lists raw/roots_<tag>.txt.
# Entry m*(z0) = first m such that both ceilings hold at every depth m..D (559's definition), None if never; an entry at m > D - 3 is
# flagged "edge" (fewer than 3 confirming depths).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B subtreedelay569/scripts/p569.py  -> raw/B.txt, raw/B.json
import os, json, gzip, glob
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
Cs = F(json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'P3.json')))['theorem']['Cstar']); rho = F(4, 7); y = rho*rho
def fr(z, P, cap=500):
    k = 0
    while k < cap and z % 4 == 3: z = (9*z + 5)//8 if z % 8 == 3 else ((9*z - 7)//8 if P else (9*z + 9)//8); k += 1
    return k
def C2(m4):
    Z = sum(m4); return 4*sum((v/Z)**2 for v in m4) - 1
rec(f'B ENTRY-DELAY ATLAS (exact). C* = {Cs} ({float(Cs):.5f}), rho = 4/7, rho^2 ceiling 1/75.')
for fn in sorted(glob.glob(os.path.join(RAW, 'walk_*.txt.gz'))):
    tag = os.path.basename(fn)[5:-7]; P = 1 if tag.startswith('B32P') else 0
    roots = [ln.split() for ln in open(os.path.join(RAW, f'roots_{tag.split("_E")[0]}.txt'))]
    acc = {}; end = None
    for ln in gzip.open(fn, 'rt'):
        p = ln.split()
        if p[0] == 'END': end = ln.strip(); continue
        i, d, u, S, c = map(int, p[1:]); a = acc.setdefault(i, {}).setdefault(d, [[0]*4, [0]*4])
        a[0][u] += c * rho**S; a[1][u] += c * y**S
    D = int(end.split()[4]); rec(f'=== {tag}: {end}')
    rows = []
    for i, (name, z) in enumerate(roots):
        z = int(z); r = fr(z, P); c1 = {d: C2(acc[i][d][0]) for d in acc[i]}; c2 = {d: C2(acc[i][d][1]) for d in acc[i]}
        good = [m for m in range(1, D + 1) if all(c1[j] <= Cs and c2[j] <= F(1, 75) for j in range(m, D + 1))]
        ms = good[0] if good else None
        rows.append(dict(name=name, z=str(z), r=r, mstar=ms, edge=(ms is not None and ms > D - 3), C2D=float(c1[D]), C2yD=float(c2[D]),
                         first1=next((m for m in range(1, D + 1) if all(c1[j] <= Cs for j in range(m, D + 1))), None),
                         first2=next((m for m in range(1, D + 1) if all(c2[j] <= F(1, 75) for j in range(m, D + 1))), None)))
    rows.sort(key=lambda b: (b['r'], b['name']))
    for b in rows:
        rec(f'   {b["name"]:7s} r = {b["r"]:2d}  m* = {str(b["mstar"]) + ("e" if b["edge"] else ""):>5s}  m*-r = {(b["mstar"] - b["r"]) if b["mstar"] else "-":>4}   '
            f'(rho ceiling from {b["first1"]}, rho^2 ceiling from {b["first2"]})  C_2 at D: {b["C2D"]:.4f} / {b["C2yD"]:.4f}')
    ent = [b for b in rows if b['mstar'] is not None and not b['edge']]
    rec(f'   entered (non-edge) {len(ent)}/{len(rows)}; edge {sum(b["edge"] for b in rows)}; never {sum(b["mstar"] is None for b in rows)}')
    if len(ent) >= 3:
        xs = [b['r'] for b in ent]; ys = [b['mstar'] for b in ent]; n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
        vx = sum((a - mx)**2 for a in xs)
        sl = sum((a - mx)*(b - my) for a, b in zip(xs, ys)) / vx if vx else 0.0
        # smallest d0 for the given slope alpha that covers every entered root, for alpha = 0, 1/2, 1
        env = {a: max(b - a*x for x, b in zip(xs, ys)) for a in (0, 0.5, 1)}
        rec(f'   least-squares m* = {sl:.3f} r + {my - sl*mx:.2f};  envelope m* <= alpha r + d0: ' + ', '.join(f'alpha {a}: d0 = {v:.1f}' for a, v in env.items()))
    clear = [b for b in rows if b['r'] + 16 <= D]
    rec(f'   roots with r + 16 <= D: {len(clear)}; of these entered by m = r + 16: {sum(1 for b in clear if b["mstar"] is not None and b["mstar"] <= b["r"] + 16)}')
    OUT[tag] = dict(D=D, rows=rows)
json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n')
