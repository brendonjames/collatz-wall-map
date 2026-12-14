#!/usr/bin/env python3
"""Build 362 E1.2 + machine controls: once Psi_B == 0, K = lambda D_B. Machines as in 291 (run_machine): 3x+1 (T), 5x+1,
B3 / B32 micro machines (one step = one return), and the halving wire x -> floor(x/2).
(1) lambda <= 0 dies on every machine with exact halving seeds: D_B(2^W x) >= D_B(x).
(2) lambda > 0 dies on 3x+1 (seeds 2^W u - 1 -> 3^W u - 1) and B32 (seeds 2^(3W) t - 5 ride the -5 ghost, x 9/8 per return).
(3) positive controls: lambda D_B certifies the wire for 2^W >= B (proof) and B3 for large W (sampling); 5x+1 has the cycle 13.
usage: drains362.py"""
import sys, random
sys.path.insert(0, '/mnt/project-files/base6_291/scripts')
def T(x, a=3): return x // 2 if x % 2 == 0 else (a * x + 1) // 2
def run(name, y, W):
    if name == '3x+1':
        for _ in range(W): y = T(y)
        return y
    if name == '5x+1':
        for _ in range(W): y = T(y, 5)
        return y
    if name == 'wire':
        return y >> W
    cap = 1 if name == 'B3' else 2
    for _ in range(W):
        s = 0
        while True:
            if y % 2 == 0: y //= 2; s = 0
            elif s < cap: y = (3 * y + 1) // 2; s += 1
            else: y = (y + 1) // 2; s = 0
            if s == 0: break
    return y
def D(x, B):
    n = 0
    while x: x //= B; n += 1
    return n
rnd = random.Random(3620)
BASES = (3, 5, 7, 9, 15)
# (1)
bad = 0
for B in BASES:
    for W in range(1, 13):
        for N in range(1, 40):
            x = B ** N
            for name in ('3x+1', 'B32', 'B3', '5x+1', 'wire'):
                if run(name, 2 ** W * x, W) != x: bad += 1
            if D(2 ** W * x, B) < D(x, B): bad += 1
print(f"(1) halving seeds 2^W B^N -> B^N in W steps on 3x+1, B32, B3, 5x+1 and the wire, and D_B(2^W x) >= D_B(x): failures {bad}  -> lambda <= 0 can never pay for a halving (PROVED)")
# (2)
bad3 = badB = 0; ex = []
for B in BASES:
    for W in range(1, 13):
        for u in (1, 3, 7, 2 ** 20 + 1, B ** 12):
            y = 2 ** W * u - 1; z = run('3x+1', y, W)
            if z != 3 ** W * u - 1 or D(z, B) < D(y, B): bad3 += 1
        for t in (1, 3, 5, B ** 9 + 2):
            y = 2 ** (3 * W + 3) * t - 5; z = run('B32', y, W)
            if not (z > y and D(z, B) >= D(y, B)): badB += 1
            if B == 3 and t == 1 and W in (1, 4, 12): ex.append((W, y, z))
print(f"(2) 3x+1 drain T^W(2^W u - 1) = 3^W u - 1 with D_B not decreasing: failures {bad3}; B32 ghost-(-5) drain 2^(3W+3) t - 5 grows over W returns: failures {badB}")
for W, y, z in ex: print(f"    B32 example W = {W}: {y} -> {z}  (ratio {z / y:.4f}, (9/8)^W = {(9 / 8) ** W:.4f})")
print("    so lambda > 0 dies on 3x+1 and B32 for every odd base, every W (PROVED: the seeds grow, so D_B cannot drop)")
# (3) positive controls
for B in BASES:
    Wmin = next(W for W in range(1, 10) if 2 ** W >= B)
    ok = all(D(x >> Wmin, B) <= D(x, B) - 1 for x in list(range(B ** 3, B ** 3 + 20000)) + [rnd.randrange(B ** 20, B ** 30) for _ in range(5000)])
    rows = []
    for W in range(1, 13):
        viol = 0
        for _ in range(4000):
            y = rnd.randrange(B ** 25, B ** 40)
            if D(run('B3', y, W), B) > D(y, B) - 1: viol += 1
        rows.append(viol)
    W3 = next((W for W in range(1, 13) if rows[W - 1] == 0), None)
    print(f"(3) base {B}: wire certified by lambda D_B from W = {Wmin} (2^W >= B; sampled check {ok}); B3 sampled violations per W = 1..12 (4000 seeds each): {rows} -> first clean W = {W3}")
cyc = [13]
for _ in range(10):
    cyc.append(T(cyc[-1], 5))
    if cyc[-1] == 13: break
print(f"(3) 5x+1 cycle from 13: {cyc} (period {len(cyc) - 1}); along it every K returns to its start, so no K certifies 5x+1 at any W")
