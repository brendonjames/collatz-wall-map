"""Build 304: prefix ghosts g_t = S_t/D_t, their Wronskian jumps, the exact gcd law, the height bound, CF profiles.
   Modes: P0, E1, E2, CTRL.  Exact int / Fraction arithmetic throughout."""
import sys, random, math
from fractions import Fraction
from math import gcd
OUT = '/mnt/project-files/wronskian304/raw/'
Y70 = 14221588831423097472185543766528691758391662822585495461399   # Build 293 record: weight 44, runs 70 long steps
Y19 = 3566845947                                                   # Build 281 record: 19 long steps below 2^32

def res(y, m):
    """y mod m for int or Fraction with odd denominator (2-adic residue)."""
    if isinstance(y, Fraction): return (y.numerator * pow(y.denominator, -1, m)) % m
    return y % m
# maps: name -> (p, step) ; step(y) returns (dU, dK, c) of the letter read at y
def st_B32(y):
    r = res(y, 8)
    if r % 2 == 0: return (0, 1, 0)
    if r % 4 == 1: return (1, 2, 1)
    return (2, 3, 5) if r == 3 else (2, 3, 9)
def st_C(y):  # accelerated 3x+1 / 5x+1: even -> y/2, odd -> (p y + 1)/2
    return (0, 1, 0) if res(y, 2) == 0 else (1, 1, 1)
def st_B52(y):
    r = res(y, 8)
    if r % 2 == 0: return (0, 1, 0)
    if r % 4 == 1: return (1, 2, 3)
    return (2, 3, 5) if r == 3 else (2, 3, 1)
MAPS = {'B32': (3, st_B32), '3x+1': (3, st_C), '5x+1': (5, st_C), 'B52': (5, st_B52)}

def run(name, y0, T):
    """yield per step t = 0..T: (t, y_t, S_t, K_t, U_t, D_t, letter (dU,dK,c) taken from y_t)."""
    p, st = MAPS[name]
    y, S, K, U = y0, 0, 0, 0
    out = [(0, y, 0, 0, 0, 0, None)]
    for t in range(1, T + 1):
        dU, dK, c = st(y)
        y = (p ** dU * y + c) / Fraction(2 ** dK) if isinstance(y, Fraction) else (p ** dU * y + c) // 2 ** dK
        if not isinstance(y, Fraction): pass
        S = p ** dU * S + c * 2 ** K; K += dK; U += dU
        out.append((t, y, S, K, U, 2 ** K - p ** U, (dU, dK, c)))
    return out

