"""Build 284 common tools: digits, exact linear complexity (Q, F_p), Hankel rank,
subword complexity, LZ76, the {2,3} two-power equation sieve, prime harvest.
All arithmetic exact (Python ints / Fraction / F_p)."""
import math, sys, os, random
from fractions import Fraction

OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def dump(path):
    with open(path, 'w') as f: f.write('\n'.join(OUT) + '\n')
    OUT.clear()

def digits(x, b):
    """LSB-first base-b digits of x >= 0 (empty for 0)."""
    if x == 0: return []
    # fast path via str for b in (2,3,..) on big ints: use divmod by b^k blocks
    out = []
    if x.bit_length() > 2000:
        k = 64; bk = b ** k
        blocks = []
        while x:
            x, r = divmod(x, bk); blocks.append(r)
        for i, r in enumerate(blocks):
            ds = []
            for _ in range(k):
                r, d = divmod(r, b); ds.append(d)
            out.extend(ds)
        while out and out[-1] == 0: out.pop()
        return out
    while x:
        x, d = divmod(x, b); out.append(d)
    return out

def trits(x): return digits(x, 3)
def in_C3(x): return all(d < 2 for d in trits(x))
def val(ds, b): return sum(d * b ** j for j, d in enumerate(ds))
def v(p, x):
    if x == 0: return 10 ** 9
    c = 0
    while x % p == 0: x //= p; c += 1
    return c

# ---------------------------------------------------------- linear complexity
def bm_Fp(s, p):
    """Berlekamp-Massey over F_p. Returns (L, C) with C[0]=1, s_j + sum_{i=1}^L C[i] s_{j-i} = 0 (mod p)."""
    s = [x % p for x in s]
    C = [1]; B = [1]; L = 0; m = 1; b = 1
    for n in range(len(s)):
        d = s[n]
        for i in range(1, L + 1):
            if i < len(C): d = (d + C[i] * s[n - i]) % p
        if d == 0:
            m += 1; continue
        coef = d * pow(b, p - 2, p) % p
        T = C[:]
        need = len(B) + m
        if len(C) < need: C = C + [0] * (need - len(C))
        for i, bi in enumerate(B):
            C[i + m] = (C[i + m] - coef * bi) % p
        if 2 * L <= n:
            L = n + 1 - L; B = T; b = d; m = 1
        else:
            m += 1
    C = C[:L + 1] + [0] * max(0, L + 1 - len(C))
    return L, C

def bm_Q(s):
    """Exact Berlekamp-Massey over Q, fraction-free (integer polynomials, content-reduced).
    Returns (L, C) integer list, C[0] != 0, sum_{i=0}^L C[i] s_{j-i} = 0 for j = L..N-1."""
    C = [1]; B = [1]; L = 0; m = 1; b = 1  # b = discrepancy of B (integer)
    for n in range(len(s)):
        d = 0
        for i in range(0, min(L, len(C) - 1) + 1):
            d += C[i] * s[n - i]
        if d == 0:
            m += 1; continue
        T = C[:]
        need = max(len(C), len(B) + m)
        newC = [b * c for c in C] + [0] * (need - len(C))
        for i, bi in enumerate(B):
            newC[i + m] -= d * bi
        g = 0
        for c in newC: g = math.gcd(g, c)
        if g > 1: newC = [c // g for c in newC]
        C = newC
        if 2 * L <= n:
            # B <- old C, b <- discrepancy of old C measured in old C's scaling
            L = n + 1 - L; B = T; b = d; m = 1
        else:
            m += 1
    C = C[:L + 1] + [0] * max(0, L + 1 - len(C))
    return L, C

def check_rec(s, C):
    L = len(C) - 1
    return all(sum(C[i] * s[j - i] for i in range(L + 1)) == 0 for j in range(L, len(s)))

def rank_Fp(M, p):
    M = [[x % p for x in row] for row in M]
    r = 0; rows = len(M); cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [x * inv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]; Mr = M[r]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], Mr)]
        r += 1
        if r == rows: break
    return r

