#!/usr/bin/env python3
"""Build 385, E2: the top coefficient of the odometer digit d_k over F_3 (and the F_5 twin).
n = r0 + 2 sum_{j<k} a_j 3^j (r0 in {0,1}, a_j in F_3), d_k(n) = digit k of 2^n in base 3.
Top coefficient of r0 a_0^2..a_{k-2}^2 in g_k = d_k|_{a_{k-1}=0}:
   c_k = (f(1,.) - f(0,.)) * (-1)^(k-1) * sum_a  =  (-1)^k * S_k,  S_k = sum_{n < 2*3^(k-1)} (-1)^n d_k(2^n)   (mod 3)
Even branch (r0 = 0): c_k^even = (-1)^(k-1) * E_k,  E_k = sum_{n even < 2*3^(k-1)} d_k(2^n)   (mod 3)
Closed form (proved in build385.md): 3^k S_k = sum (-2)^n - sum chi(u) u  (mod 3^(k+1)), with w_k = (4^(3^(k-1)) - 1)/3^k:
   S_k = (1 - w_k)/3 mod 3, and w_k = 7 mod 9 for all k >= 2, so S_k = 1 and c_k = (-1)^k.
F_5 twin: n = r0 + 4 sum a_j 5^j, r0 in {0,1,2,3}; leading r0^3 coefficient by 4-point interpolation, a^4 coefficient = -sum."""
import sys, itertools, time
import numpy as np