def P0():
    f = open(OUT + 'P0.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
    say('# Build 304 P0')
    rnd = random.Random(304); nseg = 0; nW = nG = nJ = nJbrief = 0
    for i in range(5000):
        name = ['3x+1', '5x+1', 'B32', 'B52'][i % 4]; p = MAPS[name][0]
        y0 = rnd.randrange(1, 1 << rnd.choice([8, 32, 200]))
        if i % 10 == 0: y0 = -y0
        tr = run(name, y0, rnd.randint(2, 60)); nseg += 1
        for (t, y, S, K, U, D, _), (t1, y1, S1, K1, U1, D1, lt) in zip(tr[1:], tr[2:]):
            dU, dK, c = lt; d = 2 ** dK - p ** dU
            W = S1 * D - S * D1
            assert W == 2 ** K * (c * D - d * S); nW += 1
            # identity D y0 - S = 2^K (y0 - y_t), D odd, exact gcd law
            assert D * y0 - S == 2 ** K * (y0 - y) and D % 2 == 1
            assert gcd(S, D) == gcd(D, abs(y - y0)); nG += 1
            # jump formula (corrected): g_{t+1} - g_t = 2^K d (g_step - g_t) / D_{t+1}
            g, g1 = Fraction(S, D), Fraction(S1, D1); gs = Fraction(c, d)
            assert g1 - g == Fraction(2 ** K * d, D1) * (gs - g); nJ += 1
            if g1 - g == Fraction(2 ** K * d, D * D1) * (gs - g) and gs != g: nJbrief += 1
    say(f'## P0.1 over {nseg} segments (3x+1, 5x+1, B32, B52; positive and negative integer starts), {nW} consecutive pairs:')
    say(f'   (a) Wronskian S_(t+1) D_t - S_t D_(t+1) = 2^(K_t) (c D_t - d S_t), d = 2^dK - p^dU: asserted {nW} times, True')
    say(f'   (b) D_t odd and gcd(S_t, D_t) = gcd(D_t, |y_t - y_0|) (and D_t y_0 - S_t = 2^K_t (y_0 - y_t)): asserted {nG} times, True')
    say(f'   (c) jump: g_(t+1) - g_t = 2^(K_t) d (g_step - g_t) / D_(t+1): asserted {nJ} times, True.')
    say(f'       The brief\'s version with D_t D_(t+1) in the denominator holds in {nJbrief} of the {nJ} pairs with g_step != g_t '
        f'(it has a spurious extra factor 1/D_t).')
    say('## P0.1d loops: reduced denominator q_t at period multiples')
    for name, y0, P in [('3x+1', -1, 1), ('3x+1', -5, 3), ('3x+1', -17, 11), ('3x+1', 1, 2), ('3x+1', Fraction(76, 5), 5),
                        ('3x+1', Fraction(251, 13), 0), ('B32', -5, 1), ('B32', -9, 1), ('B32', 1, 1), ('B32', 7, 2), ('5x+1', 13, 0), ('5x+1', 1, 0)]:
        tr = run(name, y0, 120)
        if P == 0:   # find period
            ys = [x[1] for x in tr]; P = next(k for k in range(1, 120) if ys[k] == ys[0])
        qs = [Fraction(tr[k * P][2], tr[k * P][5]) for k in range(1, 120 // P + 1)]
        say(f'   {name:5s} y0 = {str(y0):7s} period {P:3d}: g at period multiples = {sorted(set(qs))}  (q = {sorted(set(q.denominator for q in qs))})')
    say('## P0.2 the height bound in one line (PROVED): y_0 - g_t = (y_0 q_t - p_t)/q_t and y_0 q_t - p_t = 2^(K_t)(y_0 - y_t)/gcd(S_t, D_t)')
    say('   carries the full 2^(K_t) (gcd is odd).  So if g_t != y_0:   q_t >= 2^(K_t) / |y_0 - g_t|.   On {L,L\'} relays g_t lies in [-9, -5]')
    say('   (each jump is a convex step toward the local ghost: lambda = 8^t / (9^(t+1) - 8^(t+1)) in (0, 1]), so q_t >= 8^t / (y_0 + 9).')
    rnd = random.Random(7); worst = None
    for _ in range(2000):
        name = rnd.choice(['3x+1', 'B32', '5x+1']); y0 = rnd.randrange(1, 1 << 40)
        for t, y, S, K, U, D, _ in run(name, y0, 80)[1:]:
            g = Fraction(S, D)
            if g != y0:
                ratio = Fraction(g.denominator * abs(y0 - g), 2 ** K)
                assert ratio >= 1
                worst = ratio if worst is None or ratio < worst else worst
    say(f'   asserted q_t |y_0 - g_t| / 2^K_t >= 1 on 2000 random orbits x 80 steps; minimum ratio seen = {worst} (equality = gcd(S,D) = |y_t - y_0|)')
    f.close()

def E1():
    f = open(OUT + 'E1.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
    say('# Build 304 E1: record relays, seam, gcd sizes, real approximation exponent')
    for nm, y0, T in [('Y19 (281 record)', Y19, 19), ('Y70 (293 record)', Y70, 70)]:
        tr = run('B32', y0, T)
        assert all(x[6][1] == 3 for x in tr[1:]), 'not a pure relay'
        seam = y0.bit_length() / 3
        gT = Fraction(tr[T][2], tr[T][5])
        say(f'## {nm}: y0 = {y0} ({y0.bit_length()} bits), free zone log2(y0)/3 = {seam:.2f} steps, relay length {T}')
        say('    t   log2 q_t  log2|D_t|  log2 gcd   lower 8^t/(y0+9)  log2|g_T - g_t|   mu_t = -log|g_T-g_t|/log q_t')
        for t, y, S, K, U, D, _ in tr[1:]:
            g = Fraction(S, D); q = g.denominator; gg = gcd(D, abs(y - y0))
            lb = math.log2(8 ** t) - math.log2(y0 + 9)
            if t < T:
                dist = abs(gT - g); ld = math.log2(dist.numerator) - math.log2(dist.denominator)
                mu = -ld / math.log2(q) if q > 1 else float('nan')
            else: ld = mu = float('nan')
            assert g.denominator * abs(y0 - g) >= 2 ** K
            if t <= 6 or t % 5 == 0 or abs(t - seam) < 1.5 or t >= T - 2:
                say(f'   {t:3d}  {math.log2(q):8.2f}  {math.log2(abs(D)):8.2f}  {math.log2(gg):8.2f}   {lb:10.2f}       {ld:10.2f}         {mu:.4f}')
        say(f'   predicted mu (q ~ |D| ~ 9^t, |g_T - g_t| ~ (8/9)^t): log2(9/8)/log2(9) = {math.log2(9/8)/math.log2(9):.4f};  at q ~ 8^t: log2(9/8)/3 = {math.log2(9/8)/3:.4f}')
        say(f'   the brief\'s 1.1133 = (4/3)log2(3) - 1 rests on |g_(t+1) - g_t| ~ (8/81)^t, which comes from the spurious 1/D_t')
    # gcd census along long random trajectories
    say('## gcd(D_t, y_t - y_0) census (the only cancellation; how much is there?)')
    rnd = random.Random(11)
    for name in ['B32', '3x+1', '5x+1']:
        tot = 0; n = 0; big = 0; mx = (0, None)
        for _ in range(200):
            y0 = rnd.randrange(1 << 999, 1 << 1000)
            for t, y, S, K, U, D, _ in run(name, y0, 150)[1:]:
                gg = gcd(D, abs(y - y0)); lg = math.log2(gg); tot += lg; n += 1
                if gg > 1000: big += 1
                if lg > mx[0]: mx = (lg, (t, gg))
        say(f'   {name:5s}: mean log2 gcd = {tot / n:.4f} bits over {n} (t, seed) pairs; gcd > 1000 in {big}; max {mx[0]:.2f} bits at t, gcd = {mx[1]}')
    # random-pair baseline: odd D and random y
    tot = 0; n = 0
    for _ in range(30000):
        a = rnd.randrange(1 << 200) | 1; b = rnd.randrange(1 << 200); tot += math.log2(gcd(a, b)); n += 1
    say(f'   baseline: random odd 200-bit a, random b: mean log2 gcd(a, b) = {tot / n:.4f} bits')
    for ex in (3, 5):
        tot = 0; n = 0
        while n < 30000:
            a = rnd.randrange(1 << 200) | 1
            if a % ex == 0: continue
            b = rnd.randrange(1 << 200); tot += math.log2(gcd(a, b)); n += 1
        say(f'   baseline with {ex} excluded from a (D_t = 2^K - {ex}^U is never divisible by {ex}): mean log2 gcd = {tot / n:.4f} bits')
    f.close()

def cf(fr):
    a, b = fr.numerator, fr.denominator; qs = []
    while b: qs.append(a // b); a, b = b, a % b
    return qs

def E2():
    f = open(OUT + 'E2.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
    say('# Build 304 E2: continued-fraction profile of g_t, t = 1..200')
    say('   per map: mean over seeds of (#partial quotients)/ln q_t and (sum of partial quotients)/(ln q_t ln ln q_t) at t = 50, 100, 200;')
    say('   random baseline: Euclid on random p/q, q of the same size (expected #pq / ln q -> 12 ln2 / pi^2 = 0.8428)')
    rnd = random.Random(304)
    for name in ['B32', '3x+1', '5x+1']:
        acc = {50: [], 100: [], 200: []}
        for _ in range(60):
            y0 = rnd.randrange(1 << 1999, 1 << 2000)
            tr = run(name, y0, 200)
            for t in acc:
                g = Fraction(tr[t][2], tr[t][5]); a = cf(g); lq = math.log(g.denominator)
                acc[t].append((len(a) / lq, sum(a[1:]) / (lq * math.log(lq)), max(a[1:])))
        line = '  '.join(f't={t}: len/lnq {sum(x[0] for x in v)/len(v):.4f}, sum/(lnq lnlnq) {sum(x[1] for x in v)/len(v):.3f}, max pq {max(x[2] for x in v)}' for t, v in acc.items())
        say(f'   {name:5s} (2000-bit seeds): {line}')
    for bits in [150, 300, 600]:
        L = []
        for _ in range(400):
            q = rnd.randrange(1 << (bits - 1), 1 << bits) | 1; pp = rnd.randrange(q)
            g = Fraction(pp, q); a = cf(g); lq = math.log(g.denominator); L.append((len(a) / lq, sum(a[1:]) / (lq * math.log(lq))))
        say(f'   random p/q with {bits}-bit q: len/lnq {sum(x[0] for x in L)/len(L):.4f}, sum/(lnq lnlnq) {sum(x[1] for x in L)/len(L):.3f}')
    # forced-zone version: small seeds run past their seam
    say('## forced zone (small seeds, t up to 200 or until the orbit cycles)')
    for name, y0 in [('3x+1', 27), ('3x+1', 703), ('5x+1', 7), ('B32', Y19), ('B32', Y70)]:
        tr = run(name, y0, 200)
        for t in [20, 60, 100, 200]:
            g = Fraction(tr[t][2], tr[t][5]); a = cf(g); lq = math.log(g.denominator) if g.denominator > 1 else float('nan')
            say(f'   {name:5s} y0 = {str(y0)[:12]:12s} t = {t:3d}: log2 q = {math.log2(g.denominator):8.2f}, #pq/lnq = {len(a)/lq if lq == lq else float("nan"):.3f}, y_t has {abs(tr[t][1]).bit_length()} bits')
    f.close()

if __name__ == '__main__':
    {'P0': P0, 'E1': E1, 'E2': E2}[sys.argv[1]]()