def rank_Q(M):
    """Exact rank over Q by fraction-free (Bareiss) elimination."""
    M = [list(row) for row in M]
    rows = len(M); cols = len(M[0]) if M else 0
    r = 0; prev = 1
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(r + 1, rows):
            M[i] = [(M[r][c] * M[i][k] - M[i][c] * M[r][k]) // prev for k in range(cols)]
        prev = M[r][c]; r += 1
        if r == rows: break
    return r

def hankel(s):
    h = (len(s) - 1) // 2
    return [[s[u + w] for w in range(h + 1)] for u in range(h + 1)]

BIGP = (1 << 61) - 1
def hankel_rank_Q(s):
    """Exact: rank over F_BIGP is a lower bound for rank over Q; if it is full, done; else Bareiss."""
    H = hankel(s)
    r = rank_Fp(H, BIGP)
    if r == len(H): return r, 'full (F_p lower bound = size)'
    return rank_Q(H), 'Bareiss'

def subword(s, k):
    return len({tuple(s[i:i + k]) for i in range(len(s) - k + 1)})

def lz76(s):
    """Lempel-Ziv 1976 phrase count (Kaspar-Schuster style exhaustive parsing)."""
    s = ''.join(map(str, s)); n = len(s)
    if n <= 1: return n
    c = 1; i = 0; k = 1; l = 1; kmax = 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n:
                c += 1; break
        else:
            kmax = max(k, kmax); i += 1
            if i == l:
                c += 1; l += kmax
                if l + 1 > n: break
                i = 0; k = 1; kmax = 1
            else:
                k = 1
    return c

# ---------------------------------------------------------- primes / orders
def primes_upto(N):
    import numpy as np
    s = np.ones(N + 1, dtype=bool); s[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]

def smooth23(x):
    a = 1
    while x % 2 == 0: x //= 2; a *= 2
    while x % 3 == 0: x //= 3; a *= 3
    return a

def order_in(g, l, s):
    """order of g mod l given g^s = 1 and s {2,3}-smooth."""
    o = s
    for q in (2, 3):
        while o % q == 0 and pow(g, o // q, l) == 1: o //= q
    return o

def harvest(N):
    """primes l <= N (l > 3) with ord_l(2) and ord_l(3) both {2,3}-smooth."""
    out = {}
    for l in primes_upto(N):
        if l <= 3: continue
        s = smooth23(l - 1)
        if pow(2, s, l) == 1 and pow(3, s, l) == 1:
            out[l] = (order_in(2, l, s), order_in(3, l, s))
    return out

# ---------------------------------------------------------- the two-power equation
def two_adic_classes(E, F, J):
    """m mod 2^(J-2) with E*3^m = -F (mod 2^J). Exact, vectorised. J>=3."""
    import numpy as np
    mod = 1 << J; per = 1 << (J - 2)
    # 3^m mod 2^J for m in range(per), built by doubling (int64 safe for J <= 31)
    assert J <= 31
    pw = np.empty(per, dtype=np.int64); pw[0] = 1
    k = 1
    while k < per:
        step = pow(3, k, mod)
        pw[k:2 * k] = (pw[:k] * step) % mod; k *= 2
    lhs = (pw * (E % mod)) % mod
    return [int(x) for x in np.nonzero(lhs == (-F) % mod)[0]]

def three_adic_classes(c1, F, K):
    """n mod 2*3^(K-1) with c1*2^n = F (mod 3^K). K <= 19."""
    import numpy as np
    mod = 3 ** K; per = 2 * 3 ** (K - 1)
    assert mod < 2 ** 31
    pw = np.empty(per, dtype=np.int64); pw[0] = 1
    k = 1
    while k < per:
        kk = min(k, per - k)
        step = pow(2, k, mod)
        pw[k:k + kk] = (pw[:kk] * step) % mod; k += kk
    lhs = (pw * (c1 % mod)) % mod
    return [int(x) for x in np.nonzero(lhs == F % mod)[0]]

def small_solutions(c1, E, F, Nmax, Mmax):
    """All (n, m) with n <= Nmax or m <= Mmax solving c1*2^n - E*3^m = F, n,m >= 0 (exact)."""
    sols = set()
    for m in range(Mmax + 1):
        t = F + E * 3 ** m
        if t > 0 and t % c1 == 0:
            q = t // c1
            if q & (q - 1) == 0: sols.add((q.bit_length() - 1, m))
    for n in range(Nmax + 1):
        t = c1 * 2 ** n - F
        if t > 0 and E > 0 and t % E == 0:
            q = t // E; mm = 0
            while q % 3 == 0: q //= 3; mm += 1
            if q == 1: sols.add((n, mm))
    return sorted(sols)

def lcm(a, b): return a // math.gcd(a, b) * b

def sieve_two_power(c1, E, F, pool, J=12, K=8, x=6, y=3, Jmax=26, Kmax=14, xmax=8, ymax=6, maxiter=40):
    """Prove: no solution of c1*2^n - E*3^m = F with n >= J and m >= K (final J, K returned).
    Candidates: n mod N = lcm(2*3^(K-1), 2^x), m mod M = lcm(2^(J-2), 3^y);
    filtered by every pool prime l with ord_l(2) | N and ord_l(3) | M (l not dividing c1*E).
    Escalates J, K, x, y until no candidate pair survives. Returns dict certificate or None."""
    for it in range(maxiter):
        R2 = two_adic_classes(E, F, J)
        if not R2:
            return dict(J=J, K=K, kind='2-adic', N=1, M=1 << (J - 2), primes=[], survivors=0)
        R3 = three_adic_classes(c1, F, K)
        if not R3:
            return dict(J=J, K=K, kind='3-adic', N=2 * 3 ** (K - 1), M=1, primes=[], survivors=0)
        N = lcm(2 * 3 ** (K - 1), 1 << x); M = lcm(1 << (J - 2), 3 ** y)
        per3 = 2 * 3 ** (K - 1); per2 = 1 << (J - 2)
        ns = [r + per3 * t for r in R3 for t in range(N // per3)]
        ms = [r + per2 * t for r in R2 for t in range(M // per2)]
        use = [l for l, (o2, o3) in pool.items() if N % o2 == 0 and M % o3 == 0 and (c1 * E) % l != 0]
        use.sort()
        alive = [(a, b) for a in ns for b in ms]
        used = []
        for l in use:
            o2, o3 = pool[l]
            Fl = F % l; c1l = c1 % l; El = E % l
            before = len(alive)
            alive = [(a, b) for (a, b) in alive if (c1l * pow(2, a % o2, l) - El * pow(3, b % o3, l) - Fl) % l == 0]
            if len(alive) < before: used.append(l)
            if not alive: break
        if not alive:
            return dict(J=J, K=K, kind='sieve', N=N, M=M, x=x, y=y, primes=used, survivors=0,
                        cands=len(ns) * len(ms))
        # escalate whichever is cheapest
        if it % 4 == 0 and J < Jmax: J += 2
        elif it % 4 == 1 and K < Kmax: K += 1
        elif it % 4 == 2 and x < xmax: x += 1
        elif y < ymax: y += 1
        elif J < Jmax: J += 2
        elif K < Kmax: K += 1
        else: return None
    return None

def verify_cert(c1, E, F, cert, pool):
    """Independent recheck of a sieve certificate by brute enumeration of (n mod N, m mod M)
    restricted only by the listed primes and the p-adic conditions (no early stop)."""
    J, K = cert['J'], cert['K']
    if cert['kind'] == '2-adic':
        mod = 1 << J
        return all((E * pow(3, m, mod) + F) % mod != 0 for m in range(1 << (J - 2)))
    if cert['kind'] == '3-adic':
        mod = 3 ** K
        return all((c1 * pow(2, n, mod) - F) % mod != 0 for n in range(2 * 3 ** (K - 1)))
    N, M = cert['N'], cert['M']
    m2 = 1 << J; m3 = 3 ** K
    R3 = [n for n in range(2 * 3 ** (K - 1)) if (c1 * pow(2, n, m3) - F) % m3 == 0]
    R2 = [m for m in range(1 << (J - 2)) if (E * pow(3, m, m2) + F) % m2 == 0]
    per3 = 2 * 3 ** (K - 1); per2 = 1 << (J - 2)
    for a0 in R3:
        for t in range(N // per3):
            a = a0 + per3 * t
            for b0 in R2:
                for u in range(M // per2):
                    b = b0 + per2 * u
                    ok = True
                    for l in cert['primes']:
                        o2, o3 = pool[l]
                        assert N % o2 == 0 and M % o3 == 0
                        if (c1 * pow(2, a, l) - E * pow(3, b, l) - F) % l != 0: ok = False; break
                    if ok: return False
    return True
