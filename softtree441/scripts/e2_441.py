# Build 441 E2: the exact tie-tube automaton for TWIN98, f(z) = (9z + d)/8, d = -z mod 8 in {-3..4}.
# e_t = f^t(z0+1) - f^t(z0). Tie Xi(z0) = Xi(z0+1) <=> e_t <= 7 forever.
# usage: e2_441.py SWEEPFILE_1e7 [SWEEPFILE_1e9] OUT
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 40
def d(z):
    r = (-z) % 8
    return r - 8 if r > 4 else r
def f(z): return (9 * z + d(z)) // 8
out = []
def say(s): out.append(s); print(s, flush=True)
args = sys.argv[1:]; OUT = args[-1]; sweeps = args[:-1]

# A. the step law is a finite residue fact: f(z+e) - f(z) = (9e + d(z+e) - d(z))/8 depends on z mod 8 only
law = {}; okA = True
for e in range(1, 8):
    ups = []
    for r in range(8):
        de = (9 * e + d(r + e) - d(r))
        assert de % 8 == 0
        step = de // 8 - e
        okA &= step in (0, 1)
        if step == 1: ups.append(d(r))
    law[e] = sorted(ups)
    okA &= (law[e] == [x for x in range(-3, 5) if x <= e - 4])
say(f'E2.A step law (exhaustive over the 8 residues, so PROVED): for 1 <= e <= 7, e -> e + 1 iff d(z) <= e - 4, else e stays: {okA}')
say('   step-up letters per level: ' + ', '.join(f'e={e}: {law[e]} ({len(law[e])}/8)' for e in range(1, 8)))
# also e = 8 always moves up at least one (finite check) -> once past 7 the gap never returns
ok8 = all((9 * e + d(r + e) - d(r)) // 8 >= e + 1 for e in range(8, 64) for r in range(8))
say(f'   for 8 <= e < 64: f(z+e) - f(z) >= e + 1 on every residue (finite check): {ok8}; and 9e/8 - 7/8 >= e + 1 for e >= 15, so it holds for every e >= 8 (PROVED)')

# B. letters of z0 mod 8^k are a bijection onto words of length k, so the survivor count is a word count
def survivors(T):
    v = [0] * 9; v[1] = 1; hist = [1]
    for _ in range(T):
        w = [0] * 9
        for e in range(1, 8):
            w[e] += v[e] * (8 - e); w[e + 1] += v[e] * e
        w[8] = 0; v = w; hist.append(sum(v[1:8]))
    return hist
N = survivors(60)
say(f'E2.B survivors: number of residues z0 mod 8^T with e_t <= 7 for all t <= T (exact word count): ' + ', '.join(f'T={T}: {N[T]}' for T in range(0, 11)))
# exact closed form: P(T) = N_T / 8^T = sum_{e=1}^7 c_e ((8-e)/8)^T, solve for c_e from T = 0..6
rates = [F(8 - e, 8) for e in range(1, 8)]
import sympy
M = sympy.Matrix([[sympy.Rational(r.numerator, r.denominator) ** T for r in rates] for T in range(7)])
rhs = sympy.Matrix([sympy.Rational(N[T], 8 ** T) for T in range(7)])
c = M.LUsolve(rhs)
okC = all(sum(c[i] * sympy.Rational(rates[i].numerator, rates[i].denominator) ** T for i in range(7)) == sympy.Rational(N[T], 8 ** T) for T in range(61))
say(f'   closed form P(T) = sum c_e ((8 - e)/8)^T with c = {list(c)}; matches the word count for every T <= 60: {okC}')
say(f'   so the tie set has density P(T) ~ {c[0]} (7/8)^T -> 0, but the 8-adic tie set is uncountable (stay at level 1 forever = avoid letter -3: 7^T classes, dimension log 7 / log 8 = {mp.nstr(mp.log(7) / mp.log(8), 6)})')
def P(T): return float(sum(c[i] * sympy.Rational(rates[i].numerator, rates[i].denominator) ** T for i in range(7)))

# C. integer ties: the fixed block [-4, 3] gives Xi = 0 for every member, so all neighbour pairs inside it tie (positive control)
fix = [z for z in range(-50, 51) if f(z) == z]
ties_neg = []
for z0 in range(-100000, 4):
    a, b, t = z0, z0 + 1, 0
    while b - a <= 7 and t < 3000: a, b, t = f(a), f(b), t + 1
    if t >= 3000: ties_neg.append(z0)
say(f'E2.C fixed points {fix}; pairs (z0, z0+1) with z0 in [-10^5, 3] that never escape in 3000 steps: {ties_neg[:20]}{" ..." if len(ties_neg) > 20 else ""} (count {len(ties_neg)})')
say('   these are the PROVED ties: both members fixed (Xi = 0), or both falling into the fixed block; every z0 >= 4 pair is OPEN')

# D. sweep versus the exact law
for sf in sweeps:
    hist = {}; recs = []; mx = None
    for line in open(sf):
        p = line.split()
        if p[0] == 'hist': hist[int(p[1])] = int(p[2])
        if p[0] == 'record': recs.append((int(p[1]), int(p[2])))
        if p[0] == 'max': mx = int(p[1])
    tot = sum(hist.values())
    say(f'E2.D sweep {sf.split("/")[-1]}: {tot} seeds z0 >= 4; max escape {mx}; records {recs}')
    rows = []
    for t in (1, 2, 4, 8, 16, 24, 32, 48, 64, 80, 96, 112, 128):
        emp = sum(v for k, v in hist.items() if k > t) / tot
        rows.append(f't={t}: {emp:.3e}/{P(t):.3e}')
    say('   share with escape > t, measured / exact word law: ' + ', '.join(rows))
    # predicted max of tot independent draws: median t with tot * P(t) ~ ln 2
    tm = next(t for t in range(1, 1000) if tot * P(t) < mp.log(2))
    say(f'   independent-draw prediction for the max over {tot} seeds: median about {tm}; observed {mx}')
    mean = sum(k * v for k, v in hist.items()) / tot
    exact_mean = sum(P(t) for t in range(0, 2000))
    say(f'   mean escape measured {mean:.4f} vs exact law sum_t P(t) = {exact_mean:.4f} (escape = first t with e_t >= 8)')
open(OUT, 'w').write('\n'.join(out) + '\n')
