"""Build 288: E1 joint base-2/base-3 block entropy, E2 tropical (homogeneous) potentials on B_{3,2}.
usage: python3 -I rigidity288.py P0|E1|E2"""
import sys, os, math, time, random, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()
def digits(x, b):
    out = []
    while x: out.append(x % b); x //= b
    return out[::-1]
def H(x, b, k):
    """normalised empirical k-block entropy of the base-b string of x (sliding windows inside the string)."""
    d = digits(x, b)
    if len(d) < k: return 0.0
    cnt = {}
    for i in range(len(d) - k + 1):
        w = tuple(d[i:i + k]); cnt[w] = cnt.get(w, 0) + 1
    n = len(d) - k + 1
    return -sum(c / n * math.log(c / n) for c in cnt.values()) / (k * math.log(b))
def S2(x): return bin(x).count('1')
def v2(x):
    if x == 0: return 10 ** 9
    return (x & -x).bit_length() - 1
def R(y):
    r = y % 8
    if r % 2 == 0: return y // 2
    if r in (1, 5): return (3 * y + 1) // 4
    if r == 3: return (9 * y + 5) // 8
    return (9 * y + 9) // 8
LOG32 = math.log(2) / math.log(3)

# ---------------------------------------------------------------- vectorised exhaustive scan
def block_entropy_np(xs, b, k, ndig):
    """xs: int64 array, all with exactly ndig base-b digits. returns normalised k-block entropies."""
    D = np.zeros((len(xs), ndig), dtype=np.int64); z = xs.copy()
    for j in range(ndig - 1, -1, -1):
        D[:, j] = z % b; z //= b
    nw = ndig - k + 1
    codes = np.zeros((len(xs), nw), dtype=np.int64)
    for i in range(k):
        codes = codes * b + D[:, i:i + nw]
    C = b ** k
    cnt = np.zeros((len(xs), C), dtype=np.int64)
    rows = np.repeat(np.arange(len(xs)), nw)
    np.add.at(cnt, (rows, codes.ravel()), 1)
    p = cnt / nw
    with np.errstate(divide='ignore', invalid='ignore'):
        h = -np.where(p > 0, p * np.log(p), 0).sum(axis=1)
    return h / (k * math.log(b))

def scan(N, k):
    """all X in [2^N, 2^(N+1)): min of H2 + H3 (k-blocks)."""
    lo, hi = 1 << N, 1 << (N + 1)
    best = (9, None, None, None)
    CH = 1 << 17
    for s in range(lo, hi, CH):
        xs = np.arange(s, min(s + CH, hi), dtype=np.int64)
        h2 = block_entropy_np(xs, 2, k, N + 1)
        h3 = np.zeros(len(xs))
        # base-3 length varies inside the range: group by length
        l3 = np.array([len(digits(int(x), 3)) for x in (xs[0], xs[-1])])
        for L3 in range(int(l3.min()), int(l3.max()) + 1):
            m = (xs >= 3 ** (L3 - 1)) & (xs < 3 ** L3)
            if m.any(): h3[m] = block_entropy_np(xs[m], 3, k, L3)
        tot = h2 + h3
        i = int(np.argmin(tot))
        if tot[i] < best[0]: best = (float(tot[i]), int(xs[i]), float(h2[i]), float(h3[i]))
    return best

