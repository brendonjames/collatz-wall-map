#!/usr/bin/env python3
"""Build 335 P0: the real-shadow bridge between integer relays and critical real tubes. Exact (Fractions / ints).

Three relays, one pattern (z = y + midpoint of the two ghosts):
  B32 : y -> (9y+5)/8 (y = 3 mod 8, letter L, sigma=-1), (9y+9)/8 (y = 7 mod 8, letter l, sigma=+1); z = y+7: z -> (9z + 2 sigma)/8
  B5  : y -> (5y+1)/4 (y = 3 mod 4, sigma=-1),  (5y+3)/4 (y = 1 mod 4, sigma=+1);                    z = y+2: z -> (5z + sigma)/4
  C2  : u -> (3u-1)/2 (u = 1 mod 4, sigma=-1),  (3u+1)/2 (u = 3 mod 4, sigma=+1);                    z = u  : z -> (3z + sigma)/2
Real shadow: Xi = z_0 + tau_0, tau_t = sum_{s>=t} rho^(s-t+1) * sigma_s * h  (rho = q/p, h = kick/q), so (p/q)^t Xi = z_t + tau_t.
Tube coordinate x_t = (p/q)^t Xi / q (B32: q = 8, B5: q = 4, C2: q = 4)."""
import sys, math, random
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/xray322')
import universal_seam as U

SYS = {
  'B32': dict(p=9, q=8, mid=7, kick=2, res={-1: 2, +1: 6}, gap=(F(4, 9), F(5, 9))),
  'B5':  dict(p=5, q=4, mid=2, kick=1, res={-1: 1, +1: 3}, gap=(F(2, 5), F(3, 5))),
  'C2':  dict(p=3, q=2, mid=0, kick=1, res={-1: 1, +1: 3}, gap=(F(1, 3), F(2, 3))),
}
# tube modulus: x = Xi / Q  with Q = 8 (B32), 4 (B5), 4 (C2): z mod Q carries the letter
QT = {'B32': 8, 'B5': 4, 'C2': 4}

def relay_z(name, z, cap):
    """run the centred relay on integer z; returns list of sigmas (stops when z mod Q is not a letter residue)."""
    S = SYS[name]; Q = QT[name]; inv = {v: k for k, v in S['res'].items()}; out = []
    while len(out) < cap and z % Q in inv:
        s = inv[z % Q]; out.append(s)
        num = S['p'] * z + S['kick'] * s
        assert num % S['q'] == 0
        z = num // S['q']
    return out, z

def tau_bounds(name):
    S = SYS[name]; rho = F(S['q'], S['p']); h = F(S['kick'], S['q'])
    M = rho * h / (1 - rho)                        # |tau| <= M
    return M, rho, h

def shadow_interval(name, z0, sig):
    """all Xi = z0 + tau_0 with tau_0's first len(sig) digits fixed, the rest free: exact interval."""
    M, rho, h = tau_bounds(name)
    part = sum(rho ** (s + 1) * sig[s] * h for s in range(len(sig)))
    w = rho ** len(sig) * M
    return z0 + part - w, z0 + part + w

def side_of_interval(lo, hi, gap):
    """lo <= hi; returns -1 if [lo,hi] lies in one [n, n+gap_lo] piece, +1 if in one [n+gap_hi, n+1], else None"""
    n = math.floor(lo)
    if hi <= n + gap[0] and lo >= n: return -1
    if lo >= n + gap[1] and hi <= n + 1: return +1
    return None

def check_shadow(name, seeds, out):
    S = SYS[name]; Q = QT[name]; bad = 0; tot = 0; steps = 0
    for z0 in seeds:
        sig, _ = relay_z(name, z0, 400)
        if not sig: continue
        lo, hi = shadow_interval(name, z0, sig)
        r = F(S['p'], S['q'])
        for t in range(len(sig)):
            a, b = lo * r ** t / Q, hi * r ** t / Q
            sd = side_of_interval(a, b, S['gap'])
            if sd != sig[t]: bad += 1; break
        tot += 1; steps += len(sig)
    out.append(f"  {name}: {tot} integer seeds, {steps} relay steps: depth-n shadow interval sits on the relay's side of the gap at every step: {bad == 0}")
    return bad == 0

