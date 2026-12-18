"""Build 496 shared definitions: the three mirror machines, exact Python reference (no floats)."""
import sys
sys.dont_write_bytecode = True
# name: (q, p, (d0, d1), {d: f(d)}, mirror constant c, negative fixed points)
MACH = {
    '9/8': (8, 9, (3, 7), {3: 4, 7: 9}, -14, (-5, -9)),
    '5/4': (4, 5, (1, 3), {1: 2, 3: 4}, -4, (-3, -1)),
    '7/4': (4, 7, (1, 3), {1: 4, 3: 6}, -4, (-3, -1)),
}
def step(name, z):
    q, p, D, f, c, fx = MACH[name]
    u, d = divmod(z, q)
    return p * u + f[d] if d in f else None
def tapes(name, B):
    """all 2^B tapes via the forced-digit DFS: yields (tape tuple, start m in [0, q^B), tank C)"""
    q, p, D, f, c, fx = MACH[name]
    out = []
    def rec(t, C, P, word, m, Q):
        if t == B:
            out.append((tuple(word), m, C)); return
        for d in D:
            b = next(b for b in range(q) if (C + P * b) % q == d)
            v = C + P * b
            rec(t + 1, p * (v // q) + f[d], P * p, word + [d], m + Q * b, Q * q)
    rec(0, 0, 1, [], 0, 1)
    return out
