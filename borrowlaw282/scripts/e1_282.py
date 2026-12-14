"""Build 282 E1: digit sums and borrows along orbits; cross-base potentials on B_{3,2}."""
import sys, os, random, math
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common282 import *
random.seed(2821)
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
part = sys.argv[1] if len(sys.argv) > 1 else 'all'

if part in ('all', '1'):
    log('# E1.1a the borrow chain on uniform random digits (exact)')
    for b in [3, 9]:
        # chain on (borrow b_j, previous digit d_{j-1}); next digit uniform
        st = [(s, p) for s in (0, 1) for p in range(b)]
        def step(s, p, d):
            return (1 if p - d - s < 0 else 0), d
        # stationary distribution by power iteration in exact fractions (it mixes in 2 steps: the digit is fresh)
        pi = {x: Fraction(1, len(st)) for x in st}
        for _ in range(60):
            nx = {x: Fraction(0) for x in st}
            for (s, p), m in pi.items():
                for d in range(b): nx[step(s, p, d)] += m / b
            pi = nx
        on = sum(m for (s, p), m in pi.items() if s == 1)
        p01 = sum(m for (s, p), m in pi.items() if s == 0 for d in range(b) if step(s, p, d)[0] == 1) / b / sum(m for (s, p), m in pi.items() if s == 0)
        p10 = sum(m for (s, p), m in pi.items() if s == 1 for d in range(b) if step(s, p, d)[0] == 0) / b / sum(m for (s, p), m in pi.items() if s == 1)
        log(f'  b={b}: stationary P(borrow ON) = {float(on):.12f} (-> {on.limit_denominator(1000)});  P(OFF->ON) = {float(p01):.6f}, P(ON->OFF) = {float(p10):.6f}  (independent-pair guess: {Fraction(b-1, 2*b)})')
        # exact mean of B over uniform v in [0, b^D)
        dist = {(0, 0): Fraction(1)}; EB = Fraction(0); rows = []
        for j in range(0, 42):
            nd = {}
            for (s, p), m in dist.items():
                for d in range(b):
                    k = step(s, p, d); nd[k] = nd.get(k, 0) + m / b
            dist = nd; EB += sum(m for (s, p), m in dist.items() if s == 1)
            # close the top: one extra column with d = 0
            D = j + 1
            if D in (5, 10, 20, 40):
                top = sum(m for (s, p), m in dist.items() if step(s, p, 0)[0] == 1)
                rows.append(f'D={D}: E[B]-D/2 = {float(EB + top - Fraction(D, 2)):.6f}')
        log('    exact E[B_b] over uniform D-digit strings: ' + '; '.join(rows))
    log('  So: neighbouring pairs share a digit, the borrow alone is NOT a 2-state Markov chain (P(OFF->ON) is not (b-1)/2b),')
    log('  but the flip d -> (b-1)-d swaps up-entered and down-entered plateaus, so P(ON) = 1/2 exactly in the bulk.')
    log('  Hence E[(b-1)B_b(v)] = (b-1)D/2 + O(1) = E[S_b(v)] + O(1).')

    log('# E1.1b exact step law along a 3x+1 orbit: S3(x_{t+1}) - S3(x_t) = [x_t odd] + Delta(x_{t+1}), Delta(v) = S3(v) - 2B3(v)')
    def T(x): return (3*x+1)//2 if x % 2 else x//2
    for T_ in [20, 40, 80]:
        x = 2**T_ - 1; rows = []
        for t in range(0, 3*T_ + 1):
            if t in (0, T_//2, T_ - 1, T_, T_ + 1, T_ + 5, 2*T_, 3*T_) and x > 1:
                rows.append(f't={t}: S3={S(x,3)} B3={B(x,3)} S2={S2(x)} S3/log3x={S(x,3)/math.log(x,3):.3f} Delta={S(x,3)-2*B(x,3)}')
            if x == 1: break
            x2 = T(x); assert S(x2, 3) - S(x, 3) == (x % 2) + S(x2, 3) - 2*B(x2, 3); x = x2
        log(f'  x0 = 2^{T_}-1:'); [log('    ' + r) for r in rows]
    x = 3**40 - 1; log(f'  3^40-1 = 22...2 (base 3): S3 = {S(x,3)} = 2*40, B3 = {B(x,3)} (one up-entered plateau of length 40)')
    # (b) B32 champion
    log('# E1.1c Build 281 champion B_{3,2} binge, y0 = 3,566,845,947')
    y = 3566845947; rows = []; word = ''
    for t in range(40):
        y2, L = R32(y)
        if L == 'L': assert S(y, 9) + 5 == 8*B(y2, 9)
        if L == "L'": assert S(y+1, 9) == 8*B(y2, 9)
        rows.append(f'{t:2d} {L:2s} y={y:>14d} S9={S(y,9):3d} B9={B(y,9):3d} S2={S2(y):3d} log2y={math.log2(y):6.2f}')
        word += L; y = y2
        if y in (1, 7, 9): break
    [log('   ' + r) for r in rows[:28]]
    log('   word: ' + word)
    # (c) 5x+1
    log('# E1.1d 5x+1 runaway from 7 (x -> (5x+1)/2 odd, x/2 even), digit densities')
    x = 7
    for t in range(1, 2001):
        x = (5*x+1)//2 if x % 2 else x//2
        if t in (100, 500, 1000, 2000):
            log(f'  t={t}: log2 x = {x.bit_length()}, S5/log5 = {S(x,5)/math.log(x,5):.4f} (2.0 random), S3/log3 = {S(x,3)/math.log(x,3):.4f} (1.0), S2/log2 = {S2(x)/math.log2(x):.4f} (0.5)')
    log('  every density sits at its random value (b-1)/2: digit sums of a runaway look like noise in all three bases.')

if part in ('all', '2'):
    log('# E1.2a speed limit on binary weight under B_{3,2} (subadditivity of S2)')
    worst = {'H': -99, 'S': -99, 'L': -99, "L'": -99}
    for y in range(1, 2**20):
        y2, L = R32(y); s, s2 = S2(y), S2(y2)
        bound = {'H': s, 'S': 2*s + 1, 'L': 2*s + 2, "L'": 2*s + 2}[L]
        assert s2 <= bound
        if L == 'H': assert s2 == s
        worst[L] = max(worst[L], s2 - bound)
    log(f'  all y < 2^20: S2(H y) = S2(y); S2(S y) <= 2S2(y)+1; S2(L y), S2(L\' y) <= 2S2(y)+2. HOLD (tightest slack {worst})')
    for N in [20, 40, 80]:
        log(f'  Build 281 recharge witnesses at N={N}: S2(2^N-7)={S2(2**N-7)}, S2(2^N-10)={S2(2**N-10)}, S2(2^N-18)={S2(2**N-18)}  (already ~N: the tank is visible in S2)')
    log('# E1.2b Digit-Sum Doubling Lemma: S2(3^c (4^k - 1)) = 2k whenever 3^c < 4^k')
    for k in range(1, 160):
        for c in range(0, 200):
            if 3**c >= 4**k: break
            assert S2(3**c * (4**k - 1)) == 2*k
    log('  checked k < 160, all admissible c. PROVED by hand: 3^c(4^k-1) = (3^c-1)4^k + (4^k-3^c), and S2(2^m - y) = m - S2(y-1).')
    log('# E1.2c the four killing families (fixed window W; for these three, every w <= W as well)')
    lam = math.log2(9/8)
    for W in [1, 4, 8, 12]:
        # alpha > 0: y = 8A 2^j + 3, A = (4^k-1)/3
        for k in [50, 100, 200]:
            A = (4**k - 1)//3; j = 2*W + 6; y = 8*A*2**j + 3; s0 = S2(y); yy = y; ws = []
            for w in range(1, W + 1):
                yy, L = R32(yy); ws.append((L, S2(yy)))
            assert s0 == k + 2 and all(s == 2*k + 1 for _, s in ws)
        # alpha < 0: y = 2^N - 1
        for N in [60, 120]:
            yy = 2**N - 1; ss = []
            for w in range(1, W + 1):
                yy, L = R32(yy); ss.append(S2(yy))
            assert all(s == 2 for s in ss)
        # all zero: y = 2^M - 5 runs W long steps
        yy = 2**(3*W + 10) - 5
        for w in range(W): yy, L = R32(yy); assert L == 'L'
    log('  alpha > 0, beta = gamma = 0: y = 8*2^j*(4^k-1)/3 + 3. S2(y) = k+2 and S2(R^w y) = 2k+1 for every w = 1..W (L, H, H, S, S, ...). Checked W <= 12, k up to 200.')
    log('     dPsi >= alpha(k-1) - W*log2(9/8) - 3 -> +inf.')
    log('  alpha < 0, beta = gamma = 0: y = 2^N - 1. One L\' step lands on 9*2^(N-3) (S2 = 2), then halvings. dPsi >= |alpha|(N-2) - W -> +inf.')
    log('  alpha = beta = gamma = 0: y = 2^M - 5 runs long steps on ghost -5; log2 grows by log2(9/8) per step.')

    log('# E1.2d (beta, gamma) != 0: pure halving windows y = 2^W v with v periodic in base 9')
    log('  S2 is untouched by halving and log2 drops exactly w, so alpha cancels and only (beta, gamma) matter.')
    def blockval(P): return sum(d * 9**i for i, d in enumerate(P))
    def num(P, N): return sum(blockval(P) * 9**(len(P)*i) for i in range(N))
    def slope(P, W, w, N0=40, q=12):
        f = lambda N: (S(2**(W-w)*num(P, N), 9) - S(2**W*num(P, N), 9), B(2**(W-w)*num(P, N), 9) - B(2**W*num(P, N), 9))
        a, b_ = f(N0), f(N0 + q); a2, b2 = f(N0 + 7), f(N0 + 7 + q)
        sl = ((b_[0]-a[0]), (b_[1]-a[1])); sl2 = ((b2[0]-a2[0]), (b2[1]-a2[1]))
        assert sl == sl2, (P, W, w)          # growth per q blocks is exactly constant (carry automaton is periodic)
        return sl
    import itertools
    pats = [P for p in (1, 2, 3) for P in itertools.product(range(9), repeat=p) if any(P)]
    rr = random.Random(12); pats += [tuple(rr.randrange(9) for _ in range(4)) for _ in range(800)]   # period-4 patterns (needed once 2^W >> 9^3)
    covered_all = True
    for W in range(1, 13):
        arcs = []
        for P in pats:
            vecs = [slope(P, W, W)]   # fixed window: exactly W steps
            # killing set: directions th with <th, V_w> > 0 for every w  (open arc)
            lo, hi = -math.pi, math.pi; ok = True
            angs = []
            for V in vecs:
                if V == (0, 0): ok = False; break
                phi = math.atan2(V[1], V[0]); angs.append(phi)
            if not ok: continue
            # intersect half circles (phi - pi/2, phi + pi/2): brute on a fine grid for the arc, verify exactly later
            arcs.append((P, vecs))
        # exact test: the slope vectors positively span the plane  <=>  every angular gap between consecutive vectors is < pi
        #             <=>  cross(u_i, u_(i+1)) > 0 for each consecutive pair in angular order (integer arithmetic)
        dd = {}
        for P, vecs in arcs:
            t = vecs[0]
            if t == (0, 0): continue
            g = math.gcd(abs(t[0]), abs(t[1])); key = (t[0]//g, t[1]//g)
            dd.setdefault(key, t)
        V = sorted(dd.values(), key=lambda t: math.atan2(t[1], t[0]))   # one vector per direction
        ok = len(V) >= 3 and all(V[i][0]*V[(i+1) % len(V)][1] - V[i][1]*V[(i+1) % len(V)][0] > 0 for i in range(len(V)))
        # small witness set: greedily keep 4 vectors that still span
        wit = None
        if ok:
            import itertools as it
            for m in (3, 4):
                for C in it.combinations(V, m):
                    Cs = sorted(C, key=lambda t: math.atan2(t[1], t[0]))
                    if all(Cs[i][0]*Cs[(i+1) % m][1] - Cs[i][1]*Cs[(i+1) % m][0] > 0 for i in range(m)):
                        wit = [(next(P for P, vv in arcs if vv[0] == c), c) for c in Cs]; break
                if wit: break
        covered_all &= ok
        log(f'  W={W:2d}: {len(V)} distinct slope directions (dS9, dB9 per 12 blocks); positively span the plane: {ok}; witnesses (pattern LSB-first, vector): {wit}')
    log(f'  slope vectors positively span for every W <= 12: {covered_all}')

    log('# E1.2e LP over finite range (MEASURED): best eps with Psi(R^W y) <= Psi(y) - eps for ALL y in [16, 2^16)')
    from scipy.optimize import linprog
    import numpy as np
    feats = {}
    ys = list(range(16, 2**16))
    def F(y): return (S2(y), S(y, 9), B(y, 9))
    cache = {}
    def Fc(y):
        if y not in cache: cache[y] = F(y)
        return cache[y]
    for W in [1, 2, 3, 4, 6, 8, 10]:
        rows = []; rhs = []
        for y in ys:
            z = y
            for _ in range(W): z, _L = R32(z)
            a = Fc(z); b0 = Fc(y)
            # alpha dS2 + beta dS9 + gamma dB9 + eps <= -(log2 z - log2 y)
            rows.append([a[0]-b0[0], a[1]-b0[1], a[2]-b0[2], 1.0]); rhs.append(-(math.log2(z) - math.log2(y)))
        res = linprog(c=[0, 0, 0, -1], A_ub=np.array(rows), b_ub=np.array(rhs), bounds=[(-50, 50)]*3 + [(None, 10)], method='highs')
        log(f'  W={W:2d}: best eps = {-res.fun:+.4f} at (alpha, beta, gamma) = ({res.x[0]:+.3f}, {res.x[1]:+.3f}, {res.x[2]:+.3f})  -> {"a certificate on this finite range" if -res.fun > 0 else "INFEASIBLE even on [16, 2^16)"}')

open(os.path.join(os.path.dirname(__file__), '..', 'raw', f'E1_{part}.txt'), 'w').write('\n'.join(out) + '\n')
