"""Build 405 hot lift (371's lift2_371.py, copied; input/output now plain text "b c n0" so hot and cold read the same file).
Build 371 E1 second lift: every residue kept by lift371.py (joint bound < 48, n mod Mod = lcm(o72, o48, o54)) with bound < T is split by n mod
lcm(Mod, o78) (22,607 lifts each) and the L = 78 carry-drop bound joins the max.  Survivors (< T) are written for the next lift.
Usage: lift2_371.py T LNEW ORD_LNEW [input.json] [output.json]"""
import json, sys, time
from math import lcm
from multiprocessing import Pool
T = int(sys.argv[1]); LN = int(sys.argv[2]); ON = int(sys.argv[3])
IN = sys.argv[4]; OUT = sys.argv[5]; MODIN = int(sys.argv[6]); NPROC = int(sys.argv[7]) if len(sys.argv) > 7 else 1
MN = 3**LN - 1; Mo = MN
while Mo % 2 == 0: Mo //= 2
from sympy import primefactors as pf
assert pow(2, ON, Mo) == 1 and all(pow(2, ON // p, Mo) != 1 for p in pf(ON))
TB = bytes(sum(int(d) for d in __import__('numpy').base_repr(r, 3)) if r else 0 for r in range(3**10))
def s3(x):
    s = 0
    while x: x, r = divmod(x, 59049); s += TB[r]
    return s
Mod = MODIN; NewMod = lcm(Mod, ON); F = NewMod // Mod
def work(item):
    b, c, n0 = item; K = pow(2, c, 3**13); wk = sum(int(t) for t in __import__('numpy').base_repr(K, 3))
    X = pow(2, n0 + Mod, MN); st = pow(2, Mod, MN); out = []; mn = 10**9
    for k in range(F):
        Y = X - K
        if Y < 0: Y += MN
        s = 2 * LN if Y == 0 else s3(Y)
        j = max(b, wk + s)
        if j < mn: mn = j
        if j < T: out.append((j, c, str((n0 + Mod * (k + 1)) % NewMod)))
        X = X * st % MN
    return mn, out
if __name__ == '__main__':
    t0 = time.time(); items = [(int(b), int(c), int(n)) for b, c, n in (l.split() for l in open(IN)) if int(b) < T]
    with Pool(NPROC) as p: res = p.map(work, items, chunksize=8)
    surv = sorted(x for r in res for x in r[1]); mins = {}
    for r in res: mins[r[0]] = mins.get(r[0], 0) + 1
    open(OUT, 'w').write(''.join(f'{j} {c} {n}\n' for j, c, n in surv)); print('NewMod', NewMod)
    print(f'L = {LN}: {len(items)} residues < {T} lifted x {F} = {len(items)*F} cells in {time.time()-t0:.0f} s; '
          f'per-residue minimum joint bound histogram {dict(sorted(mins.items()))}; survivors below {T}: {len(surv)}; '
          f'their bounds {dict(sorted(__import__("collections").Counter(s[0] for s in surv).items()))}')
