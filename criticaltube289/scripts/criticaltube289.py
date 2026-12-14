"""Build 289: the critical (9/8)^t tube on B_{3,2}.
usage: python3 -I criticaltube289.py P0 | block A B TMAX | E1sum | E2 | E3 | CTRL
"""
import sys, os, math, time, random, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, HERE)
from tube289 import run_U, run_X, X_to_U, _floor
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()

def width(XL, dL, XR, dR):
    m = max(dL, dR)
    num = (XR << (3 * (m - dR))) - (XL << (3 * (m - dL)))
    return num, 9 << (3 * m)            # exact width in cell units = num / den

def xi_str(X, d, t, digits=25):
    # xi = U / 9^(t+1), U = X 8^(t+1-d)
    U = X << (3 * (t + 1 - d)); den = 9 ** (t + 1)
    ip = U // den; fr = (U - ip * den) * 10 ** digits // den
    return f'{ip}.{fr:0{digits}d}'

# ---------------------------------------------------------------- P0
OLD286 = [((6, 8), 31), ((8, 12), 29), ((12, 16), 134), ((16, 24), 132), ((24, 32), 219), ((32, 48), 218),
          ((48, 64), 281), ((64, 96), 370), ((96, 128), 369), ((128, 192), 367), ((192, 256), 363), ((256, 512), 1773)]
