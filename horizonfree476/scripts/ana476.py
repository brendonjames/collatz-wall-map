# Build 476 analysis: sliding-height block factors (exact tree maxima) and the run-conditioned transfer upper bound.
# Reads raw/tree_{B32,B52,B32P}.txt, writes raw/E1.txt, raw/E2.txt, raw/ana.json.  python3 -I -B scripts/ana476.py
import os, math, json, collections
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
MS = ['B32', 'B52', 'B32P']; RN = ['1/2', '4/7']
def load(m):
    Q = collections.defaultdict(dict); T = {}; root = {}
    for l in open(os.path.join(RAW, f'tree_{m}.txt')):
        t = l.split()
        if t[0] == 'ROOTZ': root[int(t[1])] = [float(x) for x in t[2:]]
        elif t[0] == 'Q':
            d, k, H, r = map(int, t[1:5]); Q[(k, H, r)][d] = (float(t[5]), int(t[6]), [float(x) for x in t[7:71]])
        elif t[0] == 'T':
            r, a, c, x, y, h = map(int, t[1:7]); T[(r, a, c, x, y, h)] = (float(t[7]), float(t[8]), int(t[9]))
    return Q, T, root
def heavy(binv, rootZ, thr):
    # bin b holds nodes with -log2(rho^S Z) in [b, b+1); W = rho^S Z / rootZ >= thr  <=>  -log2(rho^S Z) <= -log2(thr*rootZ)
    lim = -math.log2(thr * rootZ)
    return max([q for b, q in enumerate(binv) if b + 1 <= lim] + [0.0])
res = {}; E1 = []; E2 = []
def P1(s): E1.append(s); print(s)
def P2(s): E2.append(s); print(s)
P1('Build 476 E1: max over nodes v at depth d of Q_k(v; H) with every node given the same remaining height H (exact tree, depth 28)')
P1('rows: machine k H rho | per-depth max (d = 0 .. 28-H) | heavy (W >= 1e-6) per-depth max')
for m in MS:
    Q, T, root = load(m); res[m] = {}
    for (k, H, r), dd in sorted(Q.items()):
        ds = sorted(dd); mx = [dd[d][0] for d in ds]; hv = [heavy(dd[d][2], root[r][28], 1e-6) for d in ds]
        res[m][f'{k},{H},{r}'] = dict(max=mx, heavy6=hv, chain=[dd[d][1] for d in ds])
        P1(f'{m:5s} k={k} H={H:2d} rho={RN[r]} | ' + ' '.join(f'{x:.2f}' for x in mx) + ' | heavy ' + ' '.join(f'{x:.2f}' for x in hv))
# transfer bound
P2('Build 476 E2: run-conditioned transfer upper bound on Q_k(v; H)')
P2('state of a node = (r = run of cheap coins before it, capped 7; c = its own coin); split ranges a_h recorded over ALL nodes of the depth-28 tree')
P2('B_j(s, h) = max over observed (s, cL, cR) at height h, a in {amin, amax}: a^2 B_(j-1)((r\',cL), h-1) + (1-a)^2 B_(j-1)((r\',cR), h-1);  B_0 = 1')
P2('Valid upper bound on max_v Q_k(v;H) over every node of the tree with d + H <= 28 (convexity in a => endpoints suffice).')
for m in MS:
    Q, T, root = load(m)
    for r in (0, 1):
        for k, H in [(6, 8), (6, 12), (8, 12), (8, 16), (8, 18)]:
            keys = collections.defaultdict(list)
            for (rr, a, c, x, y, h), v in T.items():
                if rr == r: keys[(a, c, h)].append((x, y, v[0], v[1]))
            B = collections.defaultdict(lambda: 1.0)  # B[(j, a, c, h)]
            def Bget(j, a, c, h):
                return 1.0 if j == 0 else Bt.get((j, a, c, h), 0.0)
            Bt = {}
            for j in range(1, k + 1):
                for (a, c, h), lst in keys.items():
                    hh = H - k + j  # height of a node j levels above the block bottom
                    if h != hh: continue
                    a2 = min(a + 1, 7) if c == 0 else 0
                    best = 0.0
                    for x, y, lo, hi in lst:
                        for al in (lo, hi):
                            best = max(best, al*al*Bget(j - 1, a2, x, h - 1) + (1 - al)**2*Bget(j - 1, a2, y, h - 1))
                    Bt[(j, a, c, h)] = best
            bound = max(v for (j, a, c, h), v in Bt.items() if j == k and h == H)
            # no-state (memoryless) bound: product of max single split q over each height
            qprod = 1.0
            for j in range(1, k + 1):
                hh = H - k + j
                qprod *= max(max(lo*lo + (1 - lo)**2, hi*hi + (1 - hi)**2) for (rr, a, c, x, y, h), (lo, hi, n) in T.items() if rr == r and h == hh)
            ex = max(res[m][f'{k},{H},{r}']['max'])
            res[m][f'bound{k},{H},{r}'] = dict(transfer=bound, memoryless=qprod, exact=ex)
            P2(f'{m:5s} rho={RN[r]} k={k} H={H:2d}: exact max over all depths {ex:.4f} | run-conditioned transfer bound {bound:.4f} | memoryless product {qprod:.4f}')
open(os.path.join(RAW, 'E1.txt'), 'w').write('\n'.join(E1) + '\n'); open(os.path.join(RAW, 'E2.txt'), 'w').write('\n'.join(E2) + '\n')
json.dump(res, open(os.path.join(RAW, 'ana.json'), 'w'))
