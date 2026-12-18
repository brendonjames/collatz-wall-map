"""P0 for birthsieve437: the top-coefficient freeze for every odd prime p with 2 a primitive root mod p^2.
Setup (385 for p = 3, 5): n = r0 + (p-1) sum_{j<k} a_j p^j, r0 in {0..p-2}, a_j in F_p; d_k(n) = base-p digit k of 2^n.
The top monomial r0^(p-2) a_0^(p-1) .. a_(k-2)^(p-1) of g_k = d_k|_{a_(k-1) = 0} has coefficient
   c_k = (-1)^k * S_k,   S_k = sum_{n < (p-1) p^(k-1)} psi(n) d_k(2^n)  (mod p),   psi(n) = (n mod (p-1)) + 1,
because the leading coefficient of p-1 point values on {0..p-2} is -sum (c+1) f(c), and the a^(p-1) coefficient is -sum_a.
Closed form (proved in build437.md): with w_k = (2^((p-1) p^(k-1)) - 1)/p^k, A = (p-2) 2^(p-1) + 1, B = sum_r (r+1)(2^r mod p),
   p S_k = A w_k / w_1 - B  (mod p^2),   and  w_k = w_2 (mod p^2) for every k >= 2   (the freeze),
so S_k = (A w_p / w_1 - B)/p mod p is one constant for all k >= 2 (w_p := w_2 mod p^2).
Even slice (r0 = 0): coefficient of a_0^(p-1)..a_(k-2)^(p-1) is (-1)^(k-1) E_k, E_k = sum_{n = 0 mod p-1} d_k(2^n),
   p E_k = w_k / w_1 - 1 + p/2  (mod p^2)  for k >= 2.
Checks: direct sums for small k, the closed form to k = 200, and full tensor interpolation for the smallest boxes.
usage: p0_437.py"""
import sys, itertools
import numpy as np
sys.dont_write_bytecode = True
def is_prim_root_p2(p):
    m = p * p; phi = p * (p - 1); fs = set(); x = phi; q = 2
    while q * q <= x:
        while x % q == 0: fs.add(q); x //= q
        q += 1
    if x > 1: fs.add(x)
    return all(pow(2, phi // f, m) != 1 for f in fs)
def w(p, k):
    return (pow(2, (p - 1) * p ** (k - 1), p ** (k + 2)) - 1) % p ** (k + 2) // p ** k   # mod p^2
def closed(p, k):
    P2 = p * p; w1 = (pow(2, p - 1) - 1) // p; wk = w(p, k) % P2
    A = (p - 2) * 2 ** (p - 1) + 1; B = sum((r + 1) * pow(2, r, p) for r in range(p - 1))
    num = (A * wk * pow(w1, -1, P2) - B) % P2; assert num % p == 0, (p, k)
    numE = (wk * pow(w1, -1, P2) - 1 + p * pow(2, -1, P2)) % P2; assert numE % p == 0, (p, k)
    return num // p % p, numE // p % p, wk
def direct(p, k):
    N = p ** (k - 1); mod = p ** (k + 1); x = 1; S = 0; E = 0
    for n in range((p - 1) * N):
        d = (x // p ** k) % p
        S += ((n % (p - 1)) + 1) * d
        if n % (p - 1) == 0: E += d
        x = x * 2 % mod
    return S % p, E % p
def interp(p, k):
    mod = p ** (k + 1); shape = (p - 1,) + (p,) * (k - 1)        # a_(k-1) = 0 slice
    vals = np.zeros(shape, dtype=np.int64)
    for idx in itertools.product(*(range(s) for s in shape)):
        n = idx[0] + (p - 1) * sum(idx[1 + j] * p ** j for j in range(k - 1))
        vals[idx] = (pow(2, n, mod) // p ** k) % p
    def lag(points):
        m = len(points); M = np.zeros((m, m), dtype=np.int64)
        for ci, c in enumerate(points):
            poly = [1]; den = 1
            for c2 in points:
                if c2 == c: continue
                poly = [(a - c2 * b) % p for a, b in zip([0] + poly, poly + [0])]; den = den * (c - c2) % p
            inv = pow(den, -1, p)
            for j in range(m): M[j, ci] = poly[j] * inv % p
        return M
    C = vals
    for ax, M in enumerate([lag(list(range(p - 1)))] + [lag(list(range(p)))] * (k - 1)):
        C = np.moveaxis(np.tensordot(M, C, axes=([1], [ax])), 0, ax) % p
    nz = np.argwhere(C != 0); degs = nz.sum(axis=1); D = degs.max()
    tops = [(tuple(int(v) for v in r), int(C[tuple(r)])) for r in nz[degs == D]]
    return int(D), tops
primes = [p for p in range(3, 62) if all(p % q for q in range(2, int(p ** .5) + 1)) and is_prim_root_p2(p)]
print(f'odd primes < 62 with 2 a primitive root mod p^2: {primes}')
print(' p   w_1 = (2^(p-1)-1)/p mod p   w_p = w_2 mod p^2   frozen k = 2..200   S_k (k>=2)   c_k = (-1)^k S_k   E_k (even slice)   direct-sum check')
for p in primes:
    w1 = (pow(2, p - 1) - 1) // p
    vals = [closed(p, k) for k in range(2, 201)]
    frozen = all(v[2] == vals[0][2] for v in vals) and all(v[:2] == vals[0][:2] for v in vals)
    S, E, wp = vals[0]
    kmax = {3: 9, 5: 6, 11: 4, 13: 4, 19: 3, 29: 3}.get(p, 3 if p < 40 else 2)
    dchk = all(direct(p, k) == closed(p, k)[:2] for k in range(2, kmax + 1))
    print(f'{p:3d}   {w1 % p:4d}                       {wp:6d}            {str(frozen):5s}           {S:3d}          (-1)^k * {S}          {E:3d}            k = 2..{kmax}: {dchk}')
    c1 = direct(p, 1)
print('k = 1 (no freeze yet): direct S_1, E_1 for each p: ' + ', '.join(f'{p}: {direct(p, 1)}' for p in primes))
print('full tensor interpolation (top monomial and its coefficient; predicted r0^(p-2) prod a^(p-1) with coefficient (-1)^k S):')
for p, k in ((3, 4), (5, 3), (11, 2), (11, 3), (13, 2), (13, 3), (19, 2), (29, 2)):
    D, tops = interp(p, k); S = closed(p, k)[0] if k >= 2 else None
    pred_mono = (p - 2,) + (p - 1,) * (k - 1); pred = ((-1) ** k * S) % p
    ok = len(tops) == 1 and tops[0][0] == pred_mono and tops[0][1] == pred
    print(f'   p = {p:2d}, k = {k}: degree {D} (max {(p-2)+(p-1)*(k-1)}), top monomials {tops}  predicted coefficient {pred}: {ok}')
