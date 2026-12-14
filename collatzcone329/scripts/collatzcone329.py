"""Build 329 companion (exact / high precision).
  WINDOW LOGY TMAX : first step t at which the floor-2^LOGY cone E_Y differs from the pure cone {3^u_t >= 2^t}:
                     a prefix (t, u) is in E_Y but not pure iff 0 < t - u log2 3 <= u log2(1 + 1/(3Y)).  u = floor(t/log2 3).
  SADDLE           : closed forms theta*, mu*, x*, 1/x*, and the second saddle c_e* (digits to 20 places).
  BRUTE K          : independent pure-cone tree for 3x+1 in Python ints (weight <= K), per-weight counts / Emax / e_min.
  DEEP FILE        : re-verify the deepest word of a collatz329 run in exact big ints.
  CTRL             : negative cycles -1, -5, -17 (weights along the cone), rational ghosts 76/5, 251/13, 5x+1 cycles 13, 17."""
import sys
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 60
L = mp.log(3, 2)
def window(logY, tmax):
    Y = mp.mpf(2) ** logY; d = mp.log(1 + 1 / (3 * Y), 2)
    best = None; rec = []
    for t in range(1, tmax + 1):
        u = int(mp.floor(t / L))
        g = t - u * L                       # > 0 always (log2 3 irrational)
        if best is None or g < best: best = g; rec.append((t, u, g))
        if g <= u * d:
            return t, u, g, u * d, rec
    return None, None, None, None, rec
def saddle():
    th = mp.log(mp.log(2) / mp.log(mp.mpf(3) / 2)) / mp.log(3)
    mu = 2 ** (-th) + (mp.mpf(3) / 2) ** th
    xs = 2 / mu - 1
    # second saddle: log G(x) = c log x with c = x G'(x)/G(x) = x/(1+x), G(x) = (1+x) mu / 2
    f = lambda x: mp.log((1 + x) * mu / 2) - x / (1 + x) * mp.log(x)
    lo, hi = mp.mpf('1e-12'), mp.mpf('0.99')
    assert f(lo) < 0 < f(hi) or f(lo) > 0 > f(hi), (f(lo), f(hi))
    slo = f(lo) < 0
    for _ in range(400):
        mid = (lo + hi) / 2
        if (f(mid) < 0) == slo: lo = mid
        else: hi = mid
    xe = (lo + hi) / 2
    ce = xe / (1 + xe)
    return th, mu, xs, 1 / xs, xe, ce
def T(x): return x // 2 if x % 2 == 0 else (3 * x + 1) // 2
def brute(K, MCAP=2000):
    cnt = [0] * (K + 1); emax = [0] * (K + 1); emin = {}
    stack = [(0, 0, 0, 0)]   # z, U, t, w
    while stack:
        z, U, t, w = stack.pop()
        cnt[w] += 1; emax[w] = max(emax[w], t); emin[t] = min(emin.get(t, 99), w)
        assert t < MCAP
        p = 3 ** U
        for let in 'DU':
            b = (z % 2) if let == 'D' else (1 - z % 2)
            y = z + p * b; w2 = w + b
            if w2 > K: continue
            U2 = U + (let == 'U')
            if 3 ** U2 < 2 ** (t + 1): continue
            stack.append((T(y), U2, t + 1, w2))
    cum = 0; em = 0
    for w in range(K + 1):
        cum += cnt[w]; em = max(em, emax[w]); print(f'W {w} {cnt[w]} {cum} {em}')
    for t in sorted(emin): print(f'M {t} {emin[t]}')
