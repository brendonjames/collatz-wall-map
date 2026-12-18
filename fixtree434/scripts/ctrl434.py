"""Lethal controls for fixtree434.
 C1: u128 C tree engine vs exact Python tree engine: Fix(pi_n), n <= 32, m in {3, 7, 11, 15, 19}.
 C2: tree vs brute force: Fix(pi_N) by scanning every x < 2^N directly (no tree), N <= 16; and Fix = 1 + sum O_j.
 C3: block traces by explicit matrices: M = H Q H on N = 8 bits, Tr((M_t)^k) by matrix powers vs the split/double rule, k <= 12;
     and Per_k by iterating the permutation on N = 12 vs the cycle formula.
 C4: the rational lines: -1/(2^(j-1) - 1) and (2^(j-1) - 1)/(2^j - 1) are self-encoding for m = 2^j - 1 (200 bits, exact),
     and the negative control 1/5 is not (m = 3).
usage: ctrl434.py"""
import sys, subprocess
import numpy as np
from fractions import Fraction
sys.dont_write_bytecode = True
ok = True
def Tm(m):
    return lambda y: (m*y + 1) >> 1 if y & 1 else y >> 1
def pyfix(m, N):
    T = Tm(m); lvl = [(0, 0, 0), (1, T(1), 1)]; F = [None, 2]
    for n in range(1, N):
        nxt = []
        for x, Y, U in lvl:
            if Y & 1: continue
            for b in (0, 1): nxt.append((x + (b << n), T(Y + b * m**U), U + b))
        lvl = nxt; F.append(len(lvl))
    return F
subprocess.run(["gcc", "-O2", "-o", "/tmp/fx/ftc", "/mnt/project-files/fixtree434/scripts/fixtree434.c"], check=True)
bad = 0
for m in (3, 7, 11, 15, 19):
    out = subprocess.run(["/tmp/fx/ftc", str(m), "32"], capture_output=True, text=True).stdout.split("\n")
    cf = {int(l.split()[0]): int(l.split()[1]) for l in out if l and l[0].isdigit()}
    pf = pyfix(m, 32); bad += sum(1 for n in range(1, 33) if cf[n] != pf[n]); bad += any("OVERFLOW" in l for l in out)
print(f"C1: C u128 engine vs Python big-int engine, Fix(pi_n) n <= 32, five machines: {bad} mismatches"); ok &= bad == 0
bad = 0
for m in (3, 7, 11, 19, 5):
    pf = pyfix(m, 16)
    for N in (8, 12, 16):
        z = np.arange(1 << N, dtype=np.int64); pi = np.zeros(1 << N, dtype=np.int64)
        for t in range(N):
            d = z & 1; pi += d << t; z = np.where(d == 1, (m * z + 1) >> 1, z >> 1)
        brute = int((pi == np.arange(1 << N)).sum()); bad += brute != pf[N]
    # odd-tree identity
    T = Tm(m); lvl = [(1, T(1), 1)]; O = [0, 1]
    for n in range(1, 16):
        nxt = []
        for x, Y, U in lvl:
            if Y & 1: continue
            for b in (0, 1): nxt.append((x + (b << n), T(Y + b * m**U), U + b))
        lvl = nxt; O.append(len(lvl))
    bad += sum(1 for n in range(1, 17) if pf[n] != 1 + sum(O[1:n + 1]))
print(f"C2: tree vs brute-force chart scan (N = 8, 12, 16) and Fix = 1 + sum O_j (n <= 16), m in 3, 7, 11, 19, 5: {bad} mismatches"); ok &= bad == 0
# C3 explicit matrices
def chart(m, N):
    z = np.arange(1 << N, dtype=np.int64); pi = np.zeros(1 << N, dtype=np.int64)
    for t in range(N):
        d = z & 1; pi += d << t; z = np.where(d == 1, (m * z + 1) >> 1, z >> 1)
    return pi
def per_rule(pi, N, K):
    P = pi.tolist(); cyc = [(0, 1)]; per = [[sum(l for _, l in cyc if k % l == 0) for k in range(1, K + 1)]]
    for n in range(N):
        mask = (1 << (n + 1)) - 1; new = []
        for r, l in cyc:
            y = r
            for _ in range(l): y = P[y] & mask
            new += [(r, l), (r + (1 << n), l)] if y == r else [(r, 2 * l)]
        cyc = new; per.append([sum(l for _, l in cyc if k % l == 0) for k in range(1, K + 1)])
    return per
N = 8; bad = 0; maxerr = 0.0
for m in (3, 7, 5):
    pi = chart(m, N); n = 1 << N
    pc = np.array([bin(i).count("1") for i in range(n)])
    H = (1 - 2 * (pc[(np.arange(n)[:, None] & np.arange(n)[None, :])] & 1)) / np.sqrt(n)
    Q = np.zeros((n, n)); Q[pi, np.arange(n)] = 1.0
    M = H @ Q @ H
    top = np.array([-1] + [i.bit_length() - 1 for i in range(1, n)])
    per = per_rule(pi, N, 12)
    for t in range(N):
        idx = np.nonzero(top == t)[0]; B = M[np.ix_(idx, idx)]; Bk = np.eye(len(idx))
        off = np.abs(M[np.ix_(idx, np.nonzero(top != t)[0])]).max()
        maxerr = max(maxerr, off)
        for k in range(1, 13):
            Bk = Bk @ B; tr = np.trace(Bk); rule = per[t + 1][k - 1] - per[t][k - 1]
            if abs(tr - rule) > 1e-6: bad += 1
print(f"C3a: explicit M = H Q H (N = 8), Tr((M_t)^k) by matrix powers vs rule, t < 8, k <= 12, m in 3, 7, 5: {bad} mismatches; largest off-block entry {maxerr:.1e}"); ok &= bad == 0 and maxerr < 1e-9
bad = 0
for m in (3, 7):
    N = 12; pi = chart(m, N); per = per_rule(pi, N, 12); x = np.arange(1 << N); y = x.copy()
    for k in range(1, 13):
        y = pi[y]; bad += int((y == x).sum()) != per[N][k - 1]
print(f"C3b: Per_k by iterating the permutation (N = 12) vs cycle formula, k <= 12: {bad} mismatches"); ok &= bad == 0
# C4 rational lines
def selfenc(m, c, nb=200):
    r, s = c.numerator, c.denominator; inv = pow(s, -1, 1 << nb); bits = (r * inv) % (1 << nb)
    y = r
    for t in range(nb):
        par = y & 1
        if par != (bits >> t) & 1: return False
        y = (m * y + s) // 2 if par else y // 2
    return True
res = []
for j in (2, 3, 4, 5, 6):
    m = 2**j - 1
    res.append(selfenc(m, Fraction(-1, 2**(j-1) - 1)) and selfenc(m, Fraction(2**(j-1) - 1, 2**j - 1)) and selfenc(m, Fraction(-4, 2**(j-1) - 1)))
neg = selfenc(3, Fraction(1, 5))
print(f"C4: rational lines self-encoding to 200 bits for m = 3, 7, 15, 31, 63: {res}; negative control 1/5 under 3x+1: {neg}"); ok &= all(res) and not neg
print("CONTROLS", "ALL PASS" if ok else "FAILED")
