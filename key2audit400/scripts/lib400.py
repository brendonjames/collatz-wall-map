"""Build 400 helpers (exact integers only).
Pinned relays in their own coordinates:
  B32 relay (ratio 9/8, letters L, l): y = 3 mod 8 -> (9y + 5)/8, y = 7 mod 8 -> (9y + 9)/8; any other residue: the relay dies.
       Centred z = y + 7 gives z -> (9z -/+ 2)/8 on z = 2 / 6 mod 8 (build 366).  Ghosts: y = -5 (z = 2), y = -9 (z = -2).
  B5 relay (ratio 5/4): y = 3 mod 4 -> (5y + 1)/4, y = 1 mod 4 -> (5y + 3)/4; even: dies.
Depth-m cylinders: the residue classes r mod q^m whose first m steps are all relay steps.  Lifting (PROVED, one line):
  T^m(r + q^m j) = T^m(r) + p^m j, so a live class has exactly as many live children as letters (2)."""
import sys
sys.dont_write_bytecode = True
def S2(x): return bin(x).count('1')
def S3(x):
    s = 0
    while x: x, d = divmod(x, 3); s += d
    return s
def b32(y):
    r = y % 8
    if r == 3: return (9 * y + 5) // 8
    if r == 7: return (9 * y + 9) // 8
    return None
def b5(y):
    r = y % 4
    if r == 3: return (5 * y + 1) // 4
    if r == 1: return (5 * y + 3) // 4
    return None
SYS = {'B32': (9, 8, b32), 'B5': (5, 4, b5)}
def cylinders(name, m, keep_levels=False):
    """yield-free: returns list of (r, y_m) for depth m (r in [0, q^m)), optionally the per-level lists."""
    p, q, T = SYS[name]
    level = [(0, 0)]; levels = [level]
    for d in range(m):
        Q = q ** d; P = p ** d; nxt = []
        for r, y in level:
            for j in range(q):
                yy = y + P * j
                t = T(yy)
                if t is not None: nxt.append((r + Q * j, t))
        level = nxt
        if keep_levels: levels.append(level)
    return levels if keep_levels else level
def full_b5(y): return y // 2 if y % 2 == 0 else (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
def tc(x, a=3): return (a * x + 1) // 2 if x & 1 else x // 2
