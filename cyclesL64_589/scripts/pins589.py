"""Build 589: copied verbatim from stripswap535/scripts/pins535.py (read-only).
Build 535 P0/E1: the double valuation pin on the close swap-gap strip.
A strip hit on slice (L, U), D = 2^L - m^U, is m^a + s 2^b = k D (s = +-1, 1 <= a <= U-1, 1 <= b <= L-2).  Rewritten:
    m^a (1 + k m^(U-a)) = 2^b (k 2^(L-b) - s).
Pins (PROVED in build535.md): k odd, v_2(1 + k m^(U-a)) = b, v_m(k 2^(L-b) - s) = a.
Modes:
  brute  LMAX OUT      : every slice (L, U) with L <= LMAX (all U with 2 <= U, |D| > 0, not only floor/ceil) brute-forced over
                         (a, b, s); every hit's k and both pins checked; |k| = 1 hits listed.
  lte    NMAX OUT      : the valuation formulas used for |k| = 1, checked for n <= NMAX.
  unit   LMAX OUT      : |k| = 1 exclusion: |D| > mL + 8U on every floor/ceil slice 9 <= L <= LMAX (exact),
                         then interval arithmetic for LMAX < L <= LBIG.
  sweep  m LMAX OUT    : the close strip by k: for each odd k, |k| <= K = (m^(U-1) + 2^(L-2)) / |D|, solve m^a + s 2^b = k D
                         exactly in O(1) big-integer steps (dominant term or a near-miss table).
usage: python3 -I -B pins535.py MODE ..."""
import sys, math, time
import gmpy2
from gmpy2 import mpz
def v(p, x):
    x = abs(int(x)); c = 0
    if x == 0: return 10 ** 9
    while x % p == 0: x //= p; c += 1
    return c
def slices(m, L):
    lg = math.log2(m)
    return sorted({math.floor(L / lg), math.ceil(L / lg)})
