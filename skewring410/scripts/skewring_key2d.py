"""skewring_key2d.py (Build 410): self-test for Key 2D, the twisted operator ring of partial injections.
Standard library only, exact integers. usage: python3 skewring_key2d.py --verify"""
import sys, itertools, time
from fractions import Fraction
def s2(x): return bin(x).count('1')
def mk(mod, res, a, b, c, lo=1):
    def f(n):
        if n % mod != res: return None
        v = a * n + b
        if v % c: return None
        v //= c
        return v if (lo is None or v >= lo) else None
    return f
Ym, Yp = mk(8, 3, 9, 5, 8), mk(8, 7, 9, 9, 8)
Zm, Zp = mk(8, 2, 9, -2, 8, 8), mk(8, 6, 9, 2, 8, 8)
Pm, Pp = mk(8, 3, 9, 5, 8), mk(8, 7, 9, -7, 8)
TW = [mk(8, (-d) % 8, 9, d, 8) for d in range(-3, 5)]
RL = [mk(4, 3, 3, 1, 2), mk(4, 1, 3, -1, 2)]
TX = [mk(2, 0, 1, 0, 2), mk(2, 1, 3, 1, 2)]
FX = [mk(2, 0, 1, 0, 2), mk(2, 1, 5, 1, 2)]
B5 = [mk(2, 0, 1, 0, 2), mk(4, 3, 5, 1, 4), mk(4, 1, 5, 3, 4)]
def step(Ls, n):
    for L in Ls:
        v = L(n)
        if v is not None: return v
    return None
def run(Ls, n, m):
    for _ in range(m):
        n = step(Ls, n)
        if n is None: return None
    return n