def direct_sums3(k):
    N = 3 ** (k - 1); mod = 3 ** (k + 1); x = 1; S = 0; E = 0
    for n in range(2 * N):
        d = (x // 3 ** k) % 3
        S += d if n % 2 == 0 else -d
        if n % 2 == 0: E += d
        x = (x * 2) % mod
    return S % 3, E % 3

def closed_sums3(k):
    """S_k, E_k mod 3 from the exact congruence, all arithmetic mod 3^(k+2) / exact integers"""
    N = 3 ** (k - 1); M = 3 ** (k + 2)
    # w = (4^N - 1)/3^k  mod 9 : compute 4^N mod 3^(k+2)
    w = ((pow(4, N, M) - 1) % M) // 3 ** k % 9
    chi_u = -N                                   # sum over units u in (0,3^k) of chi(u) u, exact
    even_u = 3 * N * (N - 1) // 2 + N            # sum of units = 1 mod 3 in (0, 3^k), exact
    # 3^k S = (1 - 4^N)/3 - chi_u  (mod 3^(k+1));  3^k E = (4^N - 1)/3 - even_u (mod 3^(k+1))
    A = (1 - pow(4, N, 3 * 3 ** (k + 1))) % (3 * 3 ** (k + 1))
    assert A % 3 == 0
    S3k = (A // 3 - chi_u) % 3 ** (k + 1); assert S3k % 3 ** k == 0
    B = (pow(4, N, 3 * 3 ** (k + 1)) - 1) % (3 * 3 ** (k + 1))
    E3k = (B // 3 - even_u) % 3 ** (k + 1); assert E3k % 3 ** k == 0
    return S3k // 3 ** k % 3, E3k // 3 ** k % 3, w

def interp_F3(k):
    """full tensor interpolation of d_k over {0,1} x F_3^k ; returns coefficient array (mod 3)"""
    mod = 3 ** (k + 1)
    vals = np.zeros((2,) + (3,) * k, dtype=np.int64)
    for idx in itertools.product(*(range(s) for s in vals.shape)):
        n = idx[0] + 2 * sum(idx[1 + j] * 3 ** j for j in range(k))
        vals[idx] = (pow(2, n, mod) // 3 ** k) % 3
    M2 = np.array([[1, 0], [-1, 1]])                       # coef0 = f(0), coef1 = f(1) - f(0)
    M3 = np.array([[1 - c * c for c in range(3)], [2 * c for c in range(3)], [-1] * 3])
    C = vals
    for ax, Mx in enumerate([M2] + [M3] * k):
        C = np.moveaxis(np.tensordot(Mx, C, axes=([1], [ax])), 0, ax) % 3
    return C

def interp_F5(k):
    mod = 5 ** (k + 1)
    vals = np.zeros((4,) + (5,) * k, dtype=np.int64)
    for idx in itertools.product(*(range(s) for s in vals.shape)):
        n = idx[0] + 4 * sum(idx[1 + j] * 5 ** j for j in range(k))
        vals[idx] = (pow(2, n, mod) // 5 ** k) % 5
    # point-interpolation matrices mod 5: rows = coefficients of x^0..x^(m-1)
    def lag(points):
        m = len(points); Mx = np.zeros((m, m), dtype=np.int64)
        for ci, c in enumerate(points):
            poly = [1]; den = 1
            for c2 in points:
                if c2 == c: continue
                poly = [(a - c2 * b) % 5 for a, b in zip([0] + poly, poly + [0])]
                den = den * (c - c2) % 5
            inv = pow(den, -1, 5)
            for j in range(m): Mx[j, ci] = poly[j] * inv % 5
        return Mx
    C = vals
    for ax, Mx in enumerate([lag([0, 1, 2, 3])] + [lag([0, 1, 2, 3, 4])] * k):
        C = np.moveaxis(np.tensordot(Mx, C, axes=([1], [ax])), 0, ax) % 5
    return C

def degree_info(C, top_shape):
    """total degree, list of top monomials with coefficients"""
    nz = np.argwhere(np.asarray(C) % top_shape != 0)
    if len(nz) == 0: return -1, []          # the zero polynomial
    degs = nz.sum(axis=1); D = degs.max()
    tops = [(tuple(int(v) for v in r), int(C[tuple(r)])) for r in nz[degs == D]]
    return int(D), tops

def direct_F5(k):
    """leading coefficient of r0^3 a_0^4..a_{k-2}^4 via weights: sum_{r0} lw(r0) * (-1)^(k-1) sum_a d"""
    lw = {0: 4, 1: 3, 2: 2, 3: 1}     # 1/prod_{c' != c}(c - c') mod 5 on {0,1,2,3}
    N = 5 ** (k - 1); mod = 5 ** (k + 1); x = 1; tot = 0; even = 0
    for n in range(4 * N):
        d = (x // 5 ** k) % 5
        tot += lw[n % 4] * d
        if n % 4 == 0: even += d
        x = (x * 2) % mod
    s = (-1) ** (k - 1)
    return s * tot % 5, s * even % 5     # top coef of r0^3 a^4..., coef of a^4... on r0 = 0 slice

def closed_F5(k):
    """same, from the exact congruence: 5^k sum w(n) d_n = sum w(n) 2^n - sum w(n) u_n (mod 5^(k+1))"""
    lw = [4, 3, 2, 1]; N = 5 ** (k - 1); Mod = 5 ** (k + 1)
    # sum_{n<4N} w(n mod 4) 2^n = (sum_c w_c 2^c) * (16^N - 1)/15 ; compute mod 5^(k+1) via mod 15*5^(k+1)
    G = (pow(16, N, 15 * Mod) - 1) % (15 * Mod); assert G % 15 == 0; G //= 15
    A = sum(lw[c] * 2 ** c for c in range(4)) * G
    # sum of u in (0,5^k) with u = r mod 5: 5 N(N-1)/2 + r N ; 2^(c + 4m) mod 5 = 2^c mod 5 covers that class once
    B = sum(lw[c] * (5 * N * (N - 1) // 2 + (2 ** c % 5) * N) for c in range(4))
    T = (A - B) % Mod; assert T % 5 ** k == 0
    Ae = G; Be = 5 * N * (N - 1) // 2 + N
    Te = (Ae - Be) % Mod; assert Te % 5 ** k == 0
    s = (-1) ** (k - 1)
    return s * (T // 5 ** k) % 5, s * (Te // 5 ** k) % 5

if __name__ == "__main__":
    out = open(sys.argv[1], "w")
    def w(s): out.write(s); out.flush()
    w("== E2 over F_3: c_k = (-1)^k S_k, c_k^even = (-1)^(k-1) E_k (mod 3)\n")
    t0 = time.time()
    for k in range(1, 14):
        S, E = direct_sums3(k); Sc, Ec, wk = closed_sums3(k)
        ck = (-1) ** k * S % 3; ce = (-1) ** (k - 1) * E % 3
        w(f"k={k:2d}: direct S_k = {S}, E_k = {E} | closed-form S_k = {Sc}, E_k = {Ec}, w_k mod 9 = {wk} | "
          f"c_k = {ck} ({'+1' if ck == 1 else '-1' if ck == 2 else '0'}), c_k^even = {ce}\n")
    w(f"direct sums k = 1..13: {time.time() - t0:.2f} s (largest: 2*3^12 = {2 * 3 ** 12:,} points)\n")
    bad = [k for k in range(2, 401) if closed_sums3(k)[:2] != (1, 1) or closed_sums3(k)[2] != 7]
    w(f"closed form k = 2..400: S_k = E_k = 1 and w_k = 7 mod 9 except at: {bad}\n")
    w("\n== cross-check against full tensor interpolation over {0,1} x F_3^k (variables r0, a_0..a_{k-1})\n")
    for k in range(1, 8):
        C = interp_F3(k)
        D, tops = degree_info(C, 3)
        # g_k: slice a_{k-1} = 0 and degree in a_{k-1}
        lin = all(C[(slice(None),) * k + (2,)].ravel() % 3 == 0)
        dep = sorted(set(int(v) for v in np.argwhere(C % 3 != 0)[:, -1]))
        g = C[(slice(None),) * k + (0,)]
        Dg, topg = degree_info(g, 3)
        ge = g[0]; Dge, tope = degree_info(ge, 3)
        ck = (-1) ** k * direct_sums3(k)[0] % 3; ce = (-1) ** (k - 1) * direct_sums3(k)[1] % 3
        w(f"k={k}: deg d_k = {D}; a_(k-1) degrees present {dep} (linear: {lin}); deg g_k = {Dg}, top monomials {topg} "
          f"(predicted coefficient {ck}); even slice deg {Dge}, tops {tope} (predicted {ce})\n")
    w("\n== the F_5 twin: n = r0 + 4 sum a_j 5^j; top monomial r0^3 a_0^4 .. a_(k-2)^4\n")
    for k in range(1, 9):
        a, b = direct_F5(k); a2, b2 = closed_F5(k)
        w(f"k={k}: direct top coef = {a}, even-slice top coef = {b} | closed form {a2}, {b2}\n")
    uns = lambda k: tuple((-1) ** (k - 1) * v % 5 for v in closed_F5(k))   # strip the sign (-1)^(k-1)
    bad = [k for k in range(2, 301) if uns(k) != uns(2)]
    w(f"unsigned weighted sums (sign (-1)^(k-1) stripped), closed form k = 2..300: constant {uns(2)}; exceptions {bad}\n")
    w("so c_k^(5) = (-1)^(k-1) * " + str(uns(2)[0]) + " and c_k^(5,even) = (-1)^(k-1) * " + str(uns(2)[1]) + " (mod 5) for every k >= 2\n")
    for k in range(1, 5):
        C = interp_F5(k)
        g = C[(slice(None),) * k + (0,)]
        Dg, topg = degree_info(g, 5)
        lin = sorted(set(int(v) for v in np.argwhere(C % 5 != 0)[:, -1]))
        ge = g[0]
        Dge, tope = degree_info(ge, 5)
        w(f"k={k}: top digit a_(k-1) degrees present {lin}; deg g_k = {Dg} (max {3 + 4 * (k - 1)}), tops {topg}; even slice deg {Dge}, tops {tope}\n")
