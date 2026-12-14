#!/usr/bin/env python3
"""verify_threeswitch.py -- Build 335 extension of xray322/universal_seam.py: its 30 checks plus X1-X5 (35 total).
Standard library only, exact arithmetic.   python3 -I verify_threeswitch.py --verify"""
import sys, os, math, random
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, '/mnt/project-files/xray322'); sys.path.insert(0, HERE)
import universal_seam as U
from bridge335 import SYS, QT, relay_z, shadow_interval, side_of_interval, tau_bounds

check = U.check

@check('X1', 'midpoint centring: z = y+7 gives z -> (9z -+ 2)/8 on B32 (z = 2, 6 mod 8); z = y+2 gives z -> (5z -+ 1)/4 on B5 (z = 1, 3 mod 4)')
def _():
    rnd = random.Random(1)
    for y in list(range(-2000, 2000)) + [rnd.getrandbits(256) for _ in range(2000)]:
        if y % 8 == 3: assert (9 * y + 5) // 8 + 7 == (9 * (y + 7) - 2) // 8 and (y + 7) % 8 == 2
        if y % 8 == 7: assert (9 * y + 9) // 8 + 7 == (9 * (y + 7) + 2) // 8 and (y + 7) % 8 == 6
        if y % 4 == 3: assert (5 * y + 1) // 4 + 2 == (5 * (y + 2) - 1) // 4 and (y + 2) % 4 == 1
        if y % 4 == 1: assert (5 * y + 3) // 4 + 2 == (5 * (y + 2) + 1) // 4 and (y + 2) % 4 == 3
    return 'both relays become symmetric +-kicks around the ghosts\' midpoint (-7, -2)'

@check('X2', 'shadow theorem: |tau| <= 2 (B32), 1 (B5); a low letter forces frac(x) <= exactly 4/9 (2/5); every relay prefix shadow sits on its own side')
def _():
    for name in ('B32', 'B5', 'C2'):
        S = SYS[name]; M, rho, h = tau_bounds(name)
        assert (S['res'][-1] + rho * (-h + M)) / QT[name] == S['gap'][0]
        assert (S['res'][1] + rho * (h - M)) / QT[name] == S['gap'][1]
    rnd = random.Random(2); n = 0
    for name, mid, mods in (('B32', 7, (3, 7, 8)), ('B5', 2, (1, 3, 4))):
        for _ in range(1500):
            y = rnd.getrandbits(120); y += (mods[rnd.randrange(2)] - y) % mods[2]
            sig, _z = relay_z(name, y + mid, 300); lo, hi = shadow_interval(name, y + mid, sig)
            r = F(SYS[name]['p'], SYS[name]['q'])
            for t in range(len(sig)):
                assert side_of_interval(lo * r ** t / QT[name], hi * r ** t / QT[name], SYS[name]['gap']) == sig[t]
            n += 1
    return f'gap edges are exactly the extreme shadows; {n} random relay prefixes land on their own side every step'

@check('X3', 'the holdout cell [122224, 122225] of Build 317 contains no integer relay: its only anchors 122215, 122219 stop after 1 step; xi*** has defect D_0 != 0')
def _():
    c = 122224; anch = []
    for y in range(c - 10, c - 3):
        if y % 8 not in (3, 7): continue
        sig, _ = relay_z('B32', y + 7, 10 ** 4); lo, hi = shadow_interval('B32', y + 7, sig)
        if hi >= c and lo <= c + 1: anch.append((y, len(sig)))
    assert anch == [(122215, 1), (122219, 1)], anch
    xi = F('122224.9734776953839586361108610549969476968323289238'); x = xi / 8; sig = []
    for t in range(800):
        f = x - math.floor(x); sig.append(-1 if f <= F(4, 9) else 1); x *= F(9, 8)
    tau0 = sum(F(8, 9) ** (s + 1) * sig[s] for s in range(800)) / 4
    D0 = xi - tau0 - (8 * math.floor(xi / 8) + 4 + 2 * sig[0])
    assert abs(D0 + F(6687, 10000)) < F(1, 10000), float(D0)
    return f'anchors {anch}; D_0(xi***) = {float(D0):.6f}: xi*** is a phantom, not an integer shadow'

@check('X4', 'the 8/9 vs 2/8 gap: given the itinerary, the real window for Z_t mod 8 has width 32/9 (3 or 4 integers), the relay keeps exactly 1; residues mod 8^m relaying m steps = 2^m')
def _():
    for m in range(6): assert sum(1 for r in range(8 ** m) if U.relay32(r, m)[0] >= m) == 2 ** m
    M = 2; counts = set()
    for tau in [F(k, 90) * F(32, 9) - 2 for k in range(91)]:
        if not (-2 <= tau <= F(14, 9)): continue
        lo, hi = -tau, F(32, 9) - tau                 # Z_t mod 8 window for a low letter
        ints = [k for k in range(math.ceil(lo), math.floor(hi) + 1)]
        assert 2 in ints; counts.add(len(ints))
    assert counts <= {3, 4}
    return f'real window holds {sorted(counts)} integers, the relay needs exactly the residue 2 (or 6); integer share of the real tube shrinks by 4 per step'

@check('X5', 'C2 lockstep: on the 3/2 relay every odd z continues (2 of 2 odd residues mod 4), and its shadow is the same exact-edge tube point; defect never opens')
def _():
    for u in range(-4001, 4002, 2):
        sig, z = relay_z('C2', u, 1); assert len(sig) == 1 and z % 2
    S = SYS['C2']; M, rho, h = tau_bounds('C2')
    assert (S['res'][-1] + rho * (-h + M)) / 4 == F(1, 3)
    return 'Archimedean side keeps 2/3, 2-adic side keeps 2/2: every integer anchor lives forever (contrast B32: 2/8)'

if __name__ == '__main__':
    if '--verify' in sys.argv:
        ok = U.verify(); sys.exit(0 if ok else 1)
    print(__doc__)
