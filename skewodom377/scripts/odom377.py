#!/usr/bin/env python3
"""Build 377: the +1 skew odometer and the boundary of the half-tube subshift.

Rings (constant slope): digit eps = x mod q, step x' = (p x + e(eps)) / q, with p r + e(r) = 0 mod q.
Variable slope (3x+1): x' = x/2 (even), (3x+1)/2 (odd).

+1 transducer.  For y = x + 1 put k_t = y_t - x_t.  On a constant-slope ring
    out_t = (eps_t + k_t) mod q,    k_{t+1} = (p k_t + e(out_t) - e(eps_t)) / q,
so the residual map after any prefix is eta -> eta (+) T(k_t): the state is the integer k_t.
On 3x+1 the slopes differ by digit, and the residual is affine, y_t = a x_t + b with a = 3^D (D = odd-count lag),
    out = (a eps + b) mod 2 (2-adically), a' = a s(out)/s(eps), b' = (s(out)(b - a eps / s(eps)) + out)/2.

Modes: P0 E1 E2 CTRL.   usage: python3 -I odom377.py MODE OUTFILE
"""
import sys, random
from fractions import Fraction as F

class Ring:
    def __init__(s, name, p, q, e):
        s.name, s.p, s.q, s.e = name, p, q, list(e)
        assert all((p * r + s.e[r]) % q == 0 for r in range(q))
    def step(s, x):
        d = x % s.q
        return d, (s.p * x + s.e[d]) // s.q
    def enc(s, x, N):
        out = []
        for _ in range(N):
            d, x = s.step(x); out.append(d)
        return out
    def plus_k(s, digits, k):
        """apply the carry transducer for (+) T(k) to a digit string; returns output digits and the carry path"""
        out, ks = [], [k]
        for d in digits:
            o = (d + k) % s.q
            num = s.p * k + s.e[o] - s.e[d]
            assert num % s.q == 0
            k = num // s.q
            out.append(o); ks.append(k)
        return out, ks
    def decode(s, digits):
        N, q, p = len(digits), s.q, s.p
        x = 0
        for t in range(N - 1, -1, -1):
            M = q ** (N - t)
            x = ((q * x - s.e[digits[t]]) * pow(p, -1, M)) % M
        return x

R32 = Ring('3/2+', 3, 2, [0, 1])
R54 = Ring('5/4', 5, 4, [0, 3, 2, 1])
R98 = Ring('9/8 relay', 9, 8, [0, 7, 6, 5, 4, 3, 2, 9])
R98c = Ring('9/8 ceiling', 9, 8, [0, 7, 6, 5, 4, 3, 2, 1])
RZ2 = Ring('plain Z_2', 1, 2, [0, -1])          # x' = (x - eps)/2: ordinary binary digits
R42 = Ring('4/2 control', 4, 2, [0, 0])           # commensurable: not a bijection

def enc3x1(x, N, m=3):
    out = []
    for _ in range(N):
        d = x % 2; out.append(d)
        x = (m * x + 1) // 2 if d else x // 2
    return out

def plus1_3x1(digits, m=3):
    """affine-state transducer for x -> x + 1 on the parity chart of x/2, (m x + 1)/2"""
    s = {0: F(1), 1: F(m)}
    a, b = F(1), F(1)
    out, states = [], [(a, b)]
    for d in digits:
        # out = (a*eps + b) mod 2, 2-adically: a and b have odd denominators
        v = a * d + b
        o = (v.numerator * pow(v.denominator, -1, 2)) % 2
        a, b = a * s[o] / s[d], (s[o] * (b - a * d / s[d]) + o) / 2
        out.append(o); states.append((a, b))
    return out, states

