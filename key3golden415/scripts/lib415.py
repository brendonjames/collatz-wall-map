"""Build 415 shared helpers: machines, the exact count reader for tree415.c, exact tilted residue laws for any rational rho,
the general-rho landing tables and thresholds.  Exact rationals throughout (Fractions / Python integers)."""
import sys; sys.dont_write_bytecode = True
from fractions import Fraction as Fr
import numpy as np
MACH = {'B32': 9, 'B32P': 9, 'B52': 25}
MS = ['B32', 'B52', 'B32P']
PF = '/mnt/project-files'; ROOT = f'{PF}/key3golden415'; RAW = f'{ROOT}/raw'; TMP = '/tmp/k415'
MAXD, NS, RB = 28, 85, 12
RHOS = [Fr(1, 2), Fr(9, 16), Fr(4, 7), Fr(11, 19)]
def step(m, y):
    if m == 'B32':  return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8
    if m == 'B32P': return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y - 7) // 8
    return (25 * y + 5) // 8 if y % 8 == 3 else (25 * y + 1) // 8
def pop(t): return bin(t).count('1')
_C = {}
def counts(m, bits=5):
    """CNT[d][S][z mod 2^bits] as int64 numpy (exact; counts < 2^29)."""
    if (m, bits) not in _C:
        if (m, RB) not in _C:
            _C[(m, RB)] = np.fromfile(f'{TMP}/cnt_{m}.bin', dtype=np.uint32).reshape(MAXD + 1, NS, 1 << RB).astype(np.int64)
        a = _C[(m, RB)]
        _C[(m, bits)] = a.reshape(MAXD + 1, NS, 1 << (RB - bits), 1 << bits).sum(2) if bits < RB else a
    return _C[(m, bits)]
def law(m, d, rho, bits=5):
    """exact tilted residue mass at depth d: list of Python ints, scaled by q^84 (rho = p/q), and the scale."""
    C = counts(m, bits)[d]; p, q = rho.numerator, rho.denominator
    w = [p ** s * q ** (NS - 1 - s) for s in range(NS)]
    nz = [s for s in range(NS) if C[s].any()]
    out = [0] * (1 << bits)
    for s in nz:
        row = C[s]; ws = w[s]
        for r in np.nonzero(row)[0]: out[r] += int(row[r]) * ws
    return out, q ** (NS - 1)
def Z(m, d, rho):
    C = counts(m, 0)[d][:, 0] if False else counts(m, 5)[d].sum(1)
    return sum(int(C[s]) * rho ** s for s in range(NS) if C[s])
def child_coins(m):
    cp = []
    for b in range(8):
        cs = {(3 - step(m, 3 + 4 * b + 32 * k)) % 4 for k in range(64)}; assert len(cs) == 1; cp.append(cs.pop())
    return cp
def g(sig, c): return (c == 0) - sig * (c == 3)
def xtab(m, sig):
    """phase-free landing table: next-level X^(sig) = p0 - sig p3 = sum_b nu(b) x(b)."""
    cp = child_coins(m)
    return [(g(sig, cp[b]) + sig * g(sig, cp[(b + 1) % 8])) / (1 + sig) for b in range(8)]
def ratio_of(sig, X): return sig * (1 + sig) + (1 - sig * sig) * X
def landing(m, d, rho, v=None):
    """exact M-weighted law of the landing bucket b = bits 2..4 of z + c P^d, from the depth-d tilted law mod 32."""
    if v is None: v, _ = law(m, d, rho, 5)
    h = pow(MACH[m], d, 32); nu = [Fr(0)] * 8
    for z in range(32):
        if v[z]:
            c = (3 - z) % 4; nu[((z + c * h) % 32) >> 2] += v[z] * rho ** pop(c)
    s = sum(nu); return [x / s for x in nu]
def tv(nu): return sum(abs(x - Fr(1, 8)) for x in nu) / 2
def coinlaw(v):
    t = sum(v); return [Fr(sum(v[z] for z in range(32) if (3 - z) % 4 == c), t) for c in range(4)]
def C5(v):
    t = sum(v); return Fr(32 * sum(x * x for x in v), t * t) - 1
def mu(r): return (1 + r) ** 3 / 4
def geff(r): return (1 + r) ** 6 / (4 * (1 + r * r) ** 3)
def theta3(m, rho):
    """sharp TV3 bar on nu^(rho) for Z_(n+1)/Z_n < 1: (X* - E_U x)/(max x - min x)."""
    x = xtab(m, rho); Xs = (1 - rho * (1 + rho)) / (1 - rho * rho)
    return (Xs - sum(x) / 8) / (max(x) - min(x))
def kappa_cv2(rho):
    """k = 1 rank-7 constants: M1 takes rho^pop(c) = 1, rho, rho, rho^2 on u mod 4."""
    mU = (1 + rho) ** 2 / 4; EM2 = (1 + rho * rho) ** 2 / 4
    return (1 + rho * rho) / (1 + rho) ** 2, EM2 / mU ** 2 - 1
def sqrt_bracket(x, bits=60):
    """rational lo <= sqrt(x) <= hi, hi - lo <= 2^-bits."""
    x = Fr(x); lo, hi = Fr(0), max(Fr(1), x)
    for _ in range(bits + 8):
        mid = (lo + hi) / 2
        if mid * mid <= x: lo = mid
        else: hi = mid
    return lo, hi
def fv(x, d=5): return f'{float(x):.{d}g}'
