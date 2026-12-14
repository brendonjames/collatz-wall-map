# Build 381 E2: family clustering of the top-50 ringdown champions.
# cone: T(x) = x/2 (even) or (3x+1)/2 (odd); half tube: k -> ceil(3k/2).
# Two seeds are kin at depth D if their forward orbits meet within D steps
# each (T^i(x) == T^j(y), i, j <= D). Families = connected components.
# usage: cluster381.py cone3_B38.txt half.json out.txt
import sys, json, math
from collections import Counter

def Tc(x): return x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1
def Th(k): return (3 * k + 1) // 2  # ceil(3k/2)

def families(seeds, T, D):
    par = list(range(len(seeds)))
    def f(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    first = {}
    for idx, x in enumerate(seeds):
        z = x
        for i in range(D + 1):
            if z in first:
                a, b = f(first[z]), f(idx)
                if a != b: par[a] = b
            else:
                first[z] = idx
            z = T(z)
    comp = Counter(f(i) for i in range(len(seeds)))
    return sorted(comp.values(), reverse=True)

def main():
    cone_f, half_f, out = sys.argv[1:4]
    lines = []
    def P(s=''):
        print(s); lines.append(s)
    Ds = [1, 5, 10, 20, 40]
    tot = {('cone', D): Counter() for D in Ds}
    tot.update({('half', D): Counter() for D in Ds})
    theta = {k: [] for k in tot}
    P('CONE: families among the top 50 (by R) at merge depth D')
    P('B  n  ' + '  '.join('D%d' % D for D in Ds) + '   largest@D5  largest@D40')
    for ln in open(cone_f):
        if not ln.startswith('TOP'): continue
        p = ln.split(); B = int(p[1])
        items = [tuple(map(int, t.split(':'))) for t in p[2:]]
        items.sort(key=lambda t: -t[1])
        items = items[:50]
        if B < 16 or len(items) < 50: continue
        seeds = [t[0] for t in items]
        row = []; big = {}
        for D in Ds:
            fam = families(seeds, Tc, D)
            row.append(len(fam)); big[D] = fam[0]
            tot[('cone', D)].update(fam); theta[('cone', D)].append(len(fam) / 50)
        P('%2d 50  ' % B + '  '.join('%3d' % r for r in row) + '   %3d  %3d' % (big[5], big[40]))
    P()
    P('HALF TUBE: families among the top 50 (by T_cell) at merge depth D')
    H = json.load(open(half_f))
    for Bs in sorted(H, key=int):
        B = int(Bs); top = H[Bs]['top50'][:50]
        if B < 16 or len(top) < 50: continue
        seeds = [k for (_, k) in top]
        row = []
        for D in Ds:
            fam = families(seeds, Th, D)
            row.append(len(fam))
            tot[('half', D)].update(fam); theta[('half', D)].append(len(fam) / 50)
        P('%2d 50  ' % B + '  '.join('%3d' % r for r in row))
    P()
    P('cluster-size law (pooled over B) and mean theta = families/50')
    for kind in ('cone', 'half'):
        for D in Ds:
            c = tot[(kind, D)]; th = theta[(kind, D)]
            mt = sum(th) / len(th)
            P('%s D=%2d theta=%.3f sizes %s' % (kind, D, mt,
              ' '.join('%d:%d' % (s, c[s]) for s in sorted(c))))
    # shift of the expected maximum: log(theta) / per-step log-decay of the tail
    mu = 1.9318131065
    rc = math.log(2 / mu)          # cone: survival per step mu/2
    rh = math.log(4 / 3)           # half tube: survival per step 3/4
    P()
    P('predicted max shift from clustering = ln(theta)/rate')
    for D in Ds:
        tc = sum(theta[('cone', D)]) / len(theta[('cone', D)])
        th = sum(theta[('half', D)]) / len(theta[('half', D)])
        P('D=%2d cone %.1f steps   half %.2f steps' % (D, math.log(tc) / rc, math.log(th) / rh))
    open(out, 'w').write('\n'.join(lines) + '\n')

main()
