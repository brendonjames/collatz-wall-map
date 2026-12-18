"""Build 483 E2: lens sieve on the pinned shadow-ray equation for k = 7, 8 upper zeros (|Z| = 16, 17), on the gcd >= 12 modulus set.
        2^9 (2^a - 1) = 3^13 (3^E - 1 - 2 sum_i 3^{u_i}),   a = n - 8 >= 1, a = 0 mod M6,  E = D - 13.
M6 = lcm(R, o_L : L in {72, 84, 96, 108, 120, 144}); the cone (E1) pins n = 8 mod M6 and the zero residues u_i = r_i mod 30240 = lcm(L's)
(one residue per zero: spread <= k - 1 <= 11 < 12 = min pairwise gcd), E = e mod 60480.  Unknowns lifted to the clock CLK = 8 * 30240:
8 lifts per zero, 4 for E.  Lenses: 2^10 (target 512, or 0 for the a = 0 control) and every odd prime p < PMAX with ord_p(2) | M6,
ord_p(3) | CLK, ord_p(3) not dividing 30240 (sees beyond the pins).  usage: raysieve483.py PMAX target outdir"""
import sys, os, json, itertools, time
sys.dont_write_bytecode = True
import numpy as np
from math import lcm, gcd
from sympy import primerange, n_order
sys.path.insert(0, '/mnt/project-files/carryjump371/scripts')
from lib341 import factor_3L
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from families483 import families
R = 1596218129234820; LS = (72, 84, 96, 108, 120, 144)
PMAX = int(float(sys.argv[1])); TGT = int(sys.argv[2]); OUT = sys.argv[3]
def oL(L):
    F = factor_3L(L); o = 1
    for p, e in F.items():
        if p != 2: o = lcm(o, n_order(2, p ** e))
    return o
M6 = R
for L in LS: M6 = lcm(M6, oL(L))
PIN = 30240; CLK = 8 * PIN; EPIN = 2 * PIN
lens = [p for p in primerange(5, PMAX) if pow(3, CLK, p) == 1 and pow(2, M6, p) == 1]
useful = [p for p in lens if PIN % n_order(3, p) != 0]
log = []; say = lambda s: (log.append(s), print(s, flush=True))
say(f'M6 = lcm(R, o_L) has {len(str(M6))} digits; CLK = {CLK}: {len(lens)} odd lenses below {PMAX:.0e} with ord_p(2) | M6; {len(useful)} see beyond the pins: {useful[:12]}')
EC = lcm(CLK, EPIN); UC = lcm(CLK, PIN)
res = {}
for k in (7, 8):
    for rs, e in families(k):
        Es = np.array([e + EPIN * j for j in range(EC // EPIN)], dtype=object)
        Us = [[(r % PIN) + PIN * j for j in range(UC // PIN)] for r in rs]
        nU = len(Us[0]); tot = len(Es) * nU ** k; alive_total = 0; first = {}; triv = None
        # chunk over (E lift, first-zero lift); vectorise the remaining k - 1 zeros
        rest = list(itertools.product(range(nU), repeat=k - 1)); idx = np.array(rest, dtype=np.int64)
        def col(m, i): return np.array([pow(3, int(x), m) for x in Us[i]], dtype=np.int64)
        tabs = {}
        for m in [1024] + useful: tabs[m] = [col(m, i) for i in range(k)]
        for ie, E in enumerate(Es):
            for j0 in range(nU):
                def bracket(m):
                    T = tabs[m]; acc = np.full(len(idx), (pow(3, int(E), m) - 1 - 2 * int(T[0][j0])) % m, dtype=np.int64)
                    for i in range(1, k): acc = (acc - 2 * T[i][idx[:, i - 1]]) % m
                    return acc
                alive = (pow(3, 13, 1024) * bracket(1024)) % 1024 == TGT
                first['1024'] = first.get('1024', 0) + int((~alive).sum())
                for p in useful:
                    if not alive.any(): break
                    kk = alive & (bracket(p) != 0); first[str(p)] = first.get(str(p), 0) + int(kk.sum()); alive &= ~kk
                alive_total += int(alive.sum())
        # the exact lift (u_i = r_i mod CLK, E = e) tested on its own, scalar, on every lens
        def scal(m, E, us): return (pow(3, E, m) - 1 - 2 * sum(pow(3, u, m) for u in us)) % m
        ue = [r % CLK for r in rs]
        triv = (pow(3, 13, 1024) * scal(1024, e, ue)) % 1024 == TGT and all(scal(p, e, ue) == 0 for p in useful)
        first = {q: c for q, c in first.items() if c}
        say(f'k = {k} (|Z| = {9 + k}), r = {rs}, e = {e}: {tot} lifted tuples, {alive_total} survive; first killers {first}' + (f'; exact lift alive = {triv}' if TGT == 0 else ''))
        res[f'{k}:{rs}:{e}'] = dict(tuples=tot, alive=alive_total, killers=first, trivial_alive=triv)
open(os.path.join(OUT, f'E2_raysieve_t{TGT}.txt'), 'w').write('\n'.join(log) + '\n')
json.dump(dict(CLK=CLK, TGT=TGT, useful=useful, res=res), open(os.path.join(OUT, f'E2_raysieve_t{TGT}.json'), 'w'), indent=1)