# ---------------------------------------------------------------- brute
def brute(LMAX, out):
    lines = []; tot = 0; unit = []
    for m in (3, 5, 7):
        for L in range(3, LMAX + 1):
            for U in range(2, int(L / math.log2(m)) + 3):
                D = (1 << L) - m ** U
                if D == 0: continue
                for a in range(1, U):
                    for b in range(1, L - 1):
                        for s in (1, -1):
                            x = m ** a + s * (1 << b)
                            if x % D: continue
                            k = x // D; tot += 1
                            assert k % 2 == 1, (m, L, U, a, b, s, k)
                            assert m ** a * (1 + k * m ** (U - a)) == (1 << b) * (k * (1 << (L - b)) - s)
                            assert v(2, 1 + k * m ** (U - a)) == b and v(m, k * (1 << (L - b)) - s) == a
                            if abs(k) == 1: unit.append((m, L, U, a, s, b, k, U in slices(m, L)))
    lines.append(f'every slice L <= {LMAX}, m = 3, 5, 7, all U up to L/log2(m) + 2: {tot} strip-type hits; every one has k odd and both pins exact')
    lines.append(f'|k| = 1 hits: {len(unit)}; largest L among them: {max(u[1] for u in unit)}')
    lines.append(f'|k| = 1 hits on floor/ceil slices: ' + ' '.join(f'(m={u[0]},L={u[1]},U={u[2]}: {u[0]}^{u[3]}{"+" if u[4] > 0 else "-"}2^{u[5]}={u[6]:+d}D)' for u in unit if u[7]))
    lines.append(f'|k| = 1 hits on floor/ceil slices with L >= 9: {sum(1 for u in unit if u[7] and u[1] >= 9)}')
    open(out, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
# ---------------------------------------------------------------- lte
def b_bound(m, n):   # max over sign of v_2(m^n -+ 1), the formula
    if n % 2: return max(v(2, m - 1), v(2, m + 1))
    return max(v(2, m * m - 1) + v(2, n) - 1, 1)
def a_bound(m, n):   # max over sign of v_m(2^n -+ 1), the formula
    o = {3: 2, 5: 4, 7: 3}[m]
    r = 0
    if n % o == 0: r = max(r, 1 + v(m, n))
    if m == 3 and n % 2 == 1: r = max(r, 1 + v(3, n))
    if m == 5 and n % 4 == 2: r = max(r, 1 + v(5, n))
    return r
def lte(NMAX, out):
    bad = 0
    for m in (3, 5, 7):
        for n in range(1, NMAX + 1):
            if max(v(2, m ** n - 1), v(2, m ** n + 1)) != b_bound(m, n): bad += 1
            if max(v(m, 2 ** n - 1), v(m, 2 ** n + 1)) != a_bound(m, n): bad += 1
    lines = [f'valuation formulas for v_2(m^n -+ 1) and v_m(2^n -+ 1), m = 3, 5, 7, 1 <= n <= {NMAX}: mismatches {bad}',
             'consequences: 2^b <= 2^(v_2(m^2-1)-1) * U <= 8U and m^a <= m * L for every |k| = 1 hit']
    open(out, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
# ---------------------------------------------------------------- unit
def unit(LMAX, LBIG, out):
    import mpmath
    from mpmath import iv
    lines = []
    for m in (3, 5, 7):
        t0 = time.time(); worst = None; nsl = 0
        for L in range(9, LMAX + 1):
            for U in slices(m, L):
                D = abs((1 << L) - m ** U)
                cap = m * L + 8 * U                                                 # m^a <= m L, 2^b <= 8 U (lte mode)
                assert D > cap, (m, L, U); nsl += 1
                r = math.log2(D) - math.log2(cap)
                if worst is None or r < worst[0]: worst = (r, L, U)
        lines.append(f'm = {m}: exact, {nsl} floor/ceil slices 9 <= L <= {LMAX}: |D| > mL + 8U everywhere; tightest log2(|D|/cap) = {worst[0]:.2f} at (L, U) = ({worst[1]}, {worst[2]})  ({time.time() - t0:.1f} s)')
        # interval part: for LMAX < L <= LBIG, |D| <= B = m L + 8U would force |U log2 m - L| <= 3 B / 2^L
        iv.prec = 256; th = iv.log(iv.mpf(m)) / iv.log(iv.mpf(2)); t0 = time.time(); tight = None
        for L in range(LMAX + 1, LBIG + 1):
            for U in slices(m, L):
                dl = U * th - L
                lo = (min(abs(dl.a), abs(dl.b)) if (dl.a > 0 or dl.b < 0) else 0)
                B = m * L + 8 * U
                need = mpmath.mpf(3 * B) / mpmath.mpf(2) ** L
                assert lo > need, (m, L, U)
                if tight is None or lo < tight[0]: tight = (lo, L, U)
        lines.append(f'm = {m}: interval arithmetic (256-bit), {LMAX} < L <= {LBIG}: |U log2 m - L| > 3(mL + 8U)/2^L on every floor/ceil slice; smallest |U log2 m - L| = {mpmath.nstr(mpmath.mpf(tight[0]), 6)} at (L, U) = ({tight[1]}, {tight[2]})  ({time.time() - t0:.1f} s)')
        print(lines[-2]); print(lines[-1], flush=True)
    open(out, 'w').write('\n'.join(lines) + '\n')
# ---------------------------------------------------------------- sweep
class Solver:
    def __init__(self, m, AMAX, BMAX):
        self.m = m; self.pw = [mpz(1)]
        for a in range(AMAX + 1): self.pw.append(self.pw[-1] * m)
        self.pw = self.pw[:AMAX + 1]
        self.byl = {}
        for a, x in enumerate(self.pw): self.byl.setdefault(x.bit_length(), []).append(a)
        self.idx = {int(x): a for a, x in enumerate(self.pw)}
        # near-miss tables: m^a - 2^(bl-1) -> a  and  2^bl - m^a -> a
        self.nm1 = {}; self.nm2 = {}
        for a, x in enumerate(self.pw):
            if a == 0: continue
            bl = x.bit_length()
            self.nm1.setdefault(int(x - (mpz(1) << (bl - 1))), []).append(a)
            self.nm2.setdefault(int((mpz(1) << bl) - x), []).append(a)
    def pow2(self, x):
        return x > 0 and (x & (x - 1)) == 0
    def solve(self, T, L, U):
        """all (a, s, b) with m^a + s 2^b = T, 1 <= a <= U-1, 1 <= b <= L-2"""
        res = set(); pw = self.pw
        def ok(a, s, b):
            if 1 <= a <= U - 1 and 1 <= b <= L - 2 and pw[a] + s * (mpz(1) << b) == T: res.add((a, s, b))
        if T > 0:
            blT = T.bit_length()
            for bl in (blT - 1, blT, blT + 1):                       # m^a near T: s = +1 (m^a in [T/2, T)) or s = -1 (m^a in (T, 2T])
                for a in self.byl.get(bl, []):
                    x = pw[a]
                    if x < T and self.pow2(T - x): ok(a, 1, (T - x).bit_length() - 1)
                    if x > T and self.pow2(x - T): ok(a, -1, (x - T).bit_length() - 1)
            for b in (blT - 2, blT - 1):                             # s = +1, 2^b in [T/2, T)
                if b >= 1:
                    y = T - (mpz(1) << b)
                    if y > 0 and int(y) in self.idx: ok(self.idx[int(y)], 1, b)
            for a in self.nm1.get(int(T), []):                       # s = -1, 2^b > T: b = bl(m^a) - 1
                ok(a, -1, pw[a].bit_length() - 1)
        elif T < 0:
            A = -T; blA = A.bit_length()                             # 2^b - m^a = A
            for b in (blA, blA + 1):                                 # m^a <= A: 2^b in (A, 2A]
                y = (mpz(1) << b) - A
                if y > 0 and int(y) in self.idx: ok(self.idx[int(y)], -1, b)
            for a in self.nm2.get(int(A), []):                       # m^a > A: 2^b in (m^a, 2 m^a), b = bl(m^a)
                ok(a, -1, pw[a].bit_length())
        return res
def brute_solve(m, T, L, U):
    return {(a, s, b) for a in range(1, U) for b in range(1, L - 1) for s in (1, -1) if m ** a + s * 2 ** b == T}
def sweep(m, LMAX, out, LMIN=9):
    t0 = time.time(); lg = math.log2(m)
    UMAX = math.ceil(LMAX / lg) + 1
    S = Solver(m, UMAX, LMAX)
    # self-test of the solver against brute force on small slices, all k up to K
    for L in range(3, 41):
        for U in slices(m, L):
            D = (1 << L) - m ** U
            if D == 0: continue
            K = (m ** (U - 1) + 2 ** (L - 2)) // abs(D)
            for k in range(-K - 2, K + 3):
                if k == 0: continue
                assert S.solve(mpz(k * D), L, U) == brute_solve(m, k * D, L, U), (L, U, k)
    nsl = 0; strip = 0; ks = 0; hits = []; Kmax = (0, 0, 0); seen = []
    for L in range(LMIN, LMAX + 1):
        for U in slices(m, L):
            D = (mpz(1) << L) - S.pw[U] if U < len(S.pw) else (mpz(1) << L) - mpz(m) ** U
            nsl += 1; aD = abs(D)
            cap = S.pw[U - 1] + (mpz(1) << (L - 2))
            if aD > cap: continue
            strip += 1
            K = int(cap // aD)
            if K > Kmax[0]: Kmax = (K, L, U)
            for k in range(1, K + 1, 2):                            # pin 1: k odd
                for kk in (k, -k):
                    ks += 1
                    for (a, s, b) in S.solve(kk * D, L, U):
                        # pins 2, 3
                        assert v(2, 1 + kk * m ** (U - a)) == b and v(m, kk * 2 ** (L - b) - s) == a
                        hits.append((L, U, a, s, b, kk))
    lines = [f'm = {m}: floor/ceil slices {LMIN} <= L <= {LMAX}: {nsl}; close strip: {strip}; odd k tested: {ks}; '
             f'largest K = {Kmax[0]} at (L, U) = ({Kmax[1]}, {Kmax[2]}); hits: {hits if hits else "none"}  ({time.time() - t0:.1f} s)',
             'solver self-test vs brute force on every floor/ceil slice 3 <= L <= 40, every k with |k| <= K + 2: agree']
    open(out, 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines), flush=True)
    return hits
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'brute': brute(int(sys.argv[2]), sys.argv[3])
    elif mode == 'lte': lte(int(sys.argv[2]), sys.argv[3])
    elif mode == 'unit': unit(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif mode == 'sweep':
        LMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 9
        sweep(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], LMIN)
