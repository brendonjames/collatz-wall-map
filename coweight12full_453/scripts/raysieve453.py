"""Build 453 E1b: lens sieve on the pinned shadow-ray equation for |Z| = 14, 15 (k = 5, 6 upper zeros), same equation as
coweight12_422's raysieve422 (re-implemented here, vectorised; 422's raw folder is never written):
        2^9 (2^a - 1) = 3^13 (3^E - 1 - 2 sum_i 3^{u_i}),   a = n - 8 >= 1,  E = D - 13.
Families come from this build's cone (E1a, raw/E1_cone_s5/s6): upper zero exponents x_i -> residues r_i = x_i - 13 mod 393120,
E = e mod 786240.  One residue per zero holds for k <= 6 (PROVED in build453.md: token window spread <= k - 1 <= 5 < 6 = min gcd).
Unknowns lifted to clock CLK: every tuple (E mod CLK, u_i mod CLK) tested on 2^10 (target 512, or 0 for the a = 0 control)
and on every odd prime p < PMAX with ord_p(2) | M_ray, ord_p(3) | CLK, ord_p(3) not dividing 393120.
usage: raysieve453.py CLK PMAX target(512|0)"""
import sys, os, json, itertools
sys.dont_write_bytecode = True
import numpy as np
from math import lcm
from sympy import primerange, n_order
M_RAY = 163966154111079463951335996286866622653415831762847135191645545483286770432000
CLK = int(sys.argv[1]); PMAX = int(sys.argv[2]); TGT = int(sys.argv[3])
lens = [p for p in primerange(5, PMAX) if pow(3, CLK, p) == 1 and pow(2, M_RAY, p) == 1]
useful = [p for p in lens if 393120 % n_order(3, p) != 0]
print(f'CLK = {CLK}: {len(lens)} odd lenses below {PMAX:.0e} with ord_p(2) | M_ray; {len(useful)} see beyond the pins: {useful[:20]}', flush=True)
FAM = {14: [((-2, -2, -2, -1, -1), 1), ((-1, -1, -1, 1, 2), 3), ((0, 0, 0, 0, 2), 3), ((0, 1, 1, 1, 1), 3), ((0, 1, 2, 3, 4), 5)],
       15: [((-2, -2, -2, -1, -1, 1), 2), ((-1, -1, -1, 0, 0, 0), 2), ((-1, -1, -1, 1, 2, 3), 4), ((0, 0, 0, 0, 2, 3), 4),
            ((0, 1, 1, 1, 1, 3), 4), ((0, 1, 2, 2, 2, 2), 4), ((0, 1, 2, 3, 4, 5), 6)]}
EC = lcm(CLK, 786240); UC = lcm(CLK, 393120)
def table(m, vals): return np.array([pow(3, int(x), m) for x in vals], dtype=np.int64)
res = {}
for Z, fams in FAM.items():
    for rs, e in fams:
        assert sum(3 ** (r + 2) for r in rs) == 9 * (3 ** e - 1) // 2      # the family folds to Q_e (exact integer check, shift 2)
        Es = [e + 786240 * j for j in range(EC // 786240)]
        Us = [[(r % 393120) + 393120 * j for j in range(UC // 393120)] for r in rs]
        shape = [len(Es)] + [len(u) for u in Us]
        def bracket(m):            # 3^E - 1 - 2 sum 3^u  (mod m), over the full product grid
            acc = table(m, Es).reshape([-1] + [1] * len(Us)) - 1
            for i, u in enumerate(Us):
                sh = [1] * (len(Us) + 1); sh[i + 1] = -1
                acc = acc - 2 * table(m, u).reshape(sh)
            return np.mod(acc, m)
        alive = np.mod(pow(3, 13, 1024) * bracket(1024), 1024) == TGT
        first = {'1024': int((~alive).sum())}
        for p in useful:
            if not alive.any(): break
            k = alive & (bracket(p) != 0); first[str(p)] = int(k.sum()); alive &= ~k
        first = {q: c for q, c in first.items() if c}
        surv = np.argwhere(alive)
        tot = int(np.prod(shape))
        print(f'|Z| = {Z}, residues {rs} mod 393120, E = {e} mod 786240: {tot} lifted tuples, {len(surv)} survive; first killers {first}', flush=True)
        exact = all(r >= 0 for r in rs)
        if TGT == 0: print(f'   control: exact lift (j = 0 everywhere) alive = {bool(alive[(0,) * (len(rs) + 1)])}; family has an exact integer analogue: {exact}')
        res[f'{Z}:{rs}:{e}'] = dict(tuples=tot, alive=int(len(surv)), killers=first, trivial_alive=bool(alive[(0,) * (len(rs) + 1)]))
json.dump({'CLK': CLK, 'TGT': TGT, 'useful': useful, 'res': res}, open(os.environ.get('RAW453', '/mnt/project-files/coweight12full_453/raw') + f'/E1_raysieve_{CLK}_t{TGT}.json', 'w'))
