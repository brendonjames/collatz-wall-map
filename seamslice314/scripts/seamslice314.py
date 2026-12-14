"""Build 314: the seam slice x_m = 4*9^m - 9 and the s = 3k-1 quadratic split.
modes:  P0 | TUBE M0 M1 TCAP TAG | S2 MMAX | CONV MMAX | CONVREC m... | QG KMAX
Tube conventions (Builds 286/289): u = y + 7, xi = lim (8/9)^t u_t, cell coordinate x_t = (9/8)^t xi / 8, cut frac(x_t) in (4/9, 5/9).
On I_m = [4*9^m - 4, 4*9^m] write xi = 4*9^m - 4*delta, delta in [0, 1]:  x_t = (9/8)^t (9^m - delta) / 2.
Cut at step t  <=>  V = 9^(t+1) (9^m - delta) mod 9*2^(3t+1)  lies in (4*2^(3t+1), 5*2^(3t+1)).
At scale 9^(t+1), delta = P / 9^(t+1) with P an integer endpoint, and V = (N_t - P) mod M_t, N_t = 9^(m+t+1) mod M_t:
pure integer interval arithmetic, exact."""
import sys, time, json, math, statistics
RAW = '/mnt/project-files/seamslice314/raw'
out = []
def say(s='', tag=None):
    print(s, flush=True); out.append(s)
    if tag: open(f'{RAW}/{tag}.txt', 'w').write('\n'.join(out) + '\n')