def deep(fn):
    line = [l for l in open(fn) if l.startswith('deepest')][0].split()
    m = int(line[3]); K = int(line[5]); word = line[7]
    r = 0; z = 0; U = 0
    for t, c in enumerate(word):
        b = (z % 2) if c == 'D' else 1 - z % 2
        r += b << t; z = T(z + 3 ** U * b); U += (c == 'U')
    assert bin(r).count('1') == K
    print(f'deepest word: length {m}, r_W = {r} ({r.bit_length()} bits), S2(r_W) = {K}, U = {U}')
    y = r; U = 0
    for t, c in enumerate(word, 1):
        assert (y % 2 == 1) == (c == 'U'); U += (c == 'U'); y = T(y)
        assert 3 ** U >= 2 ** t and y >= r
    print(f'  all {m} prefixes: true parities, 3^U_t >= 2^t and T^t(r_W) >= r_W: OK; final slack U log2 3 - m = {float(U * L - m):.6f}; T^m(r_W)/r_W = {y / r:.6f}')
    # the children at weight <= K leave the cone
    inside = 0
    for c in 'DU':
        b = (y % 2) if c == 'D' else 1 - y % 2
        if bin(r).count('1') + b <= K and 3 ** (U + (c == 'U')) >= 2 ** (m + 1): inside += 1
    print(f'  children of the deepest node inside the cone at weight <= {K}: {inside} (must be 0)')
    # and the seed itself, as an integer, does drop: stopping time
    y = r; t = 0
    while True:
        y = T(y); t += 1
        if y < r: break
    print(f'  the integer r_W itself drops below r_W at step {t}')
def ctrl():
    print('Negative cycles of T (2-adic ghosts, infinite binary weight):')
    for c0 in (-1, -5, -17):
        cyc = [c0]; y = T(c0)
        while y != c0: cyc.append(y); y = T(y)
        t = len(cyc); u = sum(1 for v in cyc if v % 2)
        # weight of the depth-m residue of the ghost and pure-cone membership of its word
        ws = []; ok = True; U = 0; y = c0
        for m in range(1, 61):
            U += y % 2; y = T(y)
            if 3 ** U < 2 ** m: ok = False; break
        print(f'  cycle {cyc}: length {t}, odd steps {u}, 3^u/2^t = {Fr(3**u, 2**t)} = {3**u/2**t:.4f}; word in pure cone for 60 steps: {ok}; '
              f'weight of depth-m residue at m = 20, 40, 60: {[bin(c0 % 2**m).count("1") for m in (20, 40, 60)]}')
    print('Rational 2-adic ghosts x = c/(2^t - 3^u) (odd denominators):')
    for x0 in (Fr(76, 5), Fr(251, 13)):
        cyc = [x0]; y = x0
        def Tq(q): return q / 2 if q.numerator % 2 == 0 else (3 * q + 1) / 2
        y = Tq(x0)
        while y != x0: cyc.append(y); y = Tq(y)
        t = len(cyc); u = sum(1 for v in cyc if v.numerator % 2)
        word = ''.join('U' if v.numerator % 2 else 'D' for v in cyc)
        # cone along the periodic word from min point
        mn = min(cyc); i0 = cyc.index(mn); w2 = word[i0:] + word[:i0]
        U = 0; firstout = None
        for s in range(1, 4 * t + 1):
            U += (w2[(s - 1) % t] == 'U')
            if 3 ** U < 2 ** s and firstout is None: firstout = s
        print(f'  {x0}: cycle length {t}, odd steps {u}, 2^t - 3^u = {2**t - 3**u}, word {word}, min point {mn}; from the min point the word leaves the pure cone at step {firstout}; '
              f'its 2-adic expansion is periodic (infinite weight), so it is never a finite-weight node')
    print('5x+1 positive cycles (lethal control for the floor):')
    def T5(x): return x // 2 if x % 2 == 0 else (5 * x + 1) // 2
    for c0 in (13, 17):
        cyc = [c0]; y = T5(c0)
        while y != c0: cyc.append(y); y = T5(y)
        t = len(cyc); u = sum(1 for v in cyc if v % 2)
        U = 0; y = c0; out = None
        for s in range(1, t + 1):
            U += y % 2; y = T5(y)
            if 5 ** U < 2 ** s and out is None: out = s
        print(f'  cycle min {c0}: length {t}, odd {u}, 5^u/2^t = {5**u/2**t:.6f} (< 1, so the PURE cone loses it at step {out}); '
              f'floor cone with Y0 <= {c0}: ratios (5y+1)/(2y) <= (5Y0+1)/(2Y0), product over the cycle = exactly 1 <= bound, so the cycle is an infinite cone path of weight S2({c0}) = {bin(c0).count("1")}')
