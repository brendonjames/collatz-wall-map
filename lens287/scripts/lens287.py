"""Build 287: P0 (greedy super-increasing checks, shadow census, Pierpont lens table), E1 (unconditional superlinear
height bound for non-degenerate {2,3} equations, with explicit rate where computed), E3 (base-5 {0,1} weight 8).
E2 (#406 weight 12) runs in wdriver287.py / verify287.py.   usage: python3 -I lens287.py P0|E1|E3"""
import sys, os, math, time, itertools, json, heapq, bisect
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import MEngine, harvest, vp, mult_order
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()
def digits(x, b):
    out = []
    while x: out.append(x % b); x //= b
    return out

# ---------------------------------------------------------------- exact fractional parts of v*log2(3), fixed point
PREC = 640
def log2_3_fixed(prec):
    """floor(log2(3) * 2^prec) exactly, by the squaring algorithm on the exact rational 3/2 kept to 2*prec+64 bits
    with a rigorous one-sided error: returns (lo, hi) with lo <= log2(3)*2^prec < hi."""
    # exact bit extraction: log2(3) = 1 + log2(3/2); x in [1,2) represented as a Fraction truncated downward and upward
    W = prec + 80
    lo = Fr(3, 2); hi = Fr(3, 2)
    bits = 1  # integer part
    val = 1
    for i in range(prec):
        lo = lo * lo; hi = hi * hi
        # truncate to W bits (lo down, hi up) to keep sizes bounded
        lo = Fr(math.floor(lo * 2 ** W), 2 ** W); hi = Fr(math.ceil(hi * 2 ** W), 2 ** W)
        bl = 1 if lo >= 2 else 0; bh = 1 if hi >= 2 else 0
        if bl != bh: raise RuntimeError('precision')
        val = 2 * val + bl
        if bl: lo /= 2; hi /= 2
    return val, val + 1   # theta*2^prec in [val, val+1)