def tube(m, tcap, maxpieces=10 ** 6):
    pieces = [(0, 9)]          # delta in [0, 1] at scale 9^(0+1)
    peak = 1
    for t in range(tcap):
        w = 2 ** (3 * t + 1); Mt = 9 * w
        N = pow(9, m + t + 1, Mt)
        new = []
        for lo, hi in pieces:
            # forbidden open P-intervals (N - 5w - j Mt, N - 4w - j Mt)
            jlo = -((N - 4 * w - lo) // -Mt) if False else None
            j1 = (N - 5 * w - hi) // Mt          # j >= j1 could intersect
            j2 = (N - 4 * w - lo) // Mt + 1
            cur = lo
            # forbidden intervals in increasing P order: j decreasing
            for j in range(j2, j1 - 1, -1):
                a = N - 5 * w - j * Mt; b = N - 4 * w - j * Mt      # open (a, b)
                if b <= cur or a >= hi: 
                    if a >= hi: break
                    continue
                if a >= cur: new.append((cur, a))
                cur = max(cur, b)
                if cur > hi: break
            if cur <= hi: new.append((cur, hi))
        if not new: return t, peak
        peak = max(peak, len(new))
        if len(new) > maxpieces: return None, peak
        pieces = [(9 * lo, 9 * hi) for lo, hi in new]
    return None, peak        # alive at cap

def tube_check_float(m, t, delta):
    """independent float check for small m: is xi = 4*9^m - 4 delta cut at step t?"""
    from fractions import Fraction
    x = Fraction(9, 8) ** t * (9 ** m - Fraction(delta)) / 2
    f = x - (x.numerator // x.denominator)
    return Fraction(4, 9) < f < Fraction(5, 9)

def mode_P0():
    tag = 'P0'
    say('# P0.1: I_m width invariance', tag)
    from fractions import Fraction
    ok = True
    for m in range(1, 201):
        # step 0: x_0 = (9^m - delta)/2, delta in [0,1]; frac(9^m/2) = 1/2, so x_0 in [k, k + 1/2], k = (9^m - 1)/2
        k = (9 ** m - 1) // 2
        lo = Fraction(9 ** m - 1, 2); hi = Fraction(9 ** m, 2)
        assert lo == k and hi - k == Fraction(1, 2)
        # cut (k+4/9, k+5/9) ∩ [k, k+1/2] = (k+4/9, k+1/2]  <=>  delta in [0, 1/9) removed; survivor delta in [1/9, 1], x-width 4/9
        for d, expect in ((Fraction(0), True), (Fraction(1, 18), True), (Fraction(1, 9), False), (Fraction(1, 2), False), (Fraction(1), False)):
            if tube_check_float(m, 0, d) != expect: ok = False
    say(f'for m = 1..200: x_0(I_m) = [k, k + 1/2] with k = (9^m - 1)/2; the step-0 cut removes exactly delta in [0, 1/9) (x in (k+4/9, k+1/2]); survivor delta in [1/9, 1] = one piece of x-width 4/9: {ok}', tag)
    # engine vs Fraction brute force on small m, t <= 6, delta grid
    import random
    rng = random.Random(314); bad = 0; tests = 0
    for m in range(1, 13):
        for _ in range(300):
            d = Fraction(rng.randrange(0, 10 ** 6), 10 ** 6); alive = True
            for t in range(8):
                if tube_check_float(m, t, d): alive = False; T = t; break
            # engine: is d inside the surviving set after each step?  replay with pieces
            pieces = [(Fraction(0), Fraction(1))]
            tt = None
            for t in range(8):
                w = 2 ** (3 * t + 1); Mt = 9 * w; N = pow(9, m + t + 1, Mt)
                P = d * 9 ** (t + 1); V = (N - P) % Mt
                if 4 * w < V < 5 * w: tt = t; break
            tests += 1
            if (tt is None) != alive or (tt is not None and tt != T): bad += 1
    say(f'cut test: integer-scaled V criterion vs exact Fraction frac test on {tests} random (m, delta), t < 8: {bad} disagreements', tag)

def mode_TUBE(M0, M1, tcap, tag):
    say(f'# E1.1 exact tube on I_m = [4*9^m - 4, 4*9^m], m = {M0}..{M1}, cap {tcap} steps', tag)
    res = {}; t0 = time.time()
    STEP = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    for m in range(M0, M1 + 1, STEP):
        T, peak = tube(m, tcap)
        open(f'{RAW}/{tag}.lines', 'a').write(f'{m} {T} {peak}\n')
        res[m] = (T, peak)
        if m % 100 == 0 or T is None: say(f'  m = {m}: extinct at t = {T}, peak pieces {peak}  [{time.time()-t0:.0f}s]', tag)
    Ts = [v[0] for v in res.values() if v[0] is not None]
    alive = [m for m, v in res.items() if v[0] is None]
    Ts_s = sorted(Ts)
    q = lambda p: Ts_s[min(len(Ts_s) - 1, int(p * len(Ts_s)))]
    say(f'extinct: {len(Ts)} of {len(res)}; alive at cap: {alive[:50]}', tag)
    if Ts:
        say(f'T_ext: min {Ts_s[0]}, median {statistics.median(Ts_s)}, 90% {q(0.9)}, 99% {q(0.99)}, max {Ts_s[-1]} (m = {max(res, key=lambda k: res[k][0] or -1)}); mean {statistics.mean(Ts_s):.2f}', tag)
        hist = {}
        for T in Ts: hist[T] = hist.get(T, 0) + 1
        say('histogram (T: count): ' + ', '.join(f'{k}: {hist[k]}' for k in sorted(hist)[:40]), tag)
        top = sorted(res.items(), key=lambda kv: -(kv[1][0] or 10 ** 9))[:15]
        say('deepest: ' + ', '.join(f'm={k} T={v[0]} peak={v[1]}' for k, v in top), tag)
    json.dump({str(k): v for k, v in res.items()}, open(f'{RAW}/{tag}.json', 'w'))

def S2(x): return bin(x).count('1')
def mode_S2(MMAX):
    tag = 'E1_S2'
    say(f'# E1.2 binary weight of x_m = 4*9^m - 9, m = 1..{MMAX}', tag)
    x9 = 1; ws = []
    for m in range(1, MMAX + 1):
        x9 *= 9
        ws.append(S2(4 * x9 - 9))
    le44 = [m for m in range(1, MMAX + 1) if ws[m - 1] <= 44]
    say(f'm with S2(x_m) <= 44: {len(le44)} values, largest {max(le44)}; list {le44}', tag)
    M = 1
    while M <= MMAX:
        seg = range(M, min(2 * M, MMAX + 1))
        r = [ws[m - 1] / m for m in seg]
        mn = min(seg, key=lambda m: ws[m - 1] / m)
        say(f'  m in [{M}, {min(2*M, MMAX+1)}): min S2/m = {min(r):.4f} (m = {mn}, S2 = {ws[mn-1]}), mean S2/m = {statistics.mean(r):.4f}, bits/m ~ {(4*9**mn-9).bit_length()/mn:.4f}', tag)
        M *= 2
    say(f'reference: half the bit length per m = log2(9)/2 = {math.log2(9)/2:.4f}', tag)

def R32(y):
    if y & 1 == 0: return y >> 1
    r = y & 7
    if r in (1, 5): return (3 * y + 1) >> 2
    if r == 3: return (9 * y + 5) >> 3
    return (9 * y + 9) >> 3

def converge(y, cap=10 ** 9):
    n = 0; y0 = y; drop = None
    while y not in (1, 7, 9):
        y = R32(y); n += 1
        if drop is None and y < y0: drop = n
        if n > cap: return None, drop
    return n, drop

def mode_CONV(MMAX):
    tag = 'E1_CONV'
    say(f'# E1.3 full B_{{3,2}} orbit of x_m = 4*9^m - 9 to {{1}} or {{7, 9}}, m = 1..{MMAX} (return map of Build 281)', tag)
    t0 = time.time(); worst = (0, 0); drops = []
    for m in range(1, MMAX + 1):
        n, d = converge(4 * 9 ** m - 9)
        assert n is not None
        drops.append(d)
        if n / m > worst[0]: worst = (n / m, m)
        if m % 500 == 0: say(f'  through m = {m}: all converge; max returns/m {worst[0]:.3f} at m = {worst[1]}; max first-drop {max(drops)}  [{time.time()-t0:.0f}s]', tag)
    say(f'ALL m <= {MMAX} converge. First drop below start: max {max(drops)} returns, at m = {drops.index(max(drops))+1}', tag)

def mode_CONVREC(ms):
    tag = 'E1_CONVREC'
    say('# E1.3b Build 300 overrun records, full orbits', tag)
    for m in ms:
        t0 = time.time(); n, d = converge(4 * 9 ** m - 9)
        say(f'  m = {m} ({(4*9**m-9).bit_length()} bits): converges after {n} returns; first drop below start after {d} returns  [{time.time()-t0:.0f}s]', tag)

if __name__ == '__main__':
    md = sys.argv[1]
    if md == 'P0': mode_P0()
    elif md == 'TUBE': mode_TUBE(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif md == 'S2': mode_S2(int(sys.argv[2]))
    elif md == 'CONV': mode_CONV(int(sys.argv[2]))
    elif md == 'CONVREC': mode_CONVREC([int(a) for a in sys.argv[2:]])