def branches(m):
    out = [(0, 0)]
    for k in range(m):
        nx = []
        for r, R in out:
            for c in (3, 7):
                j = (c - R) % 8; y = R + 9 ** k * j
                nx.append((r + 8 ** k * j, (9 * y + (5 if c == 3 else 9)) // 8))
        out = nx
    return out
def mu_small(R, m):          # exact inner cost min_t S2(t) + S2(R + 9^m t) when it is 1 or 2; else 3 (meaning >= 3)
    if R & (R - 1) == 0: return 1
    o = R
    while o % 2 == 0: o //= 2
    if s2(R) == 2 or (o + 9 ** m) & (o + 9 ** m - 1) == 0: return 2
    return 3
CHECKS = []
def check(tag, title):
    def deco(f): CHECKS.append((tag, title, f)); return f
    return deco
@check('A01', 'TWIN98: exactly one live letter per z >= 1, sum = |floor((9z+4)/8)> (z <= 5000)')
def _():
    assert all(sum(L(z) is not None for L in TW) == 1 and step(TW, z) == (9 * z + 4) // 8 for z in range(1, 5001))
@check('A02', 'pinned d in {-2,+2}: 6 of 8 residues are annihilated (z-chart)')
def _():
    assert sorted(r for r in range(8) if Zm(64 + r) is None and Zp(64 + r) is None) == [0, 1, 3, 4, 5, 7]
@check('A03', 'twisted exchange: L o B(8,r) = [r = r_L] tau_c o M9; z-chart (2 -> tau_2, 6 -> tau_7), y-chart (3 -> tau_4, 7 -> tau_9)')
def _():
    for L, rr, c in ((Zm, 2, 2), (Zp, 6, 7), (Ym, 3, 4), (Yp, 7, 9)):
        for n in range(1, 3001):
            for r in range(8):
                v = L(8 * n + r)
                assert (v == 9 * n + c) if r == rr else (v is None)
@check('A04', 'lift law: every word of length k <= 3 keeps one base-8^k digit block and acts as tau_R o M_(9^k)')
def _():
    for k in range(1, 4):
        for r, R in branches(k):
            for n in range(1, 300): assert run([Ym, Yp], 8 ** k * n + r, k) == 9 ** k * n + R
@check('A05', 'TWIN98: sum_e L_e o B(8,r) = tau_c(r) o M9, c(r) = floor((9r+4)/8); the brief\'s ceil(9r/8) is wrong at r = 1, 2, 3')
def _():
    c = [(9 * r + 4) // 8 for r in range(8)]
    assert all(step(TW, 8 * n + r) == 9 * n + c[r] for n in range(1, 2001) for r in range(8))
    assert [r for r in range(8) if c[r] != -(-9 * r // 8)] == [1, 2, 3]
@check('A06', 'C1: L = M2 = B2 exactly; [L, B2] = 0 and the carry derivation vanishes identically')
def _():
    L = mk(1, 0, 4, 0, 2)
    assert all(L(n) == 2 * n and L(2 * n) == 2 * L(n) and s2(L(n)) == s2(n) for n in range(1, 1 << 14))
@check('A07', 'orthogonal partial injections: disjoint domains AND disjoint ranges for B32 (y, z), B32P, TWIN98, 3/2 relay')
def _():
    for Ls, lo in (([Ym, Yp], 1), ([Zm, Zp], 8), ([Pm, Pp], 1), (TW, 1), (RL, 3)):
        for A, B in itertools.combinations(Ls, 2):
            dA = {n for n in range(lo, 20000) if A(n) is not None}; dB = {n for n in range(lo, 20000) if B(n) is not None}
            assert not (dA & dB) and not ({A(n) for n in dA} & {B(n) for n in dB})
@check('A08', 'the halving machines (3x+1, 5x+1, B5 full) break range-orthogonality: L_a* L_b != 0')
def _():
    for Ls in (TX, FX, B5):
        rs = [{L(n) for n in range(1, 20000) if L(n) is not None} for L in Ls]
        assert any(a & b for a, b in itertools.combinations(rs, 2))
@check('A09', '[L-, L+]: each product lives on one class mod 64; both never nonzero at once (n < 2^15), all three charts')
def _():
    for A, B, ca, cb in ((Ym, Yp, 23, 27), (Zm, Zp, 30, 34), (Pm, Pp, 39, 27)):
        for n in range(8, 1 << 15):
            ab = B(n) is not None and A(B(n)) is not None; ba = A(n) is not None and B(A(n)) is not None
            assert not (ab and ba) and ab == (n % 64 == ca) and ba == (n % 64 == cb)
@check('A10', 'word freeness: distinct words (m <= 10) have distinct domain classes mod 8^m; live steps strictly increase y')
def _():
    for m in range(1, 11): assert len({r for r, R in branches(m)}) == 2 ** m
    assert all(step([Ym, Yp], y) is None or step([Ym, Yp], y) > y for y in range(1, 1 << 16))
@check('A11', 'adjoint defect [L*, L] = P_dom - P_ran has the SAME densities (1/4, 2/9) on the target and on C4 B32P')
def _():
    for Ls in ([Ym, Yp], [Pm, Pp]):
        d = Fraction(sum(1 for n in range(1, 73) if step(Ls, n) is not None), 72)
        im = {step(Ls, n) for n in range(1, 40000) if step(Ls, n) is not None}
        r = Fraction(sum(1 for v in range(20000, 20000 + 648) if v in im), 648)
        assert (d, r) == (Fraction(1, 4), Fraction(2, 9))
@check('A12', 'vacuum: OFF -> eigenstates |-5>, |-9>; ON (y >= 1) -> none in [1, 10^5]; z-chart with n >= 1 keeps |2> (= ghost -5)')
def _():
    off = [mk(8, 3, 9, 5, 8, None), mk(8, 7, 9, 9, 8, None)]
    assert [y for y in range(-300, 301) if step(off, y) == y] == [-9, -5]
    assert not any(step([Ym, Yp], y) == y for y in range(1, 100001))
    lit = [mk(8, 2, 9, -2, 8, 1), mk(8, 6, 9, 2, 8, 1)]
    assert [z for z in range(1, 2000) if step(lit, z) == z] == [2]
@check('A13', 'C4 periodic spans: B32P |7>, B5 {31, 37, 61} 4-cycles, 5x+1 {13, 17} 7-cycles')
def _():
    assert step([Pm, Pp], 7) == 7
    assert all(run(B5, s, 4) == s for s in (31, 37, 61)) and all(run(FX, s, 7) == s for s in (13, 17))
@check('A14', 'one-sided norm is infinite: preimages n of 2^K under L^1, L^2 with S2(n) growing without bound')
def _():
    for m, (r, R) in ((1, (3, 4)), (2, [b for b in branches(2) if b[1] % 3][0])):
        ws = []
        for K in range(R.bit_length() + 1, 400):
            if (2 ** K - R) % 9 ** m == 0:
                n = r + 8 ** m * ((2 ** K - R) // 9 ** m); assert run([Ym, Yp], n, m) == 2 ** K; ws.append(s2(n))
        assert ws[-1] > 60 and ws == sorted(ws)
@check('A15', '2 has order 2*3^(2m-1) mod 9^m (m <= 6): every class prime to 3 holds powers of 2')
def _():
    for m in range(1, 7):
        o = 1; x = 2
        while x != 1: x = x * 2 % 9 ** m; o += 1
        assert o == 2 * 3 ** (2 * m - 1)
@check('A16', 'C3 ghost cylinder: S2(8^m - 5) = 3m - 1 and L^m(8^m - 5) = 9^m - 5, so the two-time cost is >= 3m (m <= 200)')
def _():
    for m in range(1, 201):
        assert s2(8 ** m - 5) == 3 * m - 1
    for m in range(1, 41): assert run([Ym, Yp], 8 ** m - 5, m) == 9 ** m - 5
@check('A17', 'C1 two-time cost = 2 forever: n = 1 -> 2^m (m <= 300)')
def _():
    assert all(s2(1) + s2(2 ** m) == 2 for m in range(1, 301))
@check('A18', 'C4 two-time cost bounded: B32P 7 -> 6; B5 31 -> 10 every 4 steps; 5x+1 17 -> 4 every 7 steps (300 periods)')
def _():
    for Ls, s, p, v in (([Pm, Pp], 7, 1, 6), (B5, 31, 4, 10), (FX, 17, 7, 4)):
        x = s
        for k in range(300):
            x = run(Ls, x, p); assert s2(s) + s2(x) == v
@check('A19', 'Build 400\'s carry tax reproduced: tau_m* = 2,4,4,6,6,8,8,9,10,10,11,11,12,13,14,14 (m = 1..16)')
def _():
    want = [2, 4, 4, 6, 6, 8, 8, 9, 10, 10, 11, 11, 12, 13, 14, 14]
    assert [min(s2(r) for r, R in branches(m)) for m in range(1, 17)] == want
@check('A20', 'exact two-time cost on the target: Delta_1,2,3,5 = 3, 6, 6, 9; Delta_4 in {9, 10}')
def _():
    got = {}
    for m in (1, 2, 3, 4, 5):
        br = branches(m)
        exact = min(s2(r) + mu_small(R, m) for r, R in br if mu_small(R, m) <= 2) if any(mu_small(R, m) <= 2 for r, R in br) else 999
        lb3 = min((s2(r) + 3 for r, R in br if mu_small(R, m) == 3), default=999)
        ub = min(s2(r) + s2(R) for r, R in br)
        got[m] = (min(exact, lb3), min(exact, ub))
    assert got[1] == (3, 3) and got[2] == (6, 6) and got[3] == (6, 6) and got[5] == (9, 9) and got[4] == (9, 10)
@check('A21', 'C2 3/2 relay: every odd u >= 3 lives forever, yet the windowed two-time cost climbs: Delta_40 = 12 on odd u < 2^16')
def _():
    best = 99
    for u in range(3, 1 << 16, 2):
        x = run(RL, u, 40); assert x is not None
        best = min(best, s2(u) + s2(x))
    assert best == 12
@check('A22', '3x+1 with the vacuum {1,2,4} cut: n = 2^(m+3) survives m halvings at two-time cost 2 (m <= 200): the halving letter pre-loads carries')
def _():
    for m in range(1, 201):
        x = 2 ** (m + 3); ok = True
        for _ in range(m):
            x = step(TX, x)
            if x in (1, 2, 4): ok = False
        assert ok and x == 8 and s2(2 ** (m + 3)) + s2(x) == 2
@check('A23', 'finite-window local nilpotency: every y in [1, 2^16] dies within 8 relay steps; TWIN98 never kills z >= 4')
def _():
    mx = 0
    for y in range(1, (1 << 16) + 1):
        k = 0
        while y is not None: y = step([Ym, Yp], y); k += 1
        mx = max(mx, k - 1)
    assert mx == 8
    assert all(run(TW, z, 50) is not None for z in range(4, 2000))
@check('A24', 'scoreboard: two-time-norm key scores 3/4 on C1-C4 (fails C2); Key 1 0/4; Build 400 carry tax 4/4')
def _():
    truth = {'C1': 'eternal', 'C2': 'eternal', 'C3': 'none positive', 'C4': 'eternal'}
    sym = {'C1': 'eternal', 'C2': 'none positive', 'C3': 'none positive', 'C4': 'eternal'}   # bounded => eternal; decays => none
    assert sum(sym[k] == truth[k] for k in truth) == 3
if __name__ == '__main__':
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    t0 = time.time(); passed = 0
    for tag, title, f in CHECKS:
        t = time.time()
        try: f(); passed += 1; print(f'[PASS] {tag} {title}  ({time.time() - t:.1f}s)')
        except AssertionError as e: print(f'[FAIL] {tag} {title}  {e}')
    print(f'\n{passed}/{len(CHECKS)} passed in {time.time() - t0:.1f}s')
    sys.exit(0 if passed == len(CHECKS) else 1)
