"""e1_commutator410.py (Build 410), E1: words, commutators, adjoint defect, carry derivation, doubling commutator.
All exact integers / Fractions. usage: e1_commutator410.py"""
from fractions import Fraction
import itertools
def s2(x): return bin(x).count('1')
def mk(mod, res, a, b, c, lo=1):
    def f(n):
        if n % mod != res: return None
        v = a * n + b
        if v % c: return None
        v //= c
        return v if (lo is None or v >= lo) else None
    f.mod, f.res = mod, res
    return f
Ym, Yp = mk(8, 3, 9, 5, 8), mk(8, 7, 9, 9, 8)          # y-chart
Zm, Zp = mk(8, 2, 9, -2, 8, 8), mk(8, 6, 9, 2, 8, 8)   # z-chart
Pm, Pp = mk(8, 3, 9, 5, 8), mk(8, 7, 9, -7, 8)         # B32P
TW = [mk(8, (-d) % 8, 9, d, 8) for d in range(-3, 5)]
RL = [mk(4, 3, 3, 1, 2), mk(4, 1, 3, -1, 2)]
CE = [mk(2, 0, 3, 0, 2), mk(2, 1, 3, 1, 2)]
def step(Ls, n):
    for L in Ls:
        v = L(n)
        if v is not None: return v
    return None
print('E1.1 truncated word rank: rank(m, N) = number of length-m words W of the y-chart relay with P_N W P_N != 0')
print('      (= words realised by some n <= N with W n <= N; distinct words have disjoint domains, so rank = that count)')
Ns = [1 << 10, 1 << 12, 1 << 14, 1 << 16]; M = 16
words = {N: [set() for _ in range(M + 1)] for N in Ns}; dom = {N: [set() for _ in range(M + 1)] for N in Ns}
for n0 in range(1, Ns[-1] + 1):
    y = n0
    for m in range(1, M + 1):
        y = step([Ym, Yp], y)
        if y is None: break
        key = n0 % 8 ** m
        for N in Ns:
            if n0 <= N:
                dom[N][m].add(key)
                if y <= N: words[N][m].add(key)
print('  m  ' + ''.join(f'  N=2^{N.bit_length() - 1}: rank / words alive' for N in Ns))
for m in range(1, M + 1):
    print(f'  {m:2d} ' + ''.join(f'  {len(words[N][m]):>10d} / {len(dom[N][m]):<14d}' for N in Ns))
