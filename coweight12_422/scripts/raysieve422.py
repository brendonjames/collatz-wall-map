"""Build 422 E1: lens sieve on the pinned shadow-ray equation for |Z| = 9 + k (k = 2, 3, 4, i.e. |Z| = 11, 12, 13).

On the R-ray with |Z| <= 13 the cone of Build 399 forces n = 8 mod M_ray, D - 13 = k mod 786240 and the upper zeros at
13 + u_i with u_i = i mod 393120 (i = 0..k-1).  Writing a = n - 8 >= R and E = D - 13 the exact equation is
        2^9 (2^a - 1) = 3^13 (3^E - 1 - 2 sum_i 3^{u_i}).
Lenses: odd primes p with ord_p(2) | M_ray (so the left side is 0 mod p) and ord_p(3) | CLK, plus 2^10 (left side 512, since a >= 10).
Unknowns: E mod CLK (E = k mod 786240) and u_i mod CLK (u_i = i mod 393120).  Every residue tuple is tested on every lens
(exact integers).  Survivors are printed; the trivial lift u_i = i, E = k is the padded 2^8 shadow itself."""
import sys, itertools, json
sys.dont_write_bytecode = True
from math import lcm
from sympy import primerange, n_order
M_RAY = 163966154111079463951335996286866622653415831762847135191645545483286770432000
CLK = int(sys.argv[1]) if len(sys.argv) > 1 else 3144960
PMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3 * 10 ** 6
assert CLK % 786240 == 0 or CLK % 393120 == 0
lens = [p for p in primerange(5, PMAX) if pow(3, CLK, p) == 1 and pow(2, M_RAY, p) == 1]
useful = [p for p in lens if 393120 % n_order(3, p) != 0]
print(f'CLK = {CLK}: {len(lens)} odd lenses below {PMAX:.0e} with ord_p(2) | M_ray; {len(useful)} see beyond the 393120 pins: {useful[:30]}')
EC = lcm(CLK, 786240); UC = lcm(CLK, 393120)
# token families (PROVED in the report): each upper zero has ONE residue r mod 393120 (all gcds of the 8 moduli are >= 6 > 3),
# and the k tokens fold, with carries of three equal tokens, to Q_e = 3^13 + ... + 3^(12+e), e = E mod 786240, e = k mod 2.
FAM = {11: [((0, 1), 2)],
       12: [((0, 1, 2), 3), ((-1, -1, -1), 1)],
       13: [((0, 1, 2, 3), 4), ((-1, -1, -1, 1), 2), ((0, 0, 0, 0), 2)]}
res = {}
for Z, fams in FAM.items():
    for rs, e in fams:
        Es = [e + 786240 * j for j in range(EC // 786240)]
        Us = [[(r % 393120) + 393120 * j for j in range(UC // 393120)] for r in rs]
        alive = []; tot = 0
        for E in Es:
            for uu in itertools.product(*Us):
                tot += 1
                if (pow(3, 13, 1024) * (pow(3, E, 1024) - 1 - 2 * sum(pow(3, u, 1024) for u in uu))) % 1024 != 512: continue
                ok = True
                for p in useful:
                    if (pow(3, E, p) - 1 - 2 * sum(pow(3, u, p) for u in uu)) % p: ok = False; break
                if ok: alive.append((E, uu))
        print(f'|Z| = {Z}, upper residues {rs} mod 393120, E = {e} mod 786240: {tot} lifted tuples, {len(alive)} survive')
        for s_ in alive[:6]: print('   survivor', s_)
        res[f'{Z}:{rs}:{e}'] = {'tuples': tot, 'alive': len(alive), 'sample': [[int(s_[0]), *map(int, s_[1])] for s_ in alive[:20]]}
json.dump({'CLK': CLK, 'useful': useful, 'res': res}, open(f'/mnt/project-files/coweight12_422/raw/E1_raysieve_{CLK}.json', 'w'))
