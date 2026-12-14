# Build 397 P0.2 + E2: the full-alphabet twin z -> (9z + d)/8, d = -z mod 8 in {-3..4}.
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/frobmod366/scripts')
from lib366 import twin_step, champ_y0, b32_step, c2_step
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 60
out = []
def say(s): out.append(s); print(s, flush=True)
def f(z): return (9 * z + twin_step(z)) // 8
mode = sys.argv[1]
if mode == 'p0':
    R = 10 ** 5
    fix = [z for z in range(-R, R + 1) if f(z) == z]
    say(f'P0.2 fixed points on |z| <= {R}: {fix}')
    inc = all(f(z + 1) > f(z) for z in range(-R, R))
    up = all(f(z) > z for z in range(4, R)); dn = all(f(z) < z for z in range(-R, -4))
    say(f'   f strictly increasing on [-R, R]: {inc}; f(z) > z for 4 <= z < R: {up}; f(z) < z for -R <= z <= -5: {dn}')
    say('   proof: f(z) - z = (z + d)/8 with z + d = 0 mod 8 and d in [-3, 4]; z >= 4 gives z + d >= 1, so >= 8; z <= -5 gives z + d <= -1, so <= -8;')
    say('          f(z + 1) - f(z) = (9 + d(z+1) - d(z))/8 >= (9 - 7)/8 > 0 and is an integer, so >= 1.')
    say('   offset bound: tau_t = Xi (9/8)^t - z_t = sum_{j>=0} (8/9)^j d_{t+j} / 9, so -3 <= tau_t <= 4 (letters -3..4 times sum (8/9)^j/9 = 1);')
    say('   the brief\'s [-27/8, 9/2] used weight 1/8 instead of 1/9 per letter.')
    # difference walk lemma, exhaustive on residues: for 1 <= e <= 7 and every z, e' = f(z + e) - f(z) is e or e + 1
    ok = True; inc_letters = {}
    for e in range(1, 8):
        for z in range(-4000, 4000):
            e2 = f(z + e) - f(z)
            if e2 not in (e, e + 1): ok = False
            if e2 == e + 1: inc_letters.setdefault(e, set()).add(twin_step(z))
    say(f'   difference walk: for 1 <= e <= 7, f(z + e) - f(z) in {{e, e + 1}} for all z checked: {ok}')
    say(f'   e increments exactly when d(z) <= e - 4: {[(e, sorted(v)) for e, v in sorted(inc_letters.items())]}')
    big = all(f(z + e) - f(z) >= e + 1 for e in range(8, 40) for z in range(-2000, 2000))
    say(f'   for e >= 8, f(z + e) - f(z) >= e + 1 (checked e < 40): {big}')
    # letters are a bijection: z0 mod 8^k <-> letter words of length k
    for k in (1, 2, 3, 4):
        words = set()
        for z0 in range(8 ** k):
            z = z0; w = []
            for _ in range(k): w.append(twin_step(z)); z = f(z)
            words.add(tuple(w))
        say(f'   k = {k}: {8 ** k} residues mod 8^{k} give {len(words)} distinct letter words (bijection: {len(words) == 8 ** k})')
    # ghosts
    say(f'   ghosts: f(2) = {f(2)}, f(-2) = {f(-2)}; B3,2 letter at 2: {b32_step(2)}, at -2: {b32_step(-2)}; centred y = z - 7 gives y = {2 - 7}, {-2 - 7}')