def K_sets(R, T, k0=1):
    """reachable carry states from k0 over all input digit strings, depth 0..T"""
    K = {k0}; sizes = [1]; sets = [sorted(K)]
    for _ in range(T):
        nk = set()
        for k in K:
            for d in range(R.q):
                o = (d + k) % R.q
                nk.add((R.p * k + R.e[o] - R.e[d]) // R.q)
        K = nk; sizes.append(len(K)); sets.append(sorted(K))
    return sizes, sets

def K_sets_3x1(T, m=3):
    s = {0: F(1), 1: F(m)}
    K = {(F(1), F(1))}; sizes = [1]
    for _ in range(T):
        nk = set()
        for (a, b) in K:
            for d in (0, 1):
                v = a * d + b
                o = (v.numerator * pow(v.denominator, -1, 2)) % 2
                nk.add((a * s[o] / s[d], (s[o] * (b - a * d / s[d]) + o) / 2))
        K = nk; sizes.append(len(K))
    return sizes, K

def P0(out):
    P = lambda *a: print(*a, file=out)
    random.seed(377)
    P('# P0.1 +1 carry transducer, verified against direct encoding of x+1')
    P('# 50,000 random x with |x| < 10^40 per ring, 128 digits; mismatch counts')
    for R in (R32, R54, R98, R98c, RZ2):
        bad = 0; kmax = 0
        for _ in range(50000):
            x = random.randrange(-10 ** 40, 10 ** 40)
            dx = R.enc(x, 128); dy = R.enc(x + 1, 128)
            o, ks = R.plus_k(dx, 1)
            if o != dy: bad += 1
            # carry identity k_t = y_t - x_t
            kmax = max(kmax, max(abs(k) for k in ks))
        P('%-12s p/q=%d/%d  mismatches %d / 50000   max |k_t| over t<=128: %d' % (R.name, R.p, R.q, bad, kmax))
    bad = 0
    for _ in range(50000):
        x = random.randrange(-10 ** 40, 10 ** 40)
        dx = enc3x1(x, 128); dy = enc3x1(x + 1, 128)
        o, st = plus1_3x1(dx)
        if o != dy: bad += 1
    P('%-12s parity chart  mismatches %d / 50000 (affine-state transducer)' % ('3x+1', bad))
    # also check the state identity y_t = a x_t + b on orbits
    bad = 0
    for _ in range(2000):
        x = random.randrange(-10 ** 30, 10 ** 30)
        xs = [x]; ys = [x + 1]
        for _ in range(60):
            xs.append((3 * xs[-1] + 1) // 2 if xs[-1] % 2 else xs[-1] // 2)
            ys.append((3 * ys[-1] + 1) // 2 if ys[-1] % 2 else ys[-1] // 2)
        o, st = plus1_3x1(enc3x1(x, 60))
        for t in range(61):
            a, b = st[t]
            if a * xs[t] + b != ys[t]: bad += 1; break
    P('3x+1 state identity y_t = 3^D x_t + b on 2,000 orbits x 60 steps: %d failures' % bad)
    P('')
    P('# the 3/2 law in closed form: k_{t+1} = ceil(3k/2) on input 0, floor(3k/2) on input 1 (checked on every k in [-500, 500])')
    bad = 0
    for k in range(-500, 501):
        for d in (0, 1):
            o = (d + k) % 2
            kn = (3 * k + R32.e[o] - R32.e[d]) // 2
            want = -((-3 * k) // 2) if d == 0 else (3 * k) // 2
            if kn != want: bad += 1
    P('mismatches: %d' % bad)
    P('# the general constant-slope law: k_{t+1} = (p k + e(eps+k mod q) - e(eps)) / q; per ring, the offset difference table:')
    for R in (R54, R98):
        rows = []
        for d in range(R.q):
            rows.append('eps=%d: ' % d + ' '.join('%+d' % (R.e[(d + j) % R.q] - R.e[d]) for j in range(R.q)))
        P('%s  (column j = k mod q)' % R.name); [P('   ' + r) for r in rows]
    P('')
    P('# P0.2 reachable carry states from k0 = 1, |K_t| for t = 0..30')
    for R in (R32, R54, R98, R98c, RZ2, R42):
        sizes, sets = K_sets(R, 30)
        last = sets[-1]
        interval = all(s == list(range(s[0], s[-1] + 1)) for s in sets)
        P('%-12s |K_t| = %s' % (R.name, ' '.join(map(str, sizes))))
        P('%-12s K_30 spans [%d, %d]; every K_t an integer interval: %s' % ('', last[0], last[-1], interval))
    # 3/2: K_t = [1, M_t] with M_{t+1} = ceil(3 M_t / 2)
    M = [1]
    for _ in range(30): M.append(-((-3 * M[-1]) // 2))
    s32, sets32 = K_sets(R32, 30)
    P('3/2+: K_t == [1, M_t] with M_0 = 1, M_{t+1} = ceil(3 M_t/2) for every t <= 30: %s' %
      all(sets32[t] == list(range(1, M[t] + 1)) for t in range(31)))
    P('M_t = %s' % ' '.join(map(str, M)))
    sz, K = K_sets_3x1(22)
    P('%-12s |K_t| (affine states (3^D, b)) = %s' % ('3x+1', ' '.join(map(str, sz))))
    Ds = sorted(set(int(round(__import__('math').log(float(a), 3))) for a, b in K))
    P('             lags D present at t = 22: %s' % Ds)
    P('')
    P('# residual-map check: state k acting on input T(0) = 0^inf outputs T(k); distinct k -> distinct outputs (first 64 digits)')
    for R in (R32, R54, R98):
        sizes, sets = K_sets(R, 12)
        ks = sets[-1]
        outs = set(tuple(R.plus_k([0] * 64, k)[0]) for k in ks)
        P('%-12s %d states at t = 12, %d distinct outputs on 0^inf; equal to T(k): %s' %
          (R.name, len(ks), len(outs), all(tuple(R.plus_k([0] * 64, k)[0]) == tuple(R.enc(k, 64)) for k in ks)))
    # 4/2: the residual maps restricted to the image of T collapse
    imgs = set(tuple(R42.enc(x, 12)) for x in range(-2048, 2048))
    P('4/2 control: %d distinct 12-digit strings over 4,096 integers (rank collapse); +1 changes digit 0 only, then k = 2^t is even and flips nothing' % len(imgs))
    o, ks = R42.plus_k([0] * 12, 1)
    P('   carry path from k0 = 1 on 0^12: %s' % ks)

def gstar(N):
    """greedy expansion of 3/2 in base 3/2: digits g_s, remainders r_s (exact), r_0 = 3/2, r_{s+1} = (3/2)(r_s - g_s)"""
    r = F(3, 2); gs = []; rs = [r]
    for _ in range(N):
        g = 1 if r > 1 else 0
        assert r != 1
        gs.append(g); r = F(3, 2) * (r - g); rs.append(r)
        assert 0 <= r <= F(3, 2)
    return gs, rs

def E1(out):
    P = lambda *a: print(*a, file=out)
    N = 4096
    gs, rs = gstar(N)
    P('# E1.1 the boundary tail g*: greedy base-3/2 expansion of 3/2 (r_s = tail sum at s, exact)')
    P('g* first 120 digits: ' + ''.join(map(str, gs[:120])))
    P('denominator of r_s is exactly 2^(s+1) for every s <= %d: %s' % (N, all(rs[s].denominator == 2 ** (s + 1) for s in range(N + 1))))
    P('r_s never equals 1 (so every digit is forced): %s' % all(r != 1 for r in rs))
    P('all tails r_s in [0, 3/2]: %s ; min over s >= 1 of 3/2 - r_s = %.6g ; min r_s = %.6g' %
      (all(0 <= r <= F(3, 2) for r in rs), float(min(F(3, 2) - r for r in rs[1:])), float(min(rs))))
    P('density of 1s in g*: %d / %d = %.5f' %
      (sum(gs), N, sum(gs) / N))
    P('')
    P('# E1.2 the boundary set: words w with w g* in Z-bar (every tail <= 3/2), counted by length')
    # backward states: prepend d to a word whose head tail is r: r' = d + (2/3) r, all old tails unchanged
    states = {F(3, 2): 1}; counts = [1]
    for n in range(1, 41):
        ns = {}
        for r, c in states.items():
            for d in (0, 1):
                r2 = d + F(2, 3) * r
                if r2 <= F(3, 2): ns[r2] = ns.get(r2, 0) + c
        states = ns; counts.append(sum(ns.values()))
    P('number of boundary strings w g* with |w| = n, n = 0..40: ' + ' '.join(map(str, counts)))
    P('ratio counts[n]/counts[n-1] at n = 40: %.6f; counts[n]/(3/2)^n at n = 40: %.6f' % (counts[40] / counts[39], counts[40] / 1.5 ** 40))
    P('every w is forced to end in 0 (the only legal digit before a head tail of 3/2): a final 1 would give tail 1 + 1 = 2 > 3/2')
    P('')
    P('# E1.3 m* = T^{-1}(g*) in Z_2, %d bits' % N)
    m = R32.decode(gs)
    assert R32.enc(m, N) == gs
    bits = bin(m)[2:].zfill(N)[::-1]      # bits[i] = bit i
    P('m* mod 2^%d re-encodes to g* exactly: True' % N)
    P('m* is odd (bit 0 = %s), as the half-integer bridge needs' % bits[0])
    P('popcount of m* mod 2^%d: %d (fraction %.4f)' % (N, bits.count('1'), bits.count('1') / N))
    for n in (64, 256, 1024, 2048, 4096):
        P('   popcount mod 2^%d: %d' % (n, bits[:n].count('1')))
    # longest run of equal top bits
    top = bits[N - 1]; j = N - 1
    while j >= 0 and bits[j] == top: j -= 1
    P('top bit %s; the run of equal bits at the top covers bits %d..%d (length %d)' % (top, j + 1, N - 1, N - 1 - j))
    P('=> if m* were an integer it would have |m*| >= 2^%d: a nonnegative integer below 2^K has bits K.. all 0, a negative one above -2^K has bits K.. all 1' % j)
    # longest constant run anywhere
    best = (0, 0, '');  i = 0
    while i < N:
        k = i
        while k < N and bits[k] == bits[i]: k += 1
        if k - i > best[0]: best = (k - i, i, bits[i])
        i = k
    P('longest constant run of bits anywhere in m* mod 2^%d: %d copies of %s starting at bit %d' % (N, best[0], best[2], best[1]))
    P('m* mod 2^256 = 0x%064x' % (m % 2 ** 256))
    P('')
    P('# E1.4 the bridge, checked: for x = m* mod 2^N (a stand-in integer agreeing with m* on N bits), the real point xi = x + 1/2')
    x = m % (2 ** N)
    xi = F(2 * x + 1, 2); bad = 0; nchk = 1500
    for s in range(nchk):
        v = F(3, 2) ** s * xi
        fr = v - (v.numerator // v.denominator)
        if s >= 1 and not (0 < fr < F(1, 2)): bad += 1; break
        # ceiling-chart offset delta_s = r_s / 3
        if fr != rs[s] / 3 and s >= 1: bad += 1; break
    P('frac((3/2)^s (x + 1/2)) = r_s / 3 in (0, 1/2) for s = 1..%d (the stand-in shares the first %d digits): %s' % (nchk - 1, nchk, bad == 0))

def E2(out):
    P = lambda *a: print(*a, file=out)
    P('# E2.1 abstract prefix counts: words w (length n) extendable into Z (strict, tails < 3/2) and into Z-bar (tails <= 3/2)')
    def counts(nmax, strict):
        st = {F(0): 1}; res = [1]
        for n in range(1, nmax + 1):
            ns = {}
            for r, c in st.items():
                for d in (0, 1):
                    r2 = d + F(2, 3) * r
                    if (r2 < F(3, 2)) if strict else (r2 <= F(3, 2)):
                        ns[r2] = ns.get(r2, 0) + c
            st = ns; res.append(sum(ns.values()))
        return res, st
    cs, sts = counts(26, True); cc, stc = counts(26, False)
    P('strict : ' + ' '.join(map(str, cs)))
    P('closed : ' + ' '.join(map(str, cc)))
    P('identical for n <= 26: %s; a backward state ever equal to 3/2: %s' % (cs == cc, any(r == F(3, 2) for r in stc)))
    P('reason (PROVED): a tail of w0^inf is sum_j w_j (2/3)^j = N/3^L, never 3/2; and w extends into either set iff w0^inf is in it')
    P('')
    P('# E2.2 real-interval half tubes on cells [k0, k0+1), classes k0 mod 2^r: three semantics')
    P('#   open   : frac((3/2)^t xi) in [0, 1/2)        (334 half-open)')
    P('#   closed : frac((3/2)^t xi) in [0, 1/2]        (334 closed, floor rounding)')
    P('#   chart  : delta_t in [0, 1/2] with xi_t = k_t + delta_t, k_{t+1} = ceil(3 k_t/2)  (= Z-bar read through the ceiling chart)')
    def survivors(k0, r, mode):
        # set of xi in [k0, k0+1) surviving t = 0..r; as a list of closed/half-open intervals (lo, hi, lo_in, hi_in)
        lam = F(3, 2)
        if mode == 'chart':
            # interval of delta_0, propagated by delta' = (3 delta - eps)/2 with eps = k_t mod 2
            lo, hi, k = F(0), F(1, 2), k0
            for t in range(r):
                e = k % 2
                lo, hi = max(F(0), (3 * lo - e) / 2), min(F(1, 2), (3 * hi - e) / 2)
                if lo > hi: return False
                k = -((-3 * k) // 2)
            return True
        segs = [(F(k0), F(k0) + F(1, 2), True, mode == 'closed')]
        for t in range(1, r + 1):
            sc = lam ** t; new = []
            for (a, b, ai, bi) in segs:
                A, B = a * sc, b * sc
                n0 = A.numerator // A.denominator
                n1 = B.numerator // B.denominator
                for n in range(n0, n1 + 1):
                    lo, hi = F(n), F(n) + F(1, 2)
                    loi, hii = True, mode == 'closed'
                    # intersect [A,B] (ai,bi) with [lo,hi] (loi,hii)
                    if A > lo: L, Li = A, ai
                    elif A < lo: L, Li = lo, loi
                    else: L, Li = A, ai and loi
                    if B < hi: H, Hi = B, bi
                    elif B > hi: H, Hi = hi, hii
                    else: H, Hi = B, bi and hii
                    if L < H or (L == H and Li and Hi):
                        new.append((L / sc, H / sc, Li, Hi))
            segs = new
            if not segs: return False
        return segs
    rows = []
    for r in range(0, 13):
        so = sc = sch = 0; pts = 0
        for k0 in range(2 ** r):
            k = k0 + 2 ** r   # a representative >= 2^r (class function; avoids the k0 = 0 ghost)
            o = survivors(k, r, 'open'); c = survivors(k, r, 'closed'); h = survivors(k, r, 'chart')
            so += bool(o); sc += bool(c); sch += bool(h)
            if c and not o:
                if all(a == b for (a, b, ai, bi) in c): pts += 1
        rows.append((r, so, sc, sch, pts))
        P('r=%2d  open %6d   closed %6d   chart %6d   closed-only classes whose survivors are single points: %d of %d' %
          (r, so, sc, sch, pts, sc - so))
    P('')
    P('# E2.3 where the point branches come from: an exact integer at an odd k (delta = 0, eps = 1)')
    P('xi_t = k (odd)  ->  (3/2) k = (k_{t+1} - 1) + 1/2 with k_{t+1} = ceil(3k/2): floor rounding keeps it (frac 1/2), the ceiling chart reads delta = -1/2 and kills it')
    ex = []
    for k in (1, 3, 5, 7, 9, 11):
        v = F(3, 2) * k; ex.append('%d -> %s (floor %d, ceil-chart k %d)' % (k, v, v.numerator // v.denominator, -((-3 * k) // 2)))
    P('; '.join(ex))

def CTRL(out):
    P = lambda *a: print(*a, file=out)
    P('# CTRL: negative and positive integer sweeps in the ceiling chart (survival of the abstract Z-bar condition)')
    def death(x0, cap):
        # interval of delta_0 in [0, 1/2], numerators over 2^t: delta = A / 2^(t+1)
        A, B, k = 0, 1, x0          # delta in [A/2, B/2] at t = 0, units of 1/2^(t+1)
        for t in range(cap):
            e = k % 2
            A, B = 3 * A - e * (1 << (t + 1)), 3 * B - e * (1 << (t + 1))
            # now delta_{t+1} in [A, B] / 2^(t+2); clamp to [0, 1/2] = [0, 2^(t+1)] / 2^(t+2)
            A, B = max(A, 0), min(B, 1 << (t + 1))
            if A > B: return t + 1
            k = -((-3 * k) // 2)
        return None
    for lo, hi in ((1, 200001), (-2 ** 24, 0)):
        best = (0, None); alive = []
        for x0 in range(lo, hi):
            d = death(x0, 400)
            if d is None: alive.append(x0); continue
            if d > best[0]: best = (d, x0)
        P('x0 in [%d, %d): longest life %d at x0 = %s; survivors to step 400: %s' % (lo, hi, best[0], best[1], alive[:10]))
    P('347 E2.4 ladder check (run = steps survived): ' + ', '.join('%d:%s' % (x, death(x, 400)) for x in (1, 4, 53, 149, 8101)))

if __name__ == '__main__':
    mode, fn = sys.argv[1], sys.argv[2]
    with open(fn, 'w') as f:
        {'P0': P0, 'E1': E1, 'E2': E2, 'CTRL': CTRL}[mode](f)
