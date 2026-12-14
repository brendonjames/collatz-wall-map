#!/usr/bin/env python3
"""Planted controls for fold331 + lifter in the i >= 301 regime.  Choose relative exponents x < y, solve z (mod 2^18) so
that B = 1 + 3^x + 3^y + 3^z = 0 mod 2^20, choose i0, and DEFINE the class residues Q := B * 2^-i0 (mod every odd prime
used, and mod 3^6).  A sound fold must report a survivor with i = i0 (mod 7776) and free residues = (x, y, z) mod 7776,
and the lifter (with this Q) must keep it alive through e = 16 (2^18, 257, 1153, 10369, 65537 all switched on)."""
import sys, random, subprocess
sys.path.insert(0, '/mnt/project-files/twobitfold331/scripts')
R1P = [5, 7, 13, 17, 19, 37, 73, 97, 109, 487]; VP = [163, 193, 433, 577, 1297, 2593, 3889]; PR = R1P + VP
LIFT = [5, 7, 13, 17, 19, 37, 73, 97, 109, 163, 193, 257, 433, 487, 577, 1153, 1297, 2593, 3889, 10369, 65537]
def _ord(a, G):
    n = G - 1; o = n
    for q in (2, 3, 5, 7, 11, 13):
        while o % q == 0 and pow(a, o // q, G) == 1: o //= q
    return o
O3 = {G: _ord(3, G) for G in LIFT}
def zsolve(x, y, bits=20):
    # 3^z = -(1 + 3^x + 3^y) mod 2^bits ; z mod 2^(bits-2) by bitwise lifting
    t = -(1 + pow(3, x, 2 ** bits) + pow(3, y, 2 ** bits)) % 2 ** bits
    if t % 8 not in (1, 3): return None
    z = 0 if t % 8 == 1 else 1
    for b in range(1, bits - 2):
        if pow(3, z, 2 ** (b + 3)) != t % 2 ** (b + 3): z += 2 ** b
    return z if pow(3, z, 2 ** bits) == t else None
random.seed(3311); planted = []
while len(planted) < 4:
    x = random.randint(6, 900); y = random.randint(x + 1, 5000); z = zsolve(x, y)
    if z is None or z <= y: continue
    i0 = random.randrange(7776); B = 1 + 3 ** x + 3 ** y + 3 ** z
    Q = {G: B * pow(2, -i0, G) % G for G in set(PR + LIFT)}
    Q3 = B * pow(2, -i0, 3 ** 6) % 3 ** 6
    planted.append((x, y, z, i0, Q, Q3))
with open('/tmp/b331/plant_cls.txt', 'w') as f:
    for n, (x, y, z, i0, Q, Q3) in enumerate(planted):
        f.write("P%d 5 %d %s\n" % (n, Q3, " ".join(str(Q[G]) for G in PR)))
out = subprocess.run(['/tmp/b331/fold331', '/tmp/b331/plant_cls.txt', '7', '100000'], capture_output=True, text=True).stdout
for n, (x, y, z, i0, Q, Q3) in enumerate(planted):
    want = sorted([x % 7776, y % 7776, z % 7776])
    hits = [l for l in out.splitlines() if l.startswith('SURV P%d ' % n) and ('i%%7776=%d ' % i0) in l and sorted(int(v) for v in l.split('free=')[1].split(',')) == want]
    # lift the planted residues with the planted Q
    T = 0; states = [tuple(want)]; e = 5; hist = []
    def ok(st, e):
        m2 = 2 ** (e + 2)
        if (1 + sum(pow(3, v, m2) for v in st)) % m2: return False
        for G in LIFT:
            o3 = O3[G]
            if (2 ** e * 243) % o3: continue
            if (1 + sum(pow(3, v, G) for v in st) - Q[G] * pow(2, i0, G)) % G: return False
        return True
    states = [s for s in states if ok(s, 5)]; hist.append(len(states))
    while e < 16 and states:
        step = 2 ** e * 243; e += 1
        states = [c for s in states for b in range(8) for c in [tuple(v + step * ((b >> t) & 1) for t, v in enumerate(s))] if ok(c, e)]
        hist.append(len(states))
    true_res = tuple(sorted([x % (2 ** 16 * 243), y % (2 ** 16 * 243), z % (2 ** 16 * 243)]))
    print("planted P%d: x=%d y=%d z=%d i0=%d | fold survivor found: %s | lifted to e=16: %d states, planted residues among them: %s"
          % (n, x, y, z, i0, bool(hits), len(states), any(tuple(sorted(s)) == true_res for s in states)))
