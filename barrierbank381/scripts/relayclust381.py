# Build 381 E2: family clustering for the memoryless relays (9/8 and B5 5/4).
# Same active phase as 350's census_relay; then the blank-tape ringdown
# z -> (p z + e[z mod q]) / q while z mod q is allowed. Top-50 seeds by R are
# grouped into families when their ringdown orbits meet within D steps.
# usage: relayclust381.py BMAX
import sys, math, importlib.util
from collections import Counter
spec = importlib.util.spec_from_file_location("sk", "/mnt/project-files/skewadic347/scripts/skewadic347.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)

def run(R, allowed, Bmax, label, rho):
    q, p = R.q, R.p
    f = lambda z: (p * z + R.e[z % q]) // q
    states = [(0, False)]; P = 1
    gaps = []; ths = []
    for B in range(1, Bmax + 1):
        Pinv = pow(P, -1, q); new = []
        for C, _ in states:
            for d in allowed:
                b = ((d - C) * Pinv) % q
                v = C + P * b
                new.append(((p * v + R.e[d]) // q, b != 0))
        states = new; P *= p
        if B < 10: continue
        seeds = []
        for C, top in states:
            if not top: continue
            z = C; r = 0
            while z % q in allowed and r < 10 ** 6:
                z = f(z); r += 1
            seeds.append((r, C))
        seeds.sort(key=lambda t: -t[0]); N = len(seeds); top = seeds[:50]
        # families at depth 5 (distinct tanks count separately; equal tanks merge at step 0)
        par = list(range(len(top)))
        def fd(a):
            while par[a] != a: par[a] = par[par[a]]; a = par[a]
            return a
        first = {}
        for i, (_, C) in enumerate(top):
            z = C
            for s in range(6):
                if z in first: par[fd(first[z])] = fd(i)
                else: first[z] = i
                z = f(z)
        nf = len(set(fd(i) for i in range(len(top))))
        dup = len(top) - len(set(C for _, C in top))
        th = nf / len(top); ths.append(th)
        Rmax = seeds[0][0]; L = math.log(N) / math.log(1 / rho)
        Ei = sum(1 - (1 - rho ** k) ** N for k in range(1, 400))
        gaps.append((Rmax - L, Rmax - Ei))
        print('%s B=%2d seeds %7d Rmax %2d logN %.2f E_iid %.2f families/50 %2d (identical tanks %d)' % (label, B, N, Rmax, L, Ei, nf, dup))
    mt = sum(ths) / len(ths)
    ga = sum(g[0] for g in gaps) / len(gaps); gb = sum(g[1] for g in gaps) / len(gaps)
    print('%s: mean theta %.3f -> shift %.2f; mean gap vs logN %+.2f, vs E_iid %+.2f, iid bias %+.2f' %
          (label, mt, math.log(mt) / math.log(1 / rho), ga, gb, ga - gb))

Bmax = int(sys.argv[1])
run(sk.M98, (3, 7), Bmax, '9/8 relay', 0.25)
run(sk.M54, (1, 3), Bmax, 'B5 relay', 0.5)