if mode == 'xi':
    T = 1000; N0, N1 = int(sys.argv[2]), int(sys.argv[3])
    def xi_interval(z0):
        z = z0
        for _ in range(T): z = f(z)
        s = F(8, 9) ** T
        return s * (z - 3), s * (z + 4)
    xs = {}
    for z0 in range(N0, N1 + 2):
        lo, hi = xi_interval(z0)
        xs[z0] = (mp.mpf(lo.numerator) / lo.denominator, mp.mpf(hi.numerator) / hi.denominator)
    width = max(float(h - l) for l, h in xs.values())
    say(f'Xi(z0) for z0 = {N0}..{N1 + 1}: enclosures from T = {T} steps, max width {width:.3g}')
    for z0 in (4, 5, 6, 7, 8, 9, 10, 100, 500):
        if z0 in xs: say(f'   Xi({z0}) = {mp.nstr((xs[z0][0] + xs[z0][1]) / 2, 42)}')
    inv = [(z0, z0 + 1) for z0 in range(N0, N1 + 1) if xs[z0 + 1][1] < xs[z0][0]]
    ties = [(z0, z0 + 1) for z0 in range(N0, N1 + 1) if not (xs[z0 + 1][0] > xs[z0][1]) and not (xs[z0 + 1][1] < xs[z0][0])]
    say(f'   strict increase certified for all consecutive pairs: {len(inv) == 0 and len(ties) == 0}; inversions {inv}; unresolved {ties[:10]}')
    # time for the consecutive difference to escape 7
    esc = []
    for z0 in range(N0, N1 + 1):
        a, b, t = z0, z0 + 1, 0
        while b - a <= 7 and t < 5000: a, b, t = f(a), f(b), t + 1
        esc.append(t)
    say(f'   escape time of f^t(z0 + 1) - f^t(z0) past 7: max {max(esc)} at z0 = {N0 + esc.index(max(esc))}, mean {sum(esc) / len(esc):.2f}')
    gaps = sorted(((xs[z0 + 1][0] - xs[z0][1]), z0) for z0 in range(N0, N1 + 1))[:5]
    say(f'   smallest certified gaps Xi(z0+1) - Xi(z0): {[(z0, mp.nstr(g, 6)) for g, z0 in gaps]}')
    # reconstruction test: tau_t ranges on a few orbits
    for z0 in (4, 100, 500):
        lo, hi = xs[z0]; Xi = (lo + hi) / 2; z = z0; taus = []
        for t in range(200): taus.append(Xi * mp.mpf(9) ** t / mp.mpf(8) ** t - z); z = f(z)
        say(f'   z0 = {z0}: tau_t over t < 200 in [{mp.nstr(min(taus), 6)}, {mp.nstr(max(taus), 6)}], mean {mp.nstr(sum(taus) / len(taus), 5)};'
            f' round(Xi (9/8)^t) = z_t on {sum(1 for t in range(200) if True and abs(taus[t]) < mp.mpf(1)/2)} of 200 steps')
if mode == 'stats':
    T = int(sys.argv[2]); NS = int(sys.argv[3])
    def run(z0, T):
        z = z0; L = []
        for _ in range(T): d = twin_step(z); L.append(d); z = (9 * z + d) // 8
        return L
    import random
    rng = random.Random(397)
    seeds = sorted(rng.sample(range(4, 2001), NS))
    champ = champ_y0() + 7
    for name, zs, TT in [('champion (227-bit seed)', [champ], 10000), (f'{NS} seeds in [4, 2000]', seeds, T)]:
        cnt = {d: 0 for d in range(-3, 5)}; runs = {}; tot = 0; first_exit = []
        for z0 in zs:
            L = run(z0, TT); tot += len(L)
            for d in L: cnt[d] += 1
            r = 0
            for d in L + [None]:
                if d in (-2, 2): r += 1
                else:
                    if r: runs[r] = runs.get(r, 0) + 1
                    r = 0
            fe = next((t for t, d in enumerate(L) if d not in (-2, 2)), None); first_exit.append(fe)
        say(f'{name}: {tot} steps; letter frequencies ' + ', '.join(f'{d}: {cnt[d] / tot:.4f}' for d in range(-3, 5)))
        nr = sum(runs.values())
        say(f'   v2(z) = 1 bursts: {nr}; share of length r vs (3/4)(1/4)^(r-1): ' + ', '.join(f'{r}: {runs.get(r, 0) / nr:.4f}/{0.75 * 0.25 ** (r - 1):.4f}' for r in range(1, 8)) + f'; longest {max(runs)}')
        if name.startswith('champion'): say(f'   first letter outside {{-2, 2}} (the B3,2 death time): t = {first_exit[0]}')
    # B3,2 prefix check on the champion
    z = champ; t = 0
    while True:
        d = b32_step(z)
        if d is None: break
        assert d == twin_step(z); z = (9 * z + d) // 8; t += 1
    say(f'   B3,2 from the champion runs {t} steps with letters identical to the twin, then dies: twin letter at the death step is {twin_step(z)}')