def table(fn):
    W = {}; M = {}
    for l in open(fn):
        if l.startswith('W '): _, k, a, cum, em = l.split(); W[int(k)] = (int(a), int(cum), int(em))
        if l.startswith('M '): _, t, n, e = l.split(); M[int(t)] = (int(n), int(e))
    print('K | nodes w = K | nodes <= K | growth | Emax(K) | K/Emax | Emax increment')
    for k in sorted(W):
        a, cum, em = W[k]; g = cum / W[k - 1][1] if k else float('nan'); inc = em - W[k - 1][2] if k else em
        print(f'{k} | {a:,} | {cum:,} | {g:.3f} | {em} | {k / em if em else float("nan"):.4f} | {inc}')
    print('saddles: growth 1/x* = 28.3311, c_e* = 0.0056131 (Emax ~ 178 K)')
    print('exact e_min(m) breakpoints: e_min(m) = w for m in [first, last]:')
    seg = {}
    for t in sorted(M):
        e = M[t][1]
        if e > 10 ** 6: continue
        seg.setdefault(e, [t, t]); seg[e][1] = t
    for e in sorted(seg): print(f'  e_min = {e}: m = {seg[e][0]} .. {seg[e][1]}')
def ctrl2():
    print('5x+1 first-passage scan, 2 <= x0 < 2000 (the P0.1 analogue must FAIL here):')
    def T5(x): return x // 2 if x % 2 == 0 else (5 * x + 1) // 2
    fails = []
    for x0 in range(2, 2000):
        y = x0; t = 0; seen = set()
        while y >= x0 and y.bit_length() < 3000:
            if y in seen: break
            if y < 2 ** 64: seen.add(y)
            y = T5(y); t += 1
        if y >= x0: fails.append((x0, 'cycle' if y.bit_length() < 3000 else 'growing past 3000 bits'))
    cyc = [f[0] for f in fails if f[1] == 'cycle']; gro = [f[0] for f in fails if f[1] != 'cycle']
    print(f'  non-dropping starts: {len(fails)} of 1998: {len(cyc)} enter a cycle without dropping, {len(gro)} grow past 3000 bits')
    print(f'  cycling non-droppers (first 12): {cyc[:12]};  growing (first 12): {gro[:12]}')
    print('Halving wire (x -> x/2 only): the root (z = 0) has only the D child, which needs 3^0 >= 2^1: false. The tree is the root; nothing to exhaust.')
    print('B3 (accelerated 3x+1, odd -> odd): the same cone read on odd starts; its words are the U-blocks of T-words, so it is covered by this tree.')
if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'WINDOW':
        t, u, g, ud, rec = window(int(sys.argv[2]), int(sys.argv[3]))
        print(f'floor 2^{sys.argv[2]}: per-odd-step excess log2(1 + 1/(3Y)) = {mp.nstr(mp.log(1 + 1/(3*mp.mpf(2)**int(sys.argv[2])), 2), 6)} bits')
        print('record one-sided gaps g(t) = t - floor(t/log2 3) log2 3 (t, u, g):')
        for a in rec[-12:]: print(f'   t = {a[0]}, u = {a[1]}, g = {mp.nstr(a[2], 8)}')
        print(f'FIRST DIFFERENCE between E_Y and the pure cone: t = {t}, u = {u}, gap {mp.nstr(g, 8) if g else None} <= u*excess {mp.nstr(ud, 8) if ud else None}' if t else f'no difference for t <= {sys.argv[3]}')
    elif m == 'SADDLE':
        th, mu, xs, ix, xe, ce = saddle()
        for k, v in [('theta*', th), ('mu* = min (2^-theta + (3/2)^theta)', mu), ('x* = 2/mu* - 1', xs), ('1/x* (growth per weight level)', ix), ('x_e (second saddle point)', xe), ('c_e* = x_e/(1+x_e) bits per step', ce), ('1/c_e* (steps per weight unit)', 1 / ce)]:
            print(f'{k:42s} {mp.nstr(v, 20)}')
    elif m == 'BRUTE': brute(int(sys.argv[2]))
    elif m == 'DEEP': deep(sys.argv[2])
    elif m == 'CTRL': ctrl(); ctrl2()
    elif m == 'TABLE': table(sys.argv[2])
