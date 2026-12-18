# Build 518: fuel-gauge transfer bound on Q_k(v; H) and the height-derivative separator.  Reads raw/tree518_{B32,B52,B32P}.txt.
# State of a node = its fuel f = free run of its image, capped at 10.  Children: the cheap child of a fueled node has fuel f - 1 exactly.
#   B_j(f, h) = max over observed (f, fL, fR) at height h and a in {amin, amax} of  a^2 B_{j-1}(fL, h-1) + (1-a)^2 B_{j-1}(fR, h-1),  B_0 = 1.
# Valid upper bound on Q_k(v; H) for every node of the tree with d + H <= 28 (convex in a, so the endpoints suffice).
# Also: the run-length state of Build 476 recomputed from 476's own raw file for comparison (read-only).
import os, json, collections
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
MS = ['B32', 'B52', 'B32P']; RN = ['1/2', '4/7']; OUT = []; J = {}
def P(s): OUT.append(s); print(s)
def load(fn):
    Q = collections.defaultdict(dict); T = {}; DQ = {}
    for l in open(fn):
        t = l.split()
        if t[0] == 'Q': d, k, H, r = map(int, t[1:5]); Q[(k, H, r)][d] = float(t[5])
        elif t[0] == 'T' and len(t) == 9: r, f, fl, fr, h = map(int, t[1:6]); T[(r, f, fl, fr, h)] = (float(t[6]), float(t[7]))
        elif t[0] == 'DQ': d, r = int(t[1]), int(t[2]); DQ[(d, r)] = tuple(float(x) for x in t[3:7])
    return Q, T, DQ
def bound(T, r, k, H):
    keys = collections.defaultdict(list)
    for (rr, f, fl, fr, h), (a0, a1) in T.items():
        if rr == r: keys[(f, h)].append((fl, fr, a0, a1))
    B = {}
    def Bg(j, f, h): return 1.0 if j == 0 else B.get((j, f, h), 0.0)
    for j in range(1, k + 1):
        for h in range(j, H + 1):
            for f in range(11):
                best = 0.0
                for fl, fr, a0, a1 in keys.get((f, h), []):
                    for a in (a0, a1): best = max(best, a*a*Bg(j-1, fl, h-1) + (1-a)*(1-a)*Bg(j-1, fr, h-1))
                if best > 0: B[(j, f, h)] = best
    return max([B.get((k, f, H), 0.0) for f in range(11)])
# Build 476's run-conditioned bound and exact values, for comparison
A476 = json.load(open(os.path.join(ROOT, 'horizonfree476', 'raw', 'ana.json')))
P('Build 518 P0/E1: fuel-gauge transfer bound on max_v Q_k(v; H) (every node of the depth-28 tree with d + H <= 28)')
P(f"{'machine':7s} {'rho':4s} {'k':>2} {'H':>3} {'exact max':>10} {'476 run-state':>14} {'518 fuel-state':>15} {'memoryless':>11}")
for m in MS:
    Q, T, DQ = load(os.path.join(RAW, f'tree518_{m}.txt'))
    for r in (0, 1):
        for k, H in [(6, 8), (6, 12), (6, 16), (8, 12), (8, 16), (8, 18)]:
            ex = max(Q[(k, H, r)].values())
            old = A476[m].get(f'bound{k},{H},{r}', {})
            fb = bound(T, r, k, H)
            J[f'{m}|{r}|{k}|{H}'] = dict(exact=ex, run=old.get('transfer'), fuel=fb, memoryless=old.get('memoryless'))
            P(f"{m:7s} {RN[r]:4s} {k:>2} {H:>3} {ex:>10.4f} {old.get('transfer', float('nan')):>14.4f} {fb:>15.4f} {old.get('memoryless', float('nan')):>11.4f}")
P('\nBuild 518 E2: the height-derivative separator, per depth d = 0..10 (d + 18 <= 28)')
P('  R_H(d) = max_v Q6(v;18) / max_v Q6(v;10);  node-wise: max_v Q6(v;18)/Q6(v;10), max_v [Q6(v;18) - Q6(v;10)], and the ratio at the node with the largest Q6(v;18)')
E2 = {}
for m in MS:
    Q, T, DQ = load(os.path.join(RAW, f'tree518_{m}.txt'))
    for r in (0, 1):
        rows = []
        for d in range(0, 11):
            RH = Q[(6, 18, r)][d] / Q[(6, 10, r)][d]; nr, nd, arg, q18 = DQ[(d, r)]
            rows.append(dict(d=d, RH=RH, node_ratio=nr, node_diff=nd, ratio_at_argmax=arg))
        E2[f'{m}|{r}'] = rows
        P(f"  {m:5s} rho={RN[r]}: R_H(d) " + ' '.join(f"{x['RH']:.2f}" for x in rows))
        P(f"  {'':5s}           ratio at argmax-Q18 node " + ' '.join(f"{x['ratio_at_argmax']:.2f}" for x in rows))
        P(f"  {'':5s}           max node ratio " + ' '.join(f"{x['node_ratio']:.1f}" for x in rows) + "   max node diff " + ' '.join(f"{x['node_diff']:.2f}" for x in rows))
J['E2'] = E2
open(os.path.join(RAW, 'ana518.txt'), 'w').write('\n'.join(OUT) + '\n'); json.dump(J, open(os.path.join(RAW, 'ana.json'), 'w'), indent=1)