if mode == 'ctrl':
    # C2 (3, 2) on odd u: fixed points, monotone map, Xi_C2 monotone on u0 = 3..999
    def g(u): return (3 * u + c2_step(u)) // 2
    fix = [u for u in range(-10001, 10002, 2) if g(u) == u]
    say(f'C2: fixed points on odd |u| <= 10001: {fix}; g strictly increasing on odd u: {all(g(u + 2) > g(u) for u in range(-10001, 10001, 2))}')
    T = 300; xs = []
    for u0 in range(3, 1000, 2):
        u = u0
        for _ in range(T): u = g(u)
        s = F(2, 3) ** T; xs.append((u0, s * (u - 1), s * (u + 1)))
    ok = all(xs[i + 1][1] > xs[i][2] for i in range(len(xs) - 1))
    say(f'C2: Xi_C2(u0) = lim (2/3)^t u_t strictly increasing on odd u0 = 3..999 (certified enclosures): {ok}')
    # contractive (2, 3): z -> (2z - e)/3 shrinks to a fixed point
    def h(z):
        e = (2 * z) % 3; e = e - 3 if e == 2 else e
        return (2 * z - e) // 3
    fixc = [z for z in range(-1000, 1001) if h(z) == z]
    steps = []
    for z0 in range(-10000, 10001):
        z = z0; t = 0
        while h(z) != z: z = h(z); t += 1
        steps.append(t)
    say(f'contractive (2, 3): fixed points {fixc}; every |z0| <= 10^4 reaches one, max {max(steps)} steps; its identities 2^t z0 + C = 3^t z_t read backwards are 3/2 expansions')
    # 5x+1: cycles 13, 17 as landing-type identities on the cycle, and seed 7 prefixes
    sys.path.insert(0, '/mnt/project-files/radheight364/scripts')
    from radlib364 import factor, rad_of
    for x0 in (13, 17):
        x, K, C, U = x0, 0, 0, 0
        while True:
            y = 5 * x + 1; C = 5 * C + 2 ** K; U += 1
            while y % 2 == 0: y //= 2; K += 1
            x = y
            if x == x0: break
        B = C // x0; thr = 6 * B / 2 ** K * 5 / 3      # rad(ABC) = 2*5*rad(B); q > 1 <=> Sq(B) > 10 B / 2^K
        say(f'5x+1 cycle {x0}: lap 5^{U} + {B} = 2^{K}; landing-type criterion Sq(B) = 1 > 10 B/2^K = {10 * B / 2 ** K:.4f}: q > 1 predicted, q = {mp.nstr(mp.log(2 ** K) / mp.log(10 * rad_of(factor(B, 10))), 8)}')
    x, K, C, U = 7, 0, 0, 0; qs = []
    for t in range(1, 41):
        y = 5 * x + 1; C = 5 * C + 2 ** K; U += 1
        while y % 2 == 0: y //= 2; K += 1
        x = y
        if t % 10 == 0:
            import math
            A_, B_, C_ = 5 ** U * 7, C, 2 ** K * x
            gg = math.gcd(math.gcd(A_, B_), C_); A_, B_, C_ = A_ // gg, B_ // gg, C_ // gg
            fs = [factor(v, 20) for v in (A_, B_, C_)]
            if all(fs):
                r = 1
                for fd in fs:
                    for p in fd: r *= p
                qs.append((t, float(mp.log(C_) / mp.log(r))))
    say(f'5x+1 seed 7 prefixes (no landing, growing): q at t = 10..40: {[(t, round(q, 4)) for t, q in qs]}')
open(sys.argv[-1], 'w').write('\n'.join(out) + '\n')
