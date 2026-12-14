# P0.1 premise probe: does the L-step minimum weight depend only on z mod 8^L, or also on the depth m (via 9^m)?
import random, sys
def step(z, m, lp):
    b = ((7 if lp else 3) - z) & 7
    t = z + b * 9**m
    u = 9 * t + (9 if lp else 5)
    assert u % 8 == 0
    return u // 8, bin(b).count('1')
def mc(z, m, L):
    if L == 0: return 0
    best = 99
    for lp in (0, 1):
        u, c = step(z, m, lp)
        best = min(best, c + mc(u, m + 1, L - 1))
    return best
random.seed(370)
for L in (2, 3, 4, 5):
    seen = {}; dep_m = 0; dep_z = 0; tests = 0
    for _ in range(4000):
        r = random.randrange(8**L); m = random.randrange(1, 60)
        z = r + 8**L * random.randrange(0, 9**m)    # any integer with this residue
        v = mc(z, m, L); tests += 1
        key = (r, m % (8**max(L - 2, 0)) if L >= 2 else 0)
        if key in seen and seen[key] != v: dep_z += 1
        seen.setdefault(key, v)
    # now fix r and vary m
    diffs = 0; tot = 0
    for _ in range(300):
        r = random.randrange(8**L)
        vals = set(mc(r, m, L) for m in range(1, 1 + 8**max(L-2,0) if L>2 else 9))
        tot += 1; diffs += (len(vals) > 1)
    print(f"L={L}: (z mod 8^L, m mod 8^(L-2)) determines cost: {dep_z==0} over {tests} random lifts; residues whose cost varies with m: {diffs}/{tot}")