def main():
    out = []; P = out.append
    P("X1  midpoint centring (exact on every residue and 3000 random 300-bit integers)")
    rnd = random.Random(335)
    for name, S in SYS.items():
        ok = True; Q = QT[name]
        ys = list(range(-4096, 4096)) + [rnd.getrandbits(300) for _ in range(3000)]
        for y in ys:
            z = y + S['mid']
            if name == 'B32':
                if y % 8 not in (3, 7): continue
                s = -1 if y % 8 == 3 else 1; y1 = (9 * y + (5 if s < 0 else 9)) // 8
            elif name == 'B5':
                if y % 2 == 0: continue
                s = -1 if y % 4 == 3 else 1; y1 = (5 * y + (1 if s < 0 else 3)) // 4
            else:
                if y % 2 == 0: continue
                s = -1 if y % 4 == 1 else 1; y1 = U.step32(y)
            ok &= (S['p'] * z + S['kick'] * s) % S['q'] == 0 and y1 + S['mid'] == (S['p'] * z + S['kick'] * s) // S['q']
            ok &= z % Q == S['res'][s]
        M, rho, h = tau_bounds(name)
        hi_side = rho * (-h + M)                  # largest tau_t when sigma_t = -1
        top = (S['res'][-1] + hi_side) / Q        # largest frac(x_t) on the low side
        P(f"  {name}: z = y + {S['mid']}: z' = ({S['p']} z {'+-'} {S['kick']})/{S['q']}, letters z = {S['res'][-1]} / {S['res'][1]} mod {Q}: {ok};"
          f"  |tau| <= {M};  sigma = -1 forces tau in [{-M}, {hi_side}], frac(x) in [0, {top}]  (gap starts at {S['gap'][0]}: exact = {top == S['gap'][0]})")
    P("\nX2  shadow theorem: every integer relay prefix of length n puts its whole depth-n shadow interval on the relay's side of the gap")
    seeds32 = [y + 7 for y in range(3, 1 << 15, 4)] + [(rnd.getrandbits(200) | 3) + 7 for _ in range(500)]
    seeds5 = [y + 2 for y in range(1, 1 << 14, 2)] + [(rnd.getrandbits(200) | 1) + 2 for _ in range(500)]
    seedsC = list(range(3, 1 << 11, 2))
    a = check_shadow('B32', seeds32, out); b = check_shadow('B5', seeds5, out)
    # C2 relays forever: cap at 60 steps
    c = True
    for u in seedsC:
        sig, _ = relay_z('C2', u, 60); lo, hi = shadow_interval('C2', u, sig)
        for t in range(60):
            if side_of_interval(lo * F(3, 2) ** t / 4, hi * F(3, 2) ** t / 4, SYS['C2']['gap']) != sig[t]: c = False; break
    P(f"  C2: {len(seedsC)} odd u, 60 steps each (never stops): shadow on the right side every step: {c}")
    P("\nC3  ghosts: the real shadows of the ghost fixed points")
    for name, g in (('B32', -5), ('B32', -9), ('B5', -1), ('B5', -3), ('C2', 1), ('C2', -1)):
        S = SYS[name]; z = g + S['mid']; sig, zz = relay_z(name, z, 200)
        lo, hi = shadow_interval(name, z, sig)
        P(f"  {name} ghost y = {g:3d} (z = {z:3d}): word {'all -1' if set(sig) == {-1} else 'all +1' if set(sig) == {1} else 'mixed'} for {len(sig)} steps; shadow Xi in [{float(lo):+.3e}, {float(hi):+.3e}]  -> Xi = {z} + ({'-' if sig[0] < 0 else '+'}{tau_bounds(name)[0]}) = {z + sig[0] * tau_bounds(name)[0]}")
    # the brief's '1/4 fixed point' reading of (-5+7)/8: frac((9/8)^t / 4)
    x = F(1, 4); t = 0
    while True:
        f = x - math.floor(x)
        if F(4, 9) < f < F(5, 9): break
        t += 1; x *= F(9, 8)
    P(f"  brief's x = (-5+7)/8 = 1/4 is NOT a tube point: frac((9/8)^t/4) enters (4/9,5/9) at t = {t}. The ghost's shadow is z + tau = 2 - 2 = 0, i.e. x = 0.")
    print("\n".join(out))
    return a and b and c

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
