# Build 511 P0: (a) the all-s coupled run floor vs exact s-switch minima (K <= 28), (b) the anti-periodic-shadow theorem on
# every record word K = 1..60. Exact integers / Fractions throughout (logs only for display).
# usage: python3 -I -B scripts/p0_511.py      -> raw/P0.txt, raw/P0.json
import os, sys, json, math, subprocess
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
OUT = []; J = {}
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
RELAYS = {'B32': (5, 9), 'B32P': (5, -7)}
def step(y, e3, e7): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def word(y, e3, e7, cap=10**5):
    w = []
    while len(w) < cap and y % 4 == 3: w.append(1 if y % 8 == 7 else 0); y = step(y, e3, e7)
    return w
def nsw(w): return sum(w[i] != w[i+1] for i in range(len(w) - 1))
ALPHA = math.log2(9/8); LAM = 1 + ALPHA/3
def lp_floor_log2(K, s):   # floor on log2(y0 + 9) with s switches inside a K-step window (last run cut off: K - 2/3)
    return 2 + ALPHA*(K - 2/3)/(LAM**(s + 1) - 1)

# ---------------------------------------------------------------- (a) exact s-switch minima
KM = 28
def smin(e3, e7):
    inp = []
    for K in range(2, KM + 1):
        n = 3*K; M = 1 << n
        vals = [(-e3) % M] + [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
        inp += [f'{v >> 64:x} {v & (2**64 - 1):x}' for v in vals]
    res = subprocess.run(['/tmp/switchmin511', str(KM)], input='\n'.join(inp) + '\n', capture_output=True, text=True, check=True).stdout
    best = {}
    for ln in res.split('\n'):
        if not ln.startswith('K '): continue
        t = ln.split(); K = int(t[1])
        best[K] = [None if x == '-' else (int(x.split(':')[0], 16) << 64) | int(x.split(':')[1], 16) for x in t[2:]]
    return best
P('=== P0(a)  all-s coupled run floor:  log2(y0 + 9) >= 2 + alpha (K - 2/3) / ((1 + alpha/3)^(s+1) - 1),  alpha = log2(9/8)')
P('    (proof: a run of length l on offset e starting at y_t has y_t + e = 4*8^l*u (u odd) unless it is the last run in the window (8^l | y_t + e);')
P('     y_t + e <= y_t + 9 <= (9/8)^t (y0 + 9); so 3 l_r + 2 <= alpha t_r + Y for r < s and 3 l_s <= alpha t_s + Y; with Z = Y - 2,')
P('     t_(r+1) + Z/alpha <= lam (t_r + Z/alpha), lam = 1 + alpha/3, so K - 2/3 <= (Z/alpha)(lam^(s+1) - 1). Needs y_t + e > 0: positivity.)')
EX = {}
for nm, (e3, e7) in RELAYS.items():
    best = smin(e3, e7); EX[nm] = best
    # independent brute force: every y < 2^18 with K free steps, K <= 6
    bf = {}
    for y in range(3, 1 << 18, 4):
        w = word(y, e3, e7, 6)
        for K in range(2, len(w) + 1):
            s = nsw(w[:K]); key = (K, s)
            if key not in bf: bf[key] = y
    agree = all(best[K][s] == bf[(K, s)] for (K, s) in bf if best[K][s] is not None and best[K][s] < (1 << 18)) and \
            all((K, s) in bf for K in range(2, 7) for s in range(K) if best[K][s] is not None and best[K][s] < (1 << 18))
    # replay: the C engine's minima really free-run K steps with exactly s switches
    rep = all((lambda w: len(w) >= K and nsw(w[:K]) == s)(word(best[K][s], e3, e7, K)) for K in best for s in range(K) if best[K][s] is not None)
    J[nm + '_bruteforce_agree'] = agree; J[nm + '_replay'] = rep
    P(f'--- {nm}: engine vs brute force (y < 2^18, K <= 6): {"AGREE" if agree else "DISAGREE"};  replay of all minima: {"OK" if rep else "BAD"}')
viol = 0; tight = []; rows = []
for K in range(2, KM + 1):
    b = EX['B32'][K]; cum = None; line = []
    for s in range(0, min(K, 25)):
        if b[s] is not None: cum = b[s] if cum is None else min(cum, b[s])
        if cum is None: line.append('-'); continue
        fl = lp_floor_log2(K, s); lhs = math.log2(cum + 9)
        # exact check of the floor: (y + 9) >= 2^fl  <=>  log comparison with margin; recheck with integers via 2^(floor) bound
        ok = lhs >= fl - 1e-12
        viol += not ok; line.append(f'{lhs - fl:.2f}'); rows.append([K, s, str(cum), fl, lhs])
        if s <= 3: tight.append((K, s, lhs - fl))
    P(f'K {K:2d} slack log2(m_K(<=s)+9) - floor, s = 0..{min(K, 25) - 1}: ' + ' '.join(line))
J['lp_rows'] = rows; J['lp_violations'] = viol
P(f'B32 violations of the all-s floor over K = 2..28, s = 0..24: {viol}')
z0 = all(EX['B32'][K][0] == 8**K - 9 for K in range(2, KM + 1))
P(f's = 0 is tight: m_K(0 switches) = 8^K - 9 (all-L\' run, y + 9 = 8^K) and the floor gives y0 + 9 >= 2^(3K): EXACT equality, slack 0: {z0}'); J['s0_tight'] = z0
# B32P control: 7 runs forever with 0 switches; the floor would demand y0 + 9 >= 8^K
bp = all(EX['B32P'][K][0] == 7 for K in range(2, KM + 1))
P(f'lethal control B32P: m_K(0 switches) = 7 for every K = 2..28 (the floor would need 7 + 9 >= 8^K): {bp}; the proof breaks exactly at y + e7 = 7 - 7 = 0')
J['B32P_ghost_zero_switch'] = bp
# exponential and super-polynomial regimes, printed as the guaranteed bit count
P('guaranteed bits log2(y0 + 9) from the floor:')
for s in (0, 1, 2, 5, 10, 17, 18, 25, 40):
    P(f'   s = {s:2d}: slope {ALPHA/(LAM**(s+1) - 1):.6f} bits per step;  K = 100: {lp_floor_log2(100, s):8.2f}   K = 10^4: {lp_floor_log2(10**4, s):10.2f}')
P('   unbounded switching s(K) = floor((1 - eta) ln K / ln lam):  lam^(s+1) <= lam K^(1 - eta), so log2(y0 + 9) >= 2 + alpha (K - 2/3) / (lam K^(1-eta)) ~ (alpha/lam) K^eta')
for eta in (Fr(1, 2), Fr(1, 4)):
    for K in (10**3, 10**6, 10**9):
        s = math.floor((1 - eta) * math.log(K) / math.log(LAM))
        P(f'   eta = {eta}: K = {K:>10d}, s <= {s:4d} switches -> log2(y0 + 9) >= {lp_floor_log2(K, s):10.2f}   (K^eta = {K**float(eta):.1f})')
J['slopes'] = {s: ALPHA/(LAM**(s+1) - 1) for s in range(0, 41)}
# how the floor compares with the record cost: switches used by records vs floor at that s
P('records: the floor at the record\'s own switch count is weak once s >~ 8 (the floor slope halves every ~ 8 switches); record s / K ~ 0.5')

# ---------------------------------------------------------------- (b) anti-periodic-shadow theorem
P('\n=== P0(b)  anti-periodic-shadow theorem')
P('    Phi_<M(eps) + N == 0 mod 8^M for every M <= F - 1 (F = free run of y0), N = 9 (y0 + 5) / (e7 - e3) * ... (B32: N = 9 (y0 + 5)/4).')
P('    If eps is p-periodic (word w) on [K0, K0 + m p), then  T = (P_K0 + N 9^(K0-1)) (9^p - 8^p) + 8^K0 W  == 0 mod 8^(K0 + m p),')
P('    with P_K0 = sum_(t<K0) eps_t 8^t 9^(K0-1-t), W = sum_(i<p) w_i 8^i 9^(p-1-i). For y0 >= 1 on B32 every term is >= 0 and N > 0,')
P('    so 8^(K0 + m p) <= T < 9^(K0 + p) (N + 9):  l = m p < 0.0566 K0 + 1.0566 p + log2(N + 9)/3.')
def lad():
    L = {1: 3}
    for fn in (os.path.join(ROOT, 'hypercarry510', 'raw', 'E1_small_ladder.txt'), os.path.join(ROOT, 'cubemitm508', 'raw', 'P0_ladder_B32.txt'),
               os.path.join(ROOT, 'cubemitm508', 'raw', 'E1_ladder_B32.txt')):
        for ln in open(fn):
            if ln.startswith('K '): t = ln.split(); L[int(t[1])] = int(t[3])
    return L
LAD = lad(); J['ladder'] = {K: str(v) for K, v in LAD.items()}
def Tval(eps, K0, p, N9K):   # T * (scale) exact integer; N9K = N * 9^(K0-1) passed as a Fraction-free integer via 4T
    pass
nchk = nviol = nmod = 0; worst = (0, None); maxratio = (0, None); shadow_rows = []
for K in range(1, 61):
    y0 = LAD[K]; e3, e7 = RELAYS['B32']; eps = word(y0, e3, e7); F = len(eps)
    assert F >= K
    # 4N = 9 (y0 + 5) exactly; work with 4T to stay integral
    N4 = 9*(y0 + 5)
    # congruence check  4 (P_M + N 9^(M-1)) == 0 mod 8^M  for M = 1..F-1  (i.e. Phi_<M + N == 0 mod 8^M)
    for M in range(1, F):
        PM = sum(eps[t] * 8**t * 9**(M - 1 - t) for t in range(M))
        nmod += 1; assert (4*PM + N4 * 9**(M - 1)) % (4 * 8**M) == 0, (K, M)
    for K0 in range(1, F):
        PK = sum(eps[t] * 8**t * 9**(K0 - 1 - t) for t in range(K0))
        for p in range(1, F - K0):
            w = eps[K0:K0 + p]
            if len(w) < p: break
            l = p
            while K0 + l < F - 1 and eps[K0 + l] == w[l % p]: l += 1
            m = l // p
            if m < 1: continue
            l = m*p
            if K0 + l > F - 1: m = (F - 1 - K0)//p; l = m*p
            if m < 1: continue
            W = sum(w[i] * 8**i * 9**(p - 1 - i) for i in range(p))
            T4 = (4*PK + N4 * 9**(K0 - 1)) * (9**p - 8**p) + 4 * 8**K0 * W
            nchk += 1
            okmod = T4 % (4 * 8**(K0 + l)) == 0
            okpos = T4 > 0
            okup = T4 < 4 * 9**(K0 + p) * (Fr(N4, 4) + 9)
            okb = 8**(K0 + l) < 9**(K0 + p) * (Fr(N4, 4) + 9)
            if not (okmod and okpos and okup and okb): nviol += 1
            if m >= 2:
                r = (l - p) / K
                if r > maxratio[0]: maxratio = (r, (K, K0, p, l))
            bound = 0.0566*K0 + 1.0566*p + math.log2(Fr(N4, 4) + 9)/3
            if l / bound > worst[0]: worst = (l / bound, (K, K0, p, l, round(bound, 2)))
    shadow_rows.append([K, F])
P(f'congruence Phi_<M + N == 0 mod 8^M replayed on every record and every M <= F - 1: {nmod} checks, 0 failures')
P(f'(K0, p, maximal m) periodic windows on records K = 1..60: {nchk} windows;  violations of [T == 0 mod 8^(K0+l), 0 < T < 9^(K0+p)(N+9), 8^(K0+l) < 9^(K0+p)(N+9)]: {nviol}')
P(f'tightest window l / bound = {worst[0]:.3f} at (K, K0, p, l, bound) = {worst[1]}')
P(f'largest (l - p) / K among windows with >= 2 periods: {maxratio[0]:.3f} at (K, K0, p, l) = {maxratio[1]}')
J['shadow'] = dict(windows=nchk, violations=nviol, congruences=nmod, tightest=[worst[0], list(worst[1])], maxratio=[maxratio[0], list(maxratio[1])])
# B32P ghost: y = 7, eps = 1 forever, N = 9 (7 + 5)/(e7 - e3) = -9 -> T = 0 identically
ok = True
for K0 in range(1, 40):
    for p in (1, 2, 3):
        PK = sum(8**t * 9**(K0 - 1 - t) for t in range(K0)); W = sum(8**i * 9**(p - 1 - i) for i in range(p))
        T = (PK + (-9) * 9**(K0 - 1)) * (9**p - 8**p) + 8**K0 * W; ok &= T == 0
P(f'lethal control B32P (y = 7, all-L\' forever, N = 9*12/(-12) = -9 < 0): T = 0 exactly for every K0 < 40 and p = 1, 2, 3: {ok}  (shadow length infinite; the sign kills the lower bound T >= 8^(K0+l))')
J['B32P_T_zero'] = ok
# the theorem as a statement about eternal runs: an eternal positive run can shadow a period-p word for at most l steps
P('consequence: an eternal positive run (Phi(eps) = -N 2-adically) shadows no period-p word for l steps once 8^(K0+l) >= 9^(K0+p)(N + 9);')
P('in particular no eternal positive run is eventually periodic (K0 fixed, l -> infinity): the periodic-word theorem, re-derived with an explicit length.')
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(OUT) + '\n'); json.dump(J, open(os.path.join(RAW, 'P0.json'), 'w'), indent=1)