# disjoint domains of distinct words: the 2^m classes mod 8^m are distinct (m <= 10), and orbits strictly increase
ok = True
for m in range(1, 11):
    cls = set()
    def rec(k, r, R):
        if k == m: cls.add(r); return
        for c in (3, 7):
            j = (c - R) % 8; y = R + 9 ** k * j
            rec(k + 1, r + 8 ** k * j, (9 * y + (5 if c == 3 else 9)) // 8)
    rec(0, 0, 0)
    ok &= len(cls) == 2 ** m
inc = all(step([Ym, Yp], y) is None or step([Ym, Yp], y) > y for y in range(1, 1 << 16))
print(f'  distinct words of length m <= 10 have distinct (hence disjoint) domain classes mod 8^m: {ok}; every live step increases y on [1, 2^16): {inc}')
print('\nE1.2 the cross-commutator [L-, L+] = L- L+ - L+ L-')
for chart, (A, B) in (('y-chart', (Ym, Yp)), ('z-chart', (Zm, Zp)), ('B32P', (Pm, Pp))):
    ab = sorted({n % 64 for n in range(8, 8 + 64 * 40) if B(n) is not None and A(B(n)) is not None})
    ba = sorted({n % 64 for n in range(8, 8 + 64 * 40) if A(n) is not None and B(A(n)) is not None})
    both = sum(1 for n in range(1, 1 << 16) if (B(n) is not None and A(B(n)) is not None) and (A(n) is not None and B(A(n)) is not None))
    sup = sum(1 for n in range(1, 1 << 16) if (B(n) is not None and A(B(n)) is not None) or (A(n) is not None and B(A(n)) is not None))
    print(f'  {chart}: L- L+ lives on n = {ab} mod 64, L+ L- on {ba} mod 64; support density {Fraction(sup, (1 << 16) - 1)} '
          f'({sup / ((1 << 16) - 1):.5f}); n in [1, 2^16) where both products are nonzero: {both}')
print('\nE1.3 orthogonality and the adjoint defect [L*, L] = P_dom - P_ran (densities exact on a full period)')
def dens(Ls, period, lo, span):
    D = sum(1 for n in range(lo, lo + period) if step(Ls, n) is not None)
    imgs = {step(Ls, n) for n in range(lo, lo + span) if step(Ls, n) is not None}
    v0 = span // 2; R = sum(1 for v in range(v0, v0 + 9 * period) if v in imgs)
    return Fraction(D, period), Fraction(R, 9 * period)
for name, Ls, per, lo in (('B32 relay y', [Ym, Yp], 72, 1), ('B32 relay z', [Zm, Zp], 72, 8), ('C4 B32P', [Pm, Pp], 72, 1),
                          ('C2 TWIN98', TW, 72, 4)):
    d, r = dens(Ls, per, lo, 72 * 400)
    print(f'  {name:12s}: domain density {d}, range density {r}; L_a L_b* = 0 and L_a* L_b = 0 for a != b (disjoint domains and ranges, P0.1)')
d = Fraction(sum(1 for n in range(3, 3 + 12) if step(RL, n) is not None), 12)
imgs = {step(RL, n) for n in range(3, 6000) if step(RL, n) is not None}; r = Fraction(sum(1 for v in range(3000, 3012) if v in imgs), 12)
print(f'  C2 3/2 relay: domain density {d}, range density {r}')
d = 1; imgs = {step(CE, n) for n in range(1, 6000)}; r = Fraction(sum(1 for v in range(3000, 3012) if v in imgs), 12)
print(f'  3/2 ceiling ring: domain density {d}, range density {r}')
print('\nE1.4 the carry derivation delta_e = L_e S2op - S2op L_e, i.e. delta_e |n> = (S2(n) - S2(L_e n)) |L_e n>;')
print('      the table gives the carry created per step, dS2 = S2(L_e n) - S2(n), over every n in the letter\'s domain in [1, 2^20]')
for name, L in (('y L-', Ym), ('y L+', Yp), ('z L-', Zm), ('z L+', Zp), ('B32P L+', Pp), ('C1 M2', mk(1, 0, 4, 0, 2))):
    tot = 0; cnt = 0; lo = 99; hi = -99; hist = {}
    for n in range(1, 1 << 20):
        v = L(n)
        if v is None: continue
        dd = s2(v) - s2(n); tot += dd; cnt += 1; lo = min(lo, dd); hi = max(hi, dd); hist[dd] = hist.get(dd, 0) + 1
    print(f'  {name:8s}: {cnt} states, mean dS2 = {Fraction(tot, cnt)} = {tot / cnt:+.4f}, min {lo:+d}, max {hi:+d}; '
          + ' '.join(f'{k:+d}:{hist[k]}' for k in sorted(hist) if hist[k] * 200 > cnt))
print('\nE1.5 the doubling commutator [L_e, B2] = L_e B2 - B2 L_e (B2|n> = |2n>)')
for name, L in (('y L-', Ym), ('y L+', Yp), ('z L-', Zm), ('z L+', Zp), ('C1 M2', mk(1, 0, 4, 0, 2))):
    a = sorted({n % 16 for n in range(8, 8 + 16 * 50) if L(2 * n) is not None})
    b = sorted({n % 16 for n in range(8, 8 + 16 * 50) if L(n) is not None})
    canc = sum(1 for n in range(8, 1 << 16) if L(2 * n) is not None and L(n) is not None and L(2 * n) == 2 * L(n))
    print(f'  {name:6s}: L B2 lives on n = {a or "nothing"} mod 16, B2 L on {b} mod 16; n in [8, 2^16) where they cancel: {canc}')
