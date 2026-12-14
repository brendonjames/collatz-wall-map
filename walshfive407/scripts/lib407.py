"""Build 407 shared kernel (same machines as mirrorodd373: B32 = B_{3,2}, B32P, B52 = B_{5,2}).
Coin at image y, phase h (= P^n): c = least t < 8 with y + t h = 3 mod 4; children t = c, c + 4 with weight rho^{S_2(t)}, rho = 1/2;
next image step(y + t h).  k = 1 kernel on u = z mod 32, h mod 32:
  M_1(u) = sum_t rho^S(t),  D_1(u) = sum_t rho^S(t) (1[c'=0] - 1[c'=3]),  X_1(u) = sum_t rho^S(t) (2*1[c'=0] - 1[c'=3]),  c' = coin of the child.
Exact Fractions throughout."""
from fractions import Fraction as F
MACH = {'B32': (9, lambda y: (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8),
        'B32P': (9, lambda y: (9 * y + 5) // 8 if y % 8 == 3 else (9 * y - 7) // 8),
        'B52': (25, lambda y: (25 * y + 5) // 8 if y % 8 == 3 else (25 * y + 1) // 8)}
RHO = F(1, 2)
def coin(y, h):
    for t in range(8):
        if (y + t * h) % 4 == 3: return t
def S2(t): return bin(t).count('1')
def children(m, y, h):
    """list of (t, weight, next image) for image y at phase h; y, h nonnegative ints (y exact enough for the caller's modulus)."""
    P, step = MACH[m]; c = coin(y, h); out = []
    for q in (0, 1):
        t = c + 4 * q; yy = y + t * h
        out.append((t, RHO**S2(t), step(yy)))
    return out
def kernel1(m, h):
    """(M, D, X) on u mod 32 at phase h (mod 32), exact."""
    P = MACH[m][0]; M = []; D = []; X = []
    for u in range(32):
        mm = dd = xx = F(0)
        for t, w, z in children(m, u, h % 32):
            c2 = coin(z % 4, (P * h) % 4); mm += w; dd += w * ((c2 == 0) - (c2 == 3)); xx += w * (2 * (c2 == 0) - (c2 == 3))
        M.append(mm); D.append(dd); X.append(xx)
    return M, D, X
def phases(m, K):
    P = MACH[m][0]; s = set(); x = 1
    while x not in s: s.add(x); x = x * P % 2**K
    return sorted(s)