def P0():
    P('=== P0.1 the 2^a 3^b catch ===')
    for N in (60, 200, 500):
        for alpha in (0.25, 0.5, 0.75):
            a = int(alpha * N); b = round((N - a) / math.log2(3))
            X = (1 << a) * 3 ** b
            row = [f'k={k}: H2 {H(X, 2, k):.3f} H3 {H(X, 3, k):.3f} sum {H(X, 2, k) + H(X, 3, k):.3f}' for k in (2, 3, 4)]
            P(f'  N~{N:3d} alpha {alpha}: X = 2^{a} 3^{b}: ' + ' | '.join(row))
    P('  -> the sum does NOT sit at 1: it is 1.1-1.6 (MEASURED). The brief\'s "zero half => entropy 1/2" undercounts: the')
    P('     block distribution is a MIXTURE (half all-zero windows, half uniform), and the entropy of a mixture exceeds the')
    P('     average: H(1/2 delta_0 + 1/2 uniform) = 1/2 + h(1/2)/(k log b)-ish. The tail of zeros is cheaper than it looks only')
    P('     as k -> infinity; at k = 4 the sum is already down to 1.12-1.33.')
    P('')
    P('=== P0.2 what #406 forces ===')
    P(f'  X in C3 uses only trits 0, 1: H3^(k) <= log3 2 = {LOG32:.5f} exactly (k-blocks over a 2-letter alphabet).')
    for n in (100, 300, 1000):
        P(f'  X = 2^{n}: H2^(2) = {H(1 << n, 2, 2):.4f}, H2^(3) = {H(1 << n, 2, 3):.4f}  (= O(k log n / n) -> 0); H3^(3) = {H(1 << n, 3, 3):.4f}')
    P('  So 2^n in C3 would need H2 + H3 <= 0.6309 + o(1). A proved bound H2 + H3 >= 1 - o(1) for all X would imply #406;')
    P('  conversely any X with H2 + H3 < 0.63 shows that bound is false (but says nothing about #406).')
    dump('P0.txt')

def E1():
    P('=== E1.1 exhaustive minimum of H2^(k) + H3^(k) over all X in [2^N, 2^(N+1)) ===')
    for k in (2, 3):
        for N in range(8, 23 if k == 2 else 22):
            t = time.time(); best = scan(N, k)
            P(f'  k = {k}, N = {N:2d}: min sum {best[0]:.4f} at X = {best[1]} (H2 {best[2]:.3f}, H3 {best[3]:.3f}); '
              f'bin {bin(best[1])[2:]} ; tern {"".join(map(str, digits(best[1], 3)))}   [{time.time() - t:.0f}s]')
    dump('E1a.txt')