def P0():
    P('=== P0.1 exact integer engines vs Build 286 (Fraction engines A: 13 s / 541 s, B: 4 s / 149 s) ===')
    for (A, B), T in OLD286:
        t0 = time.time(); ru = run_U(A, B, 5000); t1 = time.time(); rx = run_X(A, B, 5000); t2 = time.time()
        ok = ru[0] == rx[0] == T and ru[1] == rx[1]
        P(f'  [{A}, {B}]: Build 286 {T} | engine U {ru[0]} (peak {ru[1]}) {t1 - t0:.2f}s | engine X {rx[0]} (peak {rx[1]}) {t2 - t1:.2f}s | {"OK" if ok else "MISMATCH"}')
        assert ok
    t0 = time.time(); ru = run_U(512, 1024, 4000); t1 = time.time(); rx = run_X(512, 1024, 4000); t2 = time.time()
    pu = [(L // 9, R // 9) for L, R in ru[3]]
    px = X_to_U([(XL // 9, dL - 1, XR // 9, dR - 1) for XL, dL, XR, dR in rx[3]], 4000)
    P(f'  [512, 1024] at t = 4000: engine U {ru[2]} pieces (peak {ru[1]}) {t1 - t0:.1f}s | engine X {rx[2]} pieces (peak {rx[1]}) {t2 - t1:.1f}s')
    P(f'    piece sets identical endpoint by endpoint: {pu == px}; Build 286 had 680 (peak 906)')
    assert pu == px and len(pu) == 680 and ru[1] == 906
    P(f'    speed-up on [512, 1024] to t = 4000: U {541 / (t1 - t0):.0f}x / {149 / (t1 - t0):.1f}x, X {541 / (t2 - t1):.0f}x / {149 / (t2 - t1):.0f}x vs Build 286 A / B')
    P('')
    P('=== P0.1b why engine X is cheap: endpoint ages ===')
    ages = []
    def rec(t, pieces):
        if t in (1000, 2000, 4000):
            a = [d for XL, dL, XR, dR in pieces for d in (dL, dR)]
            ages.append((t, sum(a) / len(a), max(a), sum(1 for x in a if x <= 20) / len(a)))
    run_X(512, 1024, 4000, record=rec)
    for t, mean, mx, f20 in ages:
        P(f'  t = {t}: mean endpoint age {mean:.1f}, max {mx}, share with age <= 20: {f20:.3f}')
    P('  (an edge is re-cut with chance ~1/9 per step, so ages are roughly geometric with mean ~9: the numbers carry')
    P('   0.17 t + 3 age bits instead of the 3.17 t bits of the brief\'s engine)')
    dump('P0.txt')

# ---------------------------------------------------------------- E1 block runner (writes its own raw file)
def block(A, B, TMAX):
    name = f'E1_block_{A}_{B}.txt'
    traj = []
    last = {}
    def rec(t, pieces):
        n = len(pieces)
        if n:
            last['t'] = t; last['p'] = pieces[:5]; last['n'] = n
        if t % 50 == 0 or n <= 3:
            W = 0.0; wmax = 0.0
            for pc in pieces:
                num, den = width(*pc); w = num / den; W += w; wmax = max(wmax, w)
            traj.append((t, n, W, wmax))
    t0 = time.time()
    r = run_X(A, B, TMAX, record=rec, tlog=2000)
    el = time.time() - t0
    P(f'# [{A}, {B}] engine X, TMAX = {TMAX}: extinct at {r[0]}, peak {r[1]}, left {r[2]}, {el:.0f}s')
    if r[0] is not None:
        t = last['t']
        P(f'# last survivors at t = {t} ({last["n"]} piece(s)), as xi intervals:')
        for XL, dL, XR, dR in last['p']:
            P(f'#   [{xi_str(XL, dL, t)}, {xi_str(XR, dR, t)}]')
    P('# t  pieces  W_t(sum of widths, cell units)  max width')
    for t, n, W, wm in traj:
        P(f'{t} {n} {W:.6f} {wm:.6f}')
    dump(name)

# ---------------------------------------------------------------- E2: martingale checks + random-phase model
def cut_unit(phi, s):
    """pieces of [phi, phi+s] (cell units) minus the open gaps (k+4/9, k+5/9); returns child widths."""
    out = []; cur = phi; end = phi + s
    k = math.floor(phi) - 1
    while k <= math.floor(end) + 1:
        lo, hi = k + 4 / 9, k + 5 / 9
        if hi <= cur or lo >= end:
            k += 1; continue
        if lo >= cur: out.append(lo - cur)
        cur = hi
        if cur > end: break
        k += 1
    if cur <= end: out.append(end - cur)
    return out

def model_run(widths, TMAX, rng):
    import numpy as np
    ws = np.array(widths, dtype=float)
    for t in range(1, TMAX + 1):
        s_ = 9 * ws / 8; phi = rng.random(len(ws)); e = phi + s_
        outs = []
        for lo, hi in ((-1.0, 4 / 9), (5 / 9, 13 / 9), (14 / 9, 3.0)):
            l = np.maximum(phi, lo); h = np.minimum(e, hi); m = l <= h
            outs.append((h - l)[m])
        ws = np.concatenate(outs)
        if ws.size == 0: return t
        if ws.size > 200000: return None
    return None

def E2():
    P('=== E2.1 the width cap and the 2-child law (PROVED; checked on the exact runs) ===')
    P('  after the step-t cut every piece sits inside one allowed component [k+5/9, k+1+4/9], so w <= 8/9 for all t >= 0.')
    P('  next step stretches by 9/8: s <= 1. A closed interval of length <= 1 meets at most 2 allowed components')
    P('  (3 would need length >= 8/9 + 2/9 = 10/9), so <= 2 children; 2 children need s >= 1/9 (w >= 8/81).')
    worst = [0, 0]
    for (A, B) in ((64, 96), (256, 512), (512, 1024)):
        prev = {}
        def rec(t, pieces):
            for pc in pieces:
                num, den = width(*pc)
                if num * 9 > 8 * den: worst[0] += 1
        run_X(A, B, 3000 if A == 512 else 2000, record=rec)
    P(f'  violations of w <= 8/9 on [64,96], [256,512] (all steps), [512,1024] (t <= 3000): {worst[0]}')
    assert worst[0] == 0
    P('')
    P('=== E2.2 expected children and expected child width, uniform phase (PROVED algebra) ===')
    P('  s = 9w/8 in (1/9, 8/9]: disjoint 8/9 - s (1 child), contains a gap s - 1/9 (2 children), clipped 2/9 (1 child)')
    P('  s <= 1/9:             disjoint 8/9 - s (1 child), swallowed 1/9 - s (0), clipped 2s (1 child)')
    P('  s in (8/9, 1]:        both edges in gaps s - 8/9 (1 child), contains a gap 1 - (s - 8/9) - ... (see below)')
    P('  E[#children] = 8/9 + s in every regime; E[sum of child widths] = s - s/9 = (8/9) s = w exactly (overlap of a')
    P('  length-s window with a density-1/9 periodic set averages s/9). Numerical check (exact phase integration):')
    for s in (0.05, 1 / 9, 0.3, 0.6, 8 / 9, 0.95, 1.0):
        G = 20000
        nc = 0; sw = 0.0
        for i in range(G):
            ch = cut_unit((i + 0.5) / G, s); nc += len(ch); sw += sum(ch)
        P(f'    s = {s:.4f}: E[#children] = {nc / G:.5f} (8/9 + s = {8 / 9 + s:.5f}), E[child width] = {sw / G:.5f} ((8/9)s = {8 * s / 9:.5f})')
    P('')
    P('=== E2.3 the exact (deterministic) trajectory of W_t and N_t against the martingale ===')
    for (A, B) in ((256, 512), (512, 1024)):
        rows = []
        def rec(t, pieces):
            if t % 100 == 0:
                W = sum(width(*pc)[0] / width(*pc)[1] for pc in pieces); rows.append((t, len(pieces), W))
        run_X(A, B, 2000, record=rec)
        P(f'  [{A}, {B}]: W_0 after the step-0 cut = {rows[0][2]:.4f} (block width/8 x 8/9 = {(B - A) / 8 * 8 / 9:.4f})')
        P('    ' + '  '.join(f't={t}:N={n},W={W:.2f}' for t, n, W in rows[:21]))
    P('')
    P('=== E2.4 random-phase model vs the real tube: extinction-time distribution from the same t = 20 configuration ===')
    import numpy as np
    rng = np.random.default_rng(289)
    for (A, B, Treal) in ((64, 96, 370), (128, 192, 367), (256, 512, 1773)):
        snap = {}
        def rec(t, pieces):
            if t == 20: snap['w'] = [width(*pc)[0] / width(*pc)[1] for pc in pieces]
        run_X(A, B, 20, record=rec)
        ts = []
        for rep in range(100):
            r = model_run(snap['w'], 60000, rng); ts.append(r if r is not None else 10 ** 9)
        ts.sort()
        q = lambda f: ts[int(f * (len(ts) - 1))]
        rank = sum(1 for x in ts if x < Treal - 20) / len(ts)
        P(f'  [{A}, {B}]: start N = {len(snap["w"])}, W = {sum(snap["w"]):.3f}; model extinction step (from t=20) quantiles 10/50/90%: '
          f'{q(.1)}, {q(.5)}, {q(.9)}; real {Treal} (= {Treal - 20} after t=20) sits at model quantile {rank:.2f}')
    dump('E2.txt')

# ---------------------------------------------------------------- E3: one word per component? integer words?
def E3():
    P('=== E3.1 component-to-word: is the letter constant on a surviving component? ===')
    P('  letter at step j: L if {a_j/8} in [0, 4/9], L\' if in [5/9, 1). The cut separates 4/9|5/9, but the letter ALSO')
    P('  flips at {a_j/8} = 0 (an integer of the cell coordinate x), and a surviving component [k+5/9, k+1+4/9] contains')
    P('  the integer k+1 in its interior. So a component can carry two words; count it exactly.')
    for (A, B) in ((64, 128), (256, 512), (512, 1024)):
        # refined process: also split at integers (closed: the integer point goes to both sides)
        rows = []
        def run_refined(TMAX):
            from tube289 import _le
            pieces = [(9 * A, 1, 9 * B, 1)]
            for t in range(TMAX + 1):
                new = []
                for XL, dL, XR, dR in pieces:
                    kL = _floor(XL, dL); kR = _floor(XR, dR)
                    cX, cd = XL, dL; dead = False
                    for k in range(kL, kR + 2):
                        # integer split at x = k (the letter flips L' -> L there); the point goes to both sides
                        I = 9 * k
                        if _le(cX, cd, I, 0) and _le(I, 0, XR, dR) and not _le(I, 0, cX, cd) and not _le(XR, dR, I, 0):
                            new.append((cX, cd, I, 0)); cX, cd = I, 0
                        lo, hi = 9 * k + 4, 9 * k + 5
                        if _le(hi, 0, cX, cd) or _le(XR, dR, lo, 0):
                            continue
                        if _le(cX, cd, lo, 0):
                            new.append((cX, cd, lo, 0))
                        cX, cd = hi, 0
                        if not _le(cX, cd, XR, dR):
                            dead = True; break
                    if not dead and _le(cX, cd, XR, dR):
                        new.append((cX, cd, XR, dR))
                yield t, len(new)
                pieces = [(9 * a, b + 1, 9 * c, d + 1) for a, b, c, d in new]
                if not pieces: return
        comp = {}
        def rec(t, pieces): comp[t] = len(pieces)
        run_X(A, B, 400, record=rec)
        out = []
        for t, nw in run_refined(400):
            if t in (5, 10, 20, 40, 80, 160, 320, 400) and t in comp:
                out.append(f't={t}: {comp[t]} comps / {nw} words / 2^t')
        P(f'  [{A}, {B}]: ' + ' | '.join(out))
    P('')
    P('=== E3.2 the word-collapse ratio vs integers ===')
    for (A, B) in ((512, 1024),):
        # integers u0 in [A, B], u0 = 2 mod 4, running t long steps u -> (9u + s)/8, s = -2 (u=2 mod 8), +2 (u=6 mod 8)
        alive = [u for u in range(A, B + 1) if u % 4 == 2]
        t = 0; row = [f't=0: {len(alive)}']
        while alive:
            alive = [(9 * u + (-2 if u % 8 == 2 else 2)) // 8 for u in alive]
            alive = [u for u in alive if u % 4 == 2]; t += 1
            row.append(f't={t}: {len(alive)}')
        P(f'  integers u0 in [{A}, {B}] still relaying: ' + ', '.join(row))
        comp = {}
        def rec(t, pieces): comp[t] = len(pieces)
        run_X(A, B, 40, record=rec)
        P(f'  real components at t = 5, 10, 20, 40: {comp[5]}, {comp[10]}, {comp[20]}, {comp[40]}  (2^40 = {2 ** 40})')
    dump('E3.txt')

# ---------------------------------------------------------------- CTRL: generic tubes
def B5_check():
    """B_5: odd y -> (5y+1)/2, forced cool (z+1)/2 if odd, natural halving if even. On odd y the long step is
    (5y+1)/4 (y = 3 mod 4) or (5y+3)/4 (y = 1 mod 4). A relay = every long step lands on an odd number."""
    bad = 0; checks = 0; closest = 1
    rng = random.Random(5)
    for rep in range(300):
        T = rng.randint(30, 80)
        # build a random relay of length T by 2-adic lifting: pick y0 odd mod 2^(2T+4) with all y_t odd
        mod = 1 << (2 * T + 6)
        # search: random y0, extend greedily by choosing the next residue bit
        y0 = 1; m = 2
        ok = True
        # lift: choose y0 mod 2^m such that y_t odd for t < current depth
        cands = [1]
        depth = 0
        while depth < T:
            m2 = m * 4
            nxt = []
            for c in cands:
                for e in range(4):
                    yy = c + e * m
                    y = yy; good = True
                    for s in range(depth + 1):
                        if y % 2 == 0: good = False; break
                        y = (5 * y + (1 if y % 4 == 3 else 3)) // 4
                    if good and y % 2 == 1: nxt.append(yy)
            m = m2; cands = [rng.choice(nxt)] if nxt else []
            if not cands: ok = False; break
            depth += 1
        if not ok: continue
        y = cands[0] + m * rng.randint(1, 1 << 20)
        ys = [y]
        for s in range(T):
            y = (5 * y + (1 if y % 4 == 3 else 3)) // 4; ys.append(y)
        if any(v % 2 == 0 for v in ys[:-1]): continue
        from fractions import Fraction as Fr
        xi = Fr(ys[T]) * Fr(4, 5) ** T
        for t in range(0, T - 25):
            a = xi * Fr(5, 4) ** t
            f = (a / 4) - math.floor(a / 4)
            checks += 1
            if Fr(2, 5) < f < Fr(3, 5): bad += 1
            closest = min(closest, abs(float(f) - 0.5))
    return checks, bad, closest

def CTRL():
    P('=== CTRL.1 B_5: does every odd residue expand, and is there really no gap? ===')
    for y in range(1, 200, 2):
        z = (5 * y + 1) // 2
        nxt = (z + 1) // 2 if z % 2 else z // 2
        assert nxt == (5 * y + (1 if y % 4 == 3 else 3)) // 4
    P('  checked y < 200: odd y -> (5y+1)/4 (y = 3 mod 4) or (5y+3)/4 (y = 1 mod 4). Every odd y expands by 5/4: the brief is right.')
    P('  But a RELAY needs the next value odd too, and that is a 2-adic condition (2 of the 4 odd residues mod 8).')
    P('  Tail sum: y_t = a_t + d_t with a_t = (5/4)^t xi, d_t = -sum_r (4/5)^r c_{t+r}/5, c in {1, 3}, so d in [-3, -1];')
    P('  y = 1 mod 4 (c = 3): a mod 4 in [12/5, 4];  y = 3 mod 4 (c = 1): a mod 4 in [0, 8/5].  Forbidden: {a/4} in (2/5, 3/5).')
    P('  So B_5 HAS a gap, of width 1/5, and lam * rho = (5/4)(4/5) = 1: critical, exactly like B_{3,2}.')
    checks, bad, closest = B5_check()
    P(f'  exact check on random finite B_5 relays (Fractions): {checks} (t, relay) pairs, {bad} violations, closest |{{a/4}} - 1/2| = {closest:.3f} (forbidden half-width 0.100)')
    assert bad == 0
    P('')
    P('=== CTRL.2 generic tubes: frac(lam^t xi / M) not in (a/D, b/D), engine U, block [64, 128] ===')
    tests = [
        ('B_{3,2} (9/8, cut 1/9) critical', dict(p=9, q=8, M=8, D=9, a=4, b=5), 3000),
        ('B_5 (5/4, cut 1/5) critical', dict(p=5, q=4, M=4, D=5, a=2, b=3), 3000),
        ('brief supercritical (5/4, cut 1/15) lam rho = 7/6', dict(p=5, q=4, M=1, D=15, a=7, b=8), 60),
        ('supercritical (9/8, cut 1/18) lam rho = 17/16', dict(p=9, q=8, M=8, D=18, a=8, b=9), 120),
        ('subcritical (9/8, cut 2/9) lam rho = 7/8', dict(p=9, q=8, M=8, D=9, a=3, b=5), 3000),
        ('subcritical (5/4, cut 2/5) lam rho = 3/4', dict(p=5, q=4, M=4, D=5, a=1, b=3), 3000),
    ]
    for name, kw, T in tests:
        hist = []
        def rec(t, pieces, Pm):
            if t in (0, 5, 10, 20, 40, 60, 80, 100, 120): hist.append((t, len(pieces)))
        t0 = time.time()
        r = run_U(64, 128, T, record=rec, **kw)
        P(f'  {name}: extinct at {r[0]}, peak {r[1]}, left {r[2]} ({time.time() - t0:.1f}s); pieces ' + ', '.join(f't={t}:{n}' for t, n in hist))
    P('  supercritical: pieces grow like (lam rho)^t and never die; subcritical: dead within a few dozen steps;')
    P('  critical: slow random walk to extinction.')
    P('')
    P('=== CTRL.3 3x+1, ghosts, halving, base 4/5, 76/5, 251/13 ===')
    P('  3x+1 (u = x + 1, u -> 3u/2): d = 0, so the tube is a single point per residue (rho = 0): killed by the 2-adic pin.')
    P('  -5, -9: u = 2, -2 are the fixed points of round(9u/8), xi = 0: outside every block [A, B] with A > 0.')
    P('  -1, -17: leave the relay (-1 -> 0 by L\'; -17 -> -18), so they never enter the tube.')
    P('  plain halving: no long steps, no tube. Base 4 / base 5: no relay structure; n/a.')
    P('  76/5, 251/13: 3x+1 rational cycles. Closed orbits have no expanding infinite relay, so xi is not defined for')
    P('  them and the tube says nothing (correctly: the tube is about runaways, not about loops).')
    dump('CTRL.txt')

# ---------------------------------------------------------------- E2.5: where the random-phase model goes wrong
def E2b(A=512, B=1024, TMAX=11876):
    from tube289 import _le
    from fractions import Fraction as Fr
    P(f'=== E2.5 [{A}, {B}]: removal fraction and edge clipping by age, exact (t <= {TMAX}) ===')
    tot_str = Fr(0); tot_rem = Fr(0)
    clip = {}; seen = {}
    pieces = [(9 * A, 1, 9 * B, 1)]
    for t in range(TMAX + 1):
        before = Fr(0); after = Fr(0); new = []
        for XL, dL, XR, dR in pieces:
            num, den = width(XL, dL, XR, dR); before += Fr(num, den)
            for X, d, side in ((XL, dL, 'L'), (XR, dR, 'R')):
                k = _floor(X, d)
                inside = (X > (9 * k + 4) << (3 * d)) and (X < (9 * k + 5) << (3 * d))
                key = (min(d, 6), side)
                seen[key] = seen.get(key, 0) + 1
                if inside: clip[key] = clip.get(key, 0) + 1
            kL = _floor(XL, dL); kR = _floor(XR, dR); cX, cd = XL, dL
            for k in range(kL - 1, kR + 1):
                lo = 9 * k + 4; hi = 9 * k + 5
                if _le(hi, 0, cX, cd) or _le(XR, dR, lo, 0): continue
                if _le(cX, cd, lo, 0): new.append((cX, cd, lo, 0))
                cX, cd = hi, 0
                if not _le(cX, cd, XR, dR): break
            if _le(cX, cd, XR, dR): new.append((cX, cd, XR, dR))
        for pc in new:
            num, den = width(*pc); after += Fr(num, den)
        if t >= 1:
            tot_str += before; tot_rem += before - after
        pieces = [(9 * a, b + 1, 9 * c, d + 1) for a, b, c, d in new]
        if not pieces: break
        if t % 2000 == 0 and t:
            P(f'  t = {t}: removed / stretched so far = {float(tot_rem / tot_str):.6f} (uniform phases: 1/9 = {1 / 9:.6f})')
    P(f'  final (t = {t}): removed / stretched = {float(tot_rem / tot_str):.6f}  vs 1/9 = {1 / 9:.6f}')
    P('  edge-in-gap rate by edge age d at the moment of cutting (age 6 = 6+):')
    for d in range(1, 7):
        for side in ('L', 'R'):
            key = (d, side)
            if seen.get(key):
                n = 8 ** d if d <= 4 else None
                grid = (sum(1 for j in range(8 ** d) if Fr(4, 9) < Fr(j, 8 ** d) < Fr(5, 9)) / 8 ** d) if d <= 4 else None
                P(f'    age {d} {side}: {clip.get(key, 0)}/{seen[key]} = {clip.get(key, 0) / seen[key]:.5f}'
                  + (f'   (lattice 1/8^{d} prediction {grid:.5f})' if grid is not None else ''))
    dump('E2b.txt')

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'block': block(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    else: {'P0': P0, 'E2': E2, 'E2b': E2b, 'E3': E3, 'CTRL': CTRL}[m]()