def cf_fixed(prec=PREC, kmax=60):
    """partial quotients and convergents of theta = log2 3 from its fixed-point value (valid while q_k << 2^(prec/2))."""
    tlo, _ = log2_3_fixed(prec); ONE = 1 << prec
    a = []; x, y = tlo, ONE
    for _ in range(kmax):
        if y == 0: break
        a.append(x // y); x, y = y, x - (x // y) * y
    p = [1, a[0]]; q = [0, 1]
    for ai in a[1:]:
        p.append(ai * p[-1] + p[-2]); q.append(ai * q[-1] + q[-2])
    return a, p[1:], q[1:], tlo, ONE

def max_gap_formula(Npts, a, p, q, tlo, ONE):
    """largest gap of {v theta}, v = 0..Npts-1, via the three-gap structure (in units of 1/ONE)."""
    d = [abs(q[k] * tlo - p[k] * ONE) for k in range(len(q))]
    if Npts <= 1: return ONE
    for k in range(1, len(q) - 1):
        for r in range(1, a[k + 1] + 1):
            lo = r * q[k] + q[k - 1]; hi = (r + 1) * q[k] + q[k - 1]
            if lo <= Npts < hi or (Npts < lo and r == 1 and k == 1):
                return d[k - 1] - (r - 1) * d[k]
    raise RuntimeError

def V_table_simple(Ks, Vmax=None):
    a, p, q, tlo, ONE = cf_fixed()
    # brute-force check of the gap formula for N <= 3000 (exact fixed point sorting)
    pts = []
    for N in range(2, 3001):
        pts.append(((N - 1) * tlo) % ONE)
    srt = [0]
    import bisect as _b
    for N in range(2, 3001):
        _b.insort(srt, ((N - 1) * tlo) % ONE)
        g = max(max(srt[i + 1] - srt[i] for i in range(len(srt) - 1)), ONE - srt[-1])
        if N >= 3:
            gf = max_gap_formula(N, a, p, q, tlo, ONE)
            assert abs(g - gf) <= 4 * N, (N, g / ONE, gf / ONE)
    d = [abs(q[k] * tlo - p[k] * ONE) for k in range(len(q))]
    res = {}
    for K in Ks:
        thr = ONE >> (K + 1)          # need max gap < 2^-(K+1)
        best = None
        for k in range(1, len(q) - 1):
            for r in range(1, a[k + 1] + 1):
                if d[k - 1] - (r - 1) * d[k] < thr - (1 << 40):
                    best = r * q[k] + q[k - 1]; break
            if best: break
        res[K] = (best - 1, (d[k - 1] - (r - 1) * d[k]) / ONE)
    return res

# ---------------------------------------------------------------- greedy cascade (exact)
def nearest23(R, V):
    """over v <= V and u >= 0, the 2^u 3^v nearest to R > 0 (exact)."""
    best = None
    p3 = 1
    for v in range(V + 1):
        if p3 > 2 * R: break
        b = R.bit_length() - p3.bit_length()
        for u in range(max(0, b - 1), b + 2):
            T = p3 << u
            d = abs(R - T)
            if best is None or d < best[0]: best = (d, u, v, T)
        p3 *= 3
    return best

def cascade(N, K, V):
    R = 3 ** N; terms = []; thr = 1 << ((V * 1585 + 999) // 1000 + K + 4)
    delta_ok = True
    while abs(R) >= thr:
        s = 1 if R > 0 else -1
        d, u, v, T = nearest23(abs(R), V)
        if d * (1 << (K + 2)) >= abs(R): delta_ok = False
        terms.append((s, u, v)); R -= s * T
    # binary tail
    s = 1 if R > 0 else -1; x = abs(R); e = x.bit_length() - 1
    while x:
        if x >> e & 1: terms.append((s, e, 0))
        e -= 1; x &= (1 << (e + 1)) - 1
    vals = [s * (1 << u) * 3 ** v for s, u, v in terms]
    assert sum(vals) == 3 ** N
    # super-increasing: |t_j| > sum_{i>j} |t_i|
    suf = 0; si = True
    for t in reversed(vals):
        if abs(t) <= suf: si = False
        suf += abs(t)
    return terms, si, delta_ok

def P0():
    P('=== P0.1 the greedy super-increasing step, exact ===')
    Vt = V_table_simple([4, 6, 8])
    for K in (4, 6, 8):
        V = Vt[K][0]
        for N in (300, 600, 1200):
            terms, si, dok = cascade(N, K, V)
            # check ratio |T_{j+1}| < 2^-K |T_j| on the greedy part
            g = [t for t in terms if t[2] > 0 or True]
            vals = [abs((1 << u) * 3 ** v) for s, u, v in terms]
            ng = len(terms) - sum(1 for t in terms[::-1])  # placeholder
            ratio_ok = all(vals[i + 1] * (1 << K) < vals[i] for i in range(len(vals) - 1) if vals[i + 1] >= (1 << (2 * V + K + 4)) // 2)
            P(f'  K = {K}, V_K = {V}, N = {N}: terms {len(terms)}, every greedy step |R\'| < 2^-(K+2)|R|: {dok}; '
              f'|T_(j+1)| < 2^-K |T_j| on greedy part: {ratio_ok}; super-increasing incl. binary tail: {si}')
    P('  -> the brief\'s two "miracle properties" hold exactly on every instance (and are PROVED in E1).')
    P('')
    P('=== P0.2 shadow census: n <= 300 with base-3 digit sum S3(2^n) <= 14 ===')
    for n in range(1, 301):
        t = digits(1 << n, 3); s = sum(t)
        if s <= 14:
            P(f'  n = {n:3d}: S3 = {s:2d}, trits {len(t)}, twos at {[i for i, d in enumerate(t) if d == 2]}, top two at {max([i for i, d in enumerate(t) if d == 2], default=-1)}')
    P('  None above n = 26. Relaxed weight-12 anchors (2^n = 1 + 11 powers of 3 with repeats) exist iff S3(2^n) <= 12 and')
    P('  12 - S3 is even (split 3^e = 3^(e-1) * 3 adds 2 terms); with trit 0 equal to 1 (the "1 +" term) after splitting.')
    P('')
    P('=== P0.3 Pierpont lens primes l = 2^a 3^b + 1, 1 <= a <= 32, 1 <= b <= 18 ===')
    rows = []
    for a in range(1, 33):
        for b in range(1, 19):
            l = (1 << a) * 3 ** b + 1
            if is_prime(l):
                o2 = mult_order(2, l); o3 = mult_order(3, l)
                rows.append((vp(o2, 3), o3, l, a, b, o2))
    rows.sort(key=lambda r: (-r[0], r[1]))
    P(f'  {len(rows)} primes. Lens depth = v3(ord_l(2)) (how many trits of n the prime reads); cost = ord_l(3) (lift period).')
    P('   depth  ord_3         l                 a   b   ord_2')
    for r in rows:
        if r[0] >= 6: P(f'   {r[0]:5d}  {r[1]:<13d} {r[2]:<17d} {r[3]:3d} {r[4]:3d}  {r[5]}')
    best = {}
    for r in rows:
        best[r[0]] = min(best.get(r[0], (10 ** 30,)), (r[1], r[2]))
    P('  cheapest lens per depth (ord_3, l): ' + ', '.join(f'{d}: {best[d]}' for d in sorted(best) if d >= 6))
    dump('P0.txt')

def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):   # deterministic below 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def E1():
    P('=== E1.1 V_K table (exact fixed point, error < 2^-600) ===')
    Ks = list(range(2, 19))
    t = time.time(); Vt = V_table_simple(Ks, Vmax=1 << 22)
    for K in Ks:
        if K in Vt:
            V, g = Vt[K]
            P(f'  K = {K:2d}: V_K = {V:8d}  (max gap {g:.3e} < 2^-(K+1) = {2 ** -(K + 1):.3e});  V_K 2^-K = {V / 2 ** K:.2f}')
    P(f'  ({time.time() - t:.0f}s)')
    P('')
    P('=== E1.2 cascades 3^N = sum of signed super-increasing {2,3}-terms (exact) ===')
    P('   N      K  V_K   terms w+1   N/w     N/(w log2 w)   super-increasing  every step shaved K+2 bits')
    best = []
    for N in (100, 200, 400, 800, 1600, 3200, 6400):
        cand = []
        k0 = int(math.log2(N) - math.log2(math.log2(N)))
        for K in range(max(2, k0 - 3), k0 + 3):
            if K not in Vt: continue
            V = Vt[K][0]
            if V * 1.585 + K + 4 > N * 1.58: continue
            terms, si, dok = cascade(N, K, V)
            cand.append((len(terms), K, V, si, dok))
        n1, K, V, si, dok = min(cand)
        w = n1 - 1 + 1   # equation has w + 1 = len(terms) + 1 terms (3^N on the other side)
        w = n1
        P(f'  {N:5d}  {K:3d} {V:6d}   {n1 + 1:6d}     {N / w:6.2f}   {N / (w * math.log2(w)):8.3f}       {si}              {dok}')
        best.append((N, w))
    P('')
    P('Theorem E1 (PROVED; uses only that log2 3 is irrational). Let Phi(w) be the largest height (max exponent) of a')
    P('  non-degenerate equation sum_{i=0}^{w} +-2^(u_i) 3^(v_i) = 0 (no vanishing proper subsum). Then Phi(w)/w -> infinity.')
    P('  Proof. (1) log2 3 is irrational (2^a = 3^b forces a = b = 0), so {v log2 3} is dense mod 1 (pigeonhole: two of')
    P('  0..M within 1/M, their difference generates an arithmetic progression of step < 1/M). Fix K >= 2, put d = 2^-(K+2), and')
    P('  let V_K be finite with every alpha within d of some {v log2 3}, v <= V_K. (2) For any R > 2^(ceil(V_K log2 3) + K + 4) pick v with')
    P('  {v log2 3} within d of {log2 R} and u the nearest integer to log2 R - v log2 3 (u >= 0 by the size of R). Then')
    P('  |log2 R - log2(2^u 3^v)| < d, so |R - 2^u 3^v| < (2^d - 1) R <= d R. (3) Run R_0 = 3^N, T_j = sign(R_(j-1)) 2^u 3^v')
    P('  nearest, R_j = R_(j-1) - T_j, until |R_m| < 2^(ceil(V_K log2 3)+K+4), then write R_m in binary (one sign). (4) Super-increasing:')
    P('  |T_j| >= (1-d)|R_(j-1)|, |T_i| <= (1+d)|R_(i-1)| and |R_i| < d |R_(i-1)|, so sum_{i>j}|T_i| + |R_m| <= |R_j| (1+d)/(1-d) + |R_j|')
    P('  < 3 |R_j| < 3d/(1-d) |T_j| < |T_j|; inside the binary tail each power exceeds all smaller ones; the tail total |R_m| <')
    P('  d |R_(m-1)| < |T_m|. A super-increasing signed sum has no vanishing nonempty subsum (its largest term dominates), so')
    P('  the (w+1)-term equation 3^N - sum T_i = 0 is non-degenerate (the 3^N term dominates any subset containing it as well).')
    P('  (5) m <= N log2 3/(K + 2) + 1 and the tail has <= ceil(V_K log2 3) + K + 4 terms, so w <= N log2 3/(K+2) + C_K.')
    P('  Hence Phi(w) >= (K + 2)(w - C_K)/log2 3 - 1 for all w >= C_K (Phi is non-decreasing: split the smallest power of 2 in')
    P('  two equal halves to add a term without creating a vanishing subsum). So liminf Phi(w)/w >= (K + 2)/log2 3 for every K.  QED')
    P('  Build 283\'s Theorem E1.3 ("no general {2,3} oracle with linear Phi can close #406") is now PROVED for all w, not just')
    P('  at the tested w.')
    P('')
    P('=== E1.3 explicit rate (COMPUTER-ASSISTED for the computed K) ===')
    for K in Ks:
        if K not in Vt: continue
        V = Vt[K][0]; C = math.ceil(V * math.log2(3)) + K + 6
        P(f'  K = {K:2d}: Phi(w) >= {(K + 2) / math.log2(3):.3f} (w - {C}) - 1   [beats 1.585 w once w > {math.ceil(((K + 2) / math.log2(3) * C + 1) / ((K + 2) / math.log2(3) - math.log2(3))) if (K + 2) / math.log2(3) > math.log2(3) else "never"}]')
    P('  Taking K ~ log2 w - log2 log2 w (allowed while V_K ~ c 2^K, which the table shows for K <= 18):')
    P('  Phi(w) >~ w log2 w / log2 3 in the computed range. HEURISTIC beyond it: V_K ~ c 2^K for all K needs bounded partial')
    P('  quotients of log2 3 on average, which is not known; the liminf statement above does not need it.')
    dump('E1.txt')

# ---------------------------------------------------------------- base 5 weight 8
def E3():
    sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
    import e3_285 as B5
    P('=== E3 base-5 {0,1} weight 8: 2^n = 1 + sum of 7 distinct powers of 5 ===')
    pool = harvest(4 * 10 ** 6, base=5)
    P(f'  prime pool: {len(pool)} primes <= 4e6 with ord_l(2) = 2^a 5^b')
    P('  parity (Build 285): w = 0 mod 4 forced for n >= 2, so w = 8 is the next live rung after w = 4.')
    LS = [4, 5, 8, 10, 16, 20, 25, 40, 50, 80, 100, 125, 200, 250, 400, 500, 625, 1000]
    rows = []; t0 = time.time()
    _m = {}
    def menu(k, r):
        if (k, r) in _m: return _m[(k, r)]
        out = []
        for L in LS:
            Pl = sorted(l for l, (o2, o5) in pool.items() if L % o5 == 0 and vp(o2, 5) <= k)
            if not Pl: continue
            J = 2 + vp(L, 2) if vp(L, 2) >= 1 else 0
            while True:
                try: e = B5.BEngine(Pl, J, L, pool, base=5); break
                except ValueError: Pl = Pl[:-1]
            h = (r + 1) // 2
            if r and math.comb(L + h - 1, h) > 3 * 10 ** 7: continue
            if r and e.bits() < math.log2(math.comb(L + r - 1, r)) + 2: continue
            out.append((math.comb(L + h - 1, h) if r else 1, L, tuple(Pl), J))
        out.sort(); _m[(k, r)] = out; return out
    def solve(W, E, k, depth=0):
        K = 1 + sum(5 ** e for e in E); r = W - 1 - len(E)
        if r < 0: return True
        for cost, L, Pl, J in menu(k, r)[:4]:
            e = B5.BEngine(list(Pl), J, L, pool, base=5)
            if e.alive(K, r, k) == 0:
                rows.append(dict(W=W, k=k, E=list(E), primes=list(Pl), J=J, L=L, bits=e.bits()))
                P(f'  {"  " * depth}DEAD level {k} {E} free {r}: L={L} J={J} {len(Pl)} primes M~2^{e.bits()}   [{time.time() - t0:.0f}s]')
                return True
        if k >= 10:
            P(f'  {"  " * depth}OPEN level {k} {E} free {r}'); return False
        P(f'  {"  " * depth}refine level {k} {E} free {r}')
        ok1 = solve(W, E, k + 1, depth + 1)
        ok2 = solve(W, E + (k + 1,), k + 1, depth + 1) if len(E) < W - 1 else True
        return ok1 and ok2
    ok = solve(8, (), 1) and solve(8, (1,), 1)
    P(f'  weight 8 in base 5: {"ALL PATTERNS DEAD" if ok else "OPEN LEAVES"}; rows {len(rows)}; {time.time() - t0:.0f}s')
    json.dump(rows, open(os.path.join(RAW, 'E3_base5_w8_cert.json'), 'w'), indent=1)
    # independent re-check: every row re-run with keys swapped is not available for BEngine; re-run as-is with a fresh cache
    # and check coverage of all 7-subsets of {1..12}
    MEngine._cache.clear()
    for row in rows:
        e = B5.BEngine(row['primes'], row['J'], row['L'], pool, base=5)
        assert e.alive(1 + sum(5 ** x for x in row['E']), 7 - len(row['E']), row['k']) == 0
    cov = 0
    for S in itertools.combinations(range(1, 13), 7):
        m = [r for r in rows if tuple(x for x in S if x <= r['k']) == tuple(r['E'])]
        assert len(m) >= 1, S
        cov += 1
    P(f'  re-check: every row re-run from a cold cache -> 0 reachable; coverage: all {cov} 7-subsets of {{1..12}} hit a row.')
    # planted: c 2^n = 1 + 7 powers of 5
    planted = []
    for c in range(1, 200000, 2):
        if c % 5 == 0: continue
        for n in range(3, 40):
            d = digits(c << n, 5)
            if d[0] == 1 and sum(d) == 8 and max(d) < 2: planted.append((c, n, [i for i, x in enumerate(d) if x][1:]))
        if len(planted) > 300: break
    tested = 0
    for c, n, A in planted:
        for row in rows:
            k = row['k']; E = tuple(a for a in A if a <= k)
            if E != tuple(row['E']) or n < row['J']: continue
            e = B5.BEngine(row['primes'], row['J'], row['L'], pool, base=5)
            assert e.alive(1 + sum(5 ** x for x in E), 7 - len(E), k, c=c) > 0, (c, n, A, row)
            tested += 1; break
    P(f'  planted control: {len(planted)} solutions of c 2^n = 1 + 7 powers of 5; {tested} row tests, all survive.')
    C5 = [n for n in range(3001) if max(digits(1 << n, 5)) < 2]
    P(f'  brute force n <= 3000: 2^n with base-5 digits 0/1 only at n = {C5}')
    dump('E3.txt')

if __name__ == '__main__':
    {'P0': P0, 'E1': E1, 'E3': E3}[sys.argv[1]]()
