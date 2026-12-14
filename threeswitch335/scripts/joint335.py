#!/usr/bin/env python3
"""Build 335 E1: the joint real x 2-adic picture of the (4/9,5/9) tube. Exact.
(a) per unit cell [c, c+1], c = 6..CMAX: the real lifetime T_real(c) (Build 295 exact C engine, agetube295) against the
    integer-anchored threads: integers y0 whose depth-n shadow interval meets the cell (n = relay length of y0).
(b) multiscale: survivor measure of the real tube on xi in [A, A+L] after m steps, against the union measure of the
    depth-m shadows of the integers that relay >= m steps (the integer-anchored part of the real tube).
(c) the real lifetime of the depth-78 shadow interval of Build 319's 227-bit champion.
usage: joint335.py CMAX L MMAX"""
import sys, math, subprocess
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/xray322'); sys.path.insert(0, '/mnt/project-files/threeswitch335/scripts')
import universal_seam as U
from bridge335 import shadow_interval, relay_z

ENG = '/tmp/b335/agetube295'
G0, G1 = F(4, 9), F(5, 9)

def real_life(c, tmax=400000):
    r = subprocess.run([ENG, '9', '3', '4', str(c), str(c + 1), str(tmax), '0'], capture_output=True, text=True)
    line = r.stdout.splitlines()[0].split()
    return int(line[1]) if line[0] == 'EXTINCT' else None

def anchors(c):
    out = []
    for y in range(c - 10, c - 3):
        if y < 1 or y % 8 not in (3, 7): continue
        sig, _ = relay_z('B32', y + 7, 10 ** 4)
        lo, hi = shadow_interval('B32', y + 7, sig)
        if hi >= c and lo <= c + 1: out.append((y, len(sig)))
    return out

def tube_steps(pieces, m_max, record=None):
    """pieces: list of (lo, hi) in x_0 = xi/8; returns per-step total survivor measure (in xi units) and the extinction step"""
    meas = []; P = pieces; sc = F(1)
    for t in range(m_max + 1):
        new = []
        for a, b in P:
            for n in range(math.floor(a), math.floor(b) + 1):
                for l, h in ((n, n + G0), (n + G1, n + 1)):
                    L, H = max(a, l), min(b, h)
                    if L <= H: new.append((L, H))
        P = new
        meas.append(sum(b - a for a, b in P) * 8 / sc)   # back to xi units
        if not P: return meas, t
        P = [(a * F(9, 8), b * F(9, 8)) for a, b in P]; sc *= F(9, 8)
    return meas, None

def main():
    CMAX, L, MMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    out = []; P = out.append
    # (a)
    P(f"(a) unit cells [c, c+1], c = 6..{CMAX}: real lifetime vs integer-anchored threads")
    rows = []; maxA = 0; worst = None
    for c in range(6, CMAX + 1):
        T = real_life(c); an = anchors(c)
        A = max((n for _, n in an), default=0)
        rows.append((c, T, len(an), A)); maxA = max(maxA, A)
        if worst is None or T - A > worst[1] - worst[3]: worst = (c, T, len(an), A)
    na = [r[2] for r in rows]
    P(f"  cells: {len(rows)};  integer anchors per cell: min {min(na)}, max {max(na)}, histogram {[na.count(k) for k in range(max(na) + 1)]}")
    P(f"  longest integer-anchored thread in any cell: {maxA} steps;  real lifetimes: min {min(r[1] for r in rows)}, median {sorted(r[1] for r in rows)[len(rows) // 2]}, max {max(r[1] for r in rows)}")
    P(f"  cells where the real tube outlives every integer anchor: {sum(r[1] > r[3] for r in rows)} of {len(rows)}")
    P(f"  largest phantom excess T_real - A: cell {worst[0]}: T_real = {worst[1]}, anchors {worst[2]}, longest anchor {worst[3]}")
    P("  sample rows (c, T_real, #anchors, longest anchor):")
    for r in rows[:8] + [r for r in rows if r[0] in (670,)]: P(f"    {r}")
    for c, T in ((4171, 226797), (122224, 2364280)):
        an = anchors(c); P(f"    cell {c}: T_real = {T} (Builds 295/317/330); integer anchors {an}")
    # (b)
    A0 = 6
    P(f"\n(b) multiscale: real survivor density on xi in [{A0}, {A0 + L}] vs integer-shadow density on y in [1, 2^22]")
    meas, _ = tube_steps([(F(A0, 8), F(A0 + L, 8))], MMAX)
    Y = 1 << 22; lens = []
    for y in range(3, Y, 4):
        lens.append((y, len(relay_z('B32', y + 7, MMAX)[0])))
    P("   m   real density   (8/9)^m    #y <= 2^22 relaying >= m   (exact 2^22*(1/4)^m)   int-shadow density   int/real    4^(1-m)")
    for m in range(1, MMAX + 1):
        ys = [y for y, n in lens if n >= m]
        ivs = sorted(shadow_interval('B32', y + 7, relay_z('B32', y + 7, m)[0]) for y in ys)
        um = F(0); cur = None
        for lo, hi in ivs:
            if cur is None or lo > cur[1]:
                if cur: um += cur[1] - cur[0]
                cur = [lo, hi]
            else: cur[1] = max(cur[1], hi)
        if cur: um += cur[1] - cur[0]
        idens = um / Y; rd = meas[m] / L
        P(f"  {m:2d}   {float(rd):.6f}     {float(F(8, 9) ** m):.6f}   {len(ys):8d}                  {Y * 0.25 ** m:10.1f}          {float(idens):.3e}          {float(idens / rd):.3e}   {4.0 ** (1 - m):.3e}")
    # (c)
    import random
    X = 111209884854704220039493423012636946298849383006247334200693383927547
    sig, _ = relay_z('B32', X + 7, 200); lo, hi = shadow_interval('B32', X + 7, sig)
    TC = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
    _, Tx = tube_steps([(lo / 8, hi / 8)], TC)
    P(f"\n(c) 319 champion X (227 bits, relay 78 steps): its depth-78 shadow interval (width {float(hi - lo):.2e}) in the real tube: {'dies at t = ' + str(Tx) if Tx is not None else 'ALIVE at t = ' + str(TC)}")
    rnd = random.Random(335); lives = []
    for i in range(12):
        c0 = F(rnd.getrandbits(227)) + F(rnd.getrandbits(60), 1 << 60)
        _, Tr = tube_steps([(c0 / 8, (c0 + hi - lo) / 8)], TC); lives.append(Tr)
    P(f"    control: 12 random intervals of the same width at 227-bit xi: lifetimes {lives}  (None = alive at {TC})")
    print("\n".join(out))

if __name__ == '__main__':
    main()