def E1b():
    P('=== E1.2 targeted families out to 500 bits (k = 2, 3, 4) ===')
    fams = []
    for n in (100, 250, 500): fams.append((f'2^{n}', 1 << n))
    for m in (63, 158, 315): fams.append((f'3^{m}', 3 ** m))
    for n in (100, 500): fams.append((f'2^{n}-1', (1 << n) - 1))
    for m in (100, 315): fams.append((f'(3^{m}-1)/2', (3 ** m - 1) // 2))
    fams.append(('2^500 + 2^250', (1 << 500) + (1 << 250)))
    fams.append(('3^315 + 3^150', 3 ** 315 + 3 ** 150))
    fams.append(('(4^250-1)/3  [0101..]', (4 ** 250 - 1) // 3))
    fams.append(('(9^158-1)/8  [0101.. base 3]', (9 ** 158 - 1) // 8))
    fams.append(('2^250 3^158', (1 << 250) * 3 ** 158))
    fams.append(('2^250 3^158 + 1', (1 << 250) * 3 ** 158 + 1))
    fams.append(('2^400 3^63', (1 << 400) * 3 ** 63))
    fams.append(('2^100 3^252', (1 << 100) * 3 ** 252))
    # convergent difference 3^p - 2^q, small
    fams.append(('2^485 - 3^306', abs((1 << 485) - 3 ** 306)))
    # sparse in both: 2^a + 3^b, a and b chosen so both are big
    fams.append(('2^500 + 3^150', (1 << 500) + 3 ** 150))
    fams.append(('3^315 + 2^200', 3 ** 315 + (1 << 200)))
    # Cantor-type: base-3 {0,1} digits with a base-2 periodic pattern? use sum 3^(2i)
    fams.append(('sum_i 3^(2i), i<158  [base-3 0101..]', sum(3 ** (2 * i) for i in range(158))))
    fams.append(('sum_i 3^(3i)+3^(3i+1) [base-3 011..]', sum(3 ** (3 * i) + 3 ** (3 * i + 1) for i in range(105))))
    for name, X in fams:
        row = []
        for k in (2, 3, 4):
            h2, h3 = H(X, 2, k), H(X, 3, k); row.append(f'{h2 + h3:.3f} ({h2:.2f}+{h3:.2f})')
        P(f'  {name:40s} {X.bit_length():4d} bits: k=2 {row[0]} | k=3 {row[1]} | k=4 {row[2]}')
    P('')
    P('=== E1.3 searching for a low pair: hill-climb over 300-bit X (k = 3) ===')
    random.seed(288)
    best = (9, None)
    for trial in range(40):
        X = random.getrandbits(300) | (1 << 299)
        cur = H(X, 2, 3) + H(X, 3, 3)
        for it in range(3000):
            j = random.randrange(299); Y = X ^ (1 << j)
            if random.random() < 0.3:
                # base-3 digit move
                e = random.randrange(180); Y = X + random.choice((-1, 1)) * 3 ** e
                if Y.bit_length() != 300: continue
            v = H(Y, 2, 3) + H(Y, 3, 3)
            if v <= cur: X, cur = Y, v
        if cur < best[0]: best = (cur, X)
    X = best[1]
    P(f'  best found: H2^(3) + H3^(3) = {best[0]:.4f} (H2 {H(X, 2, 3):.3f}, H3 {H(X, 3, 3):.3f})')
    P(f'    bin  {bin(X)[2:]}')
    P(f'    tern {"".join(map(str, digits(X, 3)))}')
    dump('E1b.txt')

def state(y): return (S2(y), v2(y + 5), v2(y + 9))
def E2():
    P('=== E2.0 the tropical max shield (brief) ===')
    for N in (40, 200, 1000):
        y = (1 << N) - 10; z = R(y)
        M = lambda t: max(v2(t + 5), v2(t + 9), S2(t))
        Ml = lambda t, lam: max(v2(t + 5), v2(t + 9), lam * S2(t))
        P(f'  N = {N}: 2^N - 10 -> 2^(N-1) - 5: M = max(v5, v9, S2): {M(y)} -> {M(z)} (+{M(z) - M(y)}); '
          f'M_1/2: {Ml(y, .5)} -> {Ml(z, .5)} (+{Ml(z, .5) - Ml(y, .5)}); M_1/3: {Ml(y, 1/3):.1f} -> {Ml(z, 1/3):.1f}')
    P('  -> confirmed: M = S2 + O(1) by the tank inequality (shield), and M_lambda jumps by (1 - lambda) N on a recharge.')
    P('')
    P('=== E2.1 the four witnesses, exact states (s, v5, v9) at N = 600, window W = 25 ===')
    N = 600; W = 25
    wit = {}
    k = (N - 6) // 2
    g = 64 * (4 ** k - 1) // 3 + 3
    y0 = (1 << (W - 1)) * ((1 << (N + 10)) + g); wit['doubling'] = y0
    y0 = (1 << (W - 1)) * ((1 << N) + (1 << (N // 2)) - 1); wit["L' collapse"] = y0
    y0 = (1 << W) * ((1 << (N - 1)) - 5); wit['recharge (-5)'] = y0
    y0 = (1 << W) * ((1 << (N - 1)) - 9); wit['recharge (-9)'] = y0
    for name, y in wit.items():
        z = y
        for _ in range(W): z = R(z)
        P(f'  {name:14s}: log2 change {math.log2(z) - math.log2(y):+.3f}; state {state(y)} -> {state(z)}')
    y = (1 << N) - 5; t = 0; z = y; path = [state(y)]
    while v2(z + 5) >= 3: z = R(z); t += 1; path.append(state(z))
    P(f'  L-run drain 2^N - 5: {t} steps, log2 change {math.log2(z) - math.log2(y):+.3f} (= {t} x log2(9/8) = {t * math.log2(9 / 8):.3f}); '
      f'state {path[0]} -> {path[-1]}')
    P('')
    P('Theorem (PROVED; the 4-ray no-go). Let F : R_{>=0}^3 -> R be continuous and positively 1-homogeneous, and')
    P('  Phi(y) = log2 y + F(S2(y), v2(y+5), v2(y+9)). No window W(y) = o(log y) makes Phi(R^W(y) y) < Phi(y) for all large y.')
    P('  Proof. Let N -> oo with W = o(N). States below are N times a ray plus o(N) (exact values above), and')
    P('  F(N r + o(N)) = N F(r) + o(N) by homogeneity + continuity.')
    P('   (i) doubling: (k, O(1), O(1)) -> (2k, O(1), O(1)) in W steps, log2 change -(W-1) + O(1): needs k F(1,0,0) <= o(N): F(1,0,0) <= 0.')
    P('  (ii) L\' collapse: (k, O(1), O(1)) -> (4, O(1), O(1)), log2 change -(W-1)+O(1): needs -k F(1,0,0) <= o(N): F(1,0,0) >= 0.')
    P('       So F(1,0,0) = 0.')
    P(' (iii) recharge: (N-2, 0, 0) -> (N-2, N-1, 0) in W halvings, log2 change -W: needs F(1,1,0) <= F(1,0,0) = 0 (and F(1,0,1) <= 0).')
    P('  (iv) L-run drain: y = 2^N - 5 runs ~N/3 L steps, each multiplying by ~9/8 (log2 +0.1699 per step), from (N-1, N, 2)')
    P('       along y_t = 9^t 2^(N-3t) - 5 (exact), with v2(y_t + 5) = N - 3t. Chain the windows from y_0: Phi decreases on each.')
    P('       Stop at the LAST chain point y_T still inside the drain (T >= N/3 - W = N/3 - o(N)), so its state is (s_T, o(N), 2)')
    P('       with 0 <= s_T <= N + 1. Then Phi(y_T) < Phi(y_0) reads 0.1699 T + F(s_T, o(N), 2) - F(N-1, N, 2) < 0, and')
    P('       F(s_T, o(N), 2) = s_T F(1,0,0) + o(N) = o(N) (continuity on the compact simplex), so F(1,1,0) >= 0.0566 - o(1).')
    P('       Contradiction with (iii).  QED')
    P('  The brief\'s 4 rays are right, with one repair: the L-run is not a short window, it is the CHAIN of windows along the drain')
    P('  that gives F(1,1,0) >= log2(9/8)/3 > 0. (iii) and (iv) then clash on the single number F(1,1,0).')
    P('')
    P('=== E2.2 numerical attack on random tropical F (max / min of 3 linear forms), exact witnesses ===')
    random.seed(2882)
    def mkF():
        forms = [[random.uniform(-2, 2) for _ in range(3)] for _ in range(3)]
        mode = random.choice(['max', 'min', 'maxmin'])
        def F(s):
            vals = [a * s[0] + b * s[1] + c * s[2] for a, b, c in forms]
            if mode == 'max': return max(vals)
            if mode == 'min': return min(vals)
            return max(min(vals[0], vals[1]), vals[2])
        return F, mode, forms
    killed = 0; how = {}
    N = 400; W = 20
    k = (N - 6) // 2
    cand = {
        'doubling': (1 << (W - 1)) * ((1 << (N + 10)) + 64 * (4 ** k - 1) // 3 + 3),
        'collapse': (1 << (W - 1)) * ((1 << N) + (1 << (N // 2)) - 1),
        'recharge5': (1 << W) * ((1 << (N - 1)) - 5),
        'recharge9': (1 << W) * ((1 << (N - 1)) - 9),
    }
    ends = {}
    for name, y in cand.items():
        z = y
        for _ in range(W): z = R(z)
        ends[name] = (y, z)
    for trial in range(2000):
        F, mode, forms = mkF()
        Phi = lambda y: math.log2(y) + F(state(y))
        hit = None
        for name, (y, z) in ends.items():
            if Phi(z) > Phi(y): hit = name; break
        if hit is None:
            # L-run chain: windows of length W along the drain of 2^N - 5 and 2^N - 9
            for c in (5, 9):
                y = (1 << N) - c; z = y; prev = Phi(y)
                for step in range(N // 3 + 2 * W):
                    z = R(z)
                    if (step + 1) % W == 0:
                        cur = Phi(z)
                        if cur > prev: hit = f'L-run chain ({-c})'; break
                        prev = cur
                if hit: break
        if hit: killed += 1; how[hit.split()[0]] = how.get(hit.split()[0], 0) + 1
    P(f'  2000 random tropical F at N = {N}, W = {W}: killed {killed} / 2000; first failing witness: {how}')
    dump('E2.txt')

def E1c():
    P('=== E1.4 sum exactly zero is impossible above tiny X (PROVED, checked) ===')
    P('  H_b^(k)(X) = 0 iff every k-window is the same word iff the string is constant (leading digit nonzero):')
    P('  base 2: X = 2^m - 1;  base 3: X = c(3^j - 1)/2, c in {1,2}. Both at once:')
    P('    2^m - 1 = (3^j - 1)/2  <=>  2^(m+1) = 3^j + 1, and 3^j + 1 is 2 or 4 mod 8, so m <= 1;')
    P('    2^m - 1 = 3^j - 1      <=>  2^m = 3^j, impossible for m >= 1.')
    hits = [(m, j) for m in range(1, 400) for j in range(1, 260)
            if (2**m - 1) in ((3**j - 1)//2, 3**j - 1)]
    P('  brute force m < 400, j < 260: coincidences', hits, '(only X = 1)')
    assert all(2**m - 1 <= 3 for m, j in hits)
    P('  -> for every X >= 4 and k < digit length: H2^(k)(X) + H3^(k)(X) > 0 (PROVED). No uniform positive floor is proved.')
    P('')
    P('=== E1.5 the finite-sample cap: how high CAN H3^(k) go on a short string? ===')
    P('  with n trits there are n-k+1 windows, so H3^(k) <= min(ln(n-k+1), k ln 3)/(k ln 3)')
    for N in (8, 11, 14, 16, 19, 21, 22):
        n3 = len(digits(2**(N+1) - 1, 3))
        caps = ['k=%d cap %.3f' % (k, min(math.log(n3 - k + 1), k*math.log(3))/(k*math.log(3))) for k in (2, 3, 4)]
        P('  N = %2d (%2d trits): ' % (N, n3) + ' | '.join(caps))
    P('  -> at k = 3 the exhaustive minima (0.65-0.72 for N = 16..21) sit right under the cap 0.69-0.73:')
    P('     the short strings are too short to show their entropy. The k = 2 column is the honest one.')
    P('')
    P('=== E1.6 the Mersenne channel: min over m of H3^(k)(2^m - 1) as m grows ===')
    for k in (2, 3, 4):
        rows = []
        for lo, hi in ((20, 60), (60, 200), (200, 600), (600, 1500), (1500, 3000)):
            vals = [(H(2**m - 1, 3, k), m) for m in range(lo, hi)]
            v, m = min(vals)
            rows.append('[%d,%d): %.3f @%d' % (lo, hi, v, m))
        P('  k = %d: ' % k + '  '.join(rows))
    P('  -> the cheapest channel climbs toward 1 at every k. Nothing near log3(2) = 0.6309 past m = 60 (MEASURED).')
    P('')
    P('=== E1.7 controls ===')
    for n in (100, 300, 1000):
        x = 2**n
        P('  base 2 + base 4 on 2^%d: k=2: %.4f + %.4f = %.4f  (collapses to 0: 4 = 2^2, same digits)'
          % (n, H(x, 2, 2), H(x, 4, 2), H(x, 2, 2) + H(x, 4, 2)))
    for n in (100, 300, 1000):
        x = 2**n
        P('  base 2 + base 5 on 2^%d: k=2: %.4f + %.4f = %.4f  (C5 would need H5 <= log5 2 = %.4f)'
          % (n, H(x, 2, 2), H(x, 5, 2), H(x, 2, 2) + H(x, 5, 2), math.log(2)/math.log(5)))
    for n in (100, 300, 1000):
        x = 2**n
        P('  base 2 + base 3 on 2^%d: k=2: %.4f + %.4f = %.4f' % (n, H(x, 2, 2), H(x, 3, 2), H(x, 2, 2) + H(x, 3, 2)))
    P('  2^8 = 256 = 100111_3 (the last power of 2 in C3): k=2: H2 %.3f + H3 %.3f = %.3f (H3 obeys the 0.6309 cap; H2 is not 0 on 9 bits)'
      % (H(256, 2, 2), H(256, 3, 2), H(256, 2, 2) + H(256, 3, 2)))
    assert H(256, 3, 2) <= math.log(2)/math.log(3) + 1e-12
    dump('E1c.txt')

if __name__ == '__main__':
    {'P0': P0, 'E1': E1, 'E1b': E1b, 'E2': E2, 'E1c': E1c}[sys.argv[1]]()
