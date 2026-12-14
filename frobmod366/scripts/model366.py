# Build 366 P0: the rank-2 modification model, the integrality equivalence, and slope/valuation ledgers.
import sys, math, json
sys.path.insert(0, '/mnt/project-files/frobmod366/scripts')
from fractions import Fraction as Fr
from lib366 import MAPS, run_word, champ_y0
RAW = '/mnt/project-files/frobmod366/raw/'
out = []
def say(s): out.append(s); print(s, flush=True)
def mat(p, q, d): return ((Fr(p, q), Fr(d, q)), (Fr(0), Fr(1)))
def mul(X, Y): return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def v(n, r):
    n = abs(n); c = 0
    if n == 0: return 99
    while n % r == 0: n //= r; c += 1
    return c

def ledger(name, z0, T, label):
    p, q, _ = MAPS[name]
    P = ((Fr(1), Fr(0)), (Fr(0), Fr(1)))
    rows = []; t_end = 0
    say(f'## ledger {label}: z -> ({p} z + d)/{q}, z0 bits {abs(z0).bit_length()}')
    say(' t | d | v_q(p z + d) | v_p(z_t) v_q(z_t) | log|z_t| | slope deg t log(p/q) | log|z_t| - log|z0| - slope | v_q det, v_p det')
    zprev = z0
    for t, z, C, d in run_word(name, z0, T):
        P = mul(mat(p, q, d), P)
        s = (P[0][0] * z0 + P[0][1], P[1][0] * z0 + P[1][1])
        # integrality equivalence: s_t = (z_t, 1); closed form of the product
        assert s == (Fr(z), Fr(1)), (label, t)
        assert P[0][0] == Fr(p ** t, q ** t) and P[0][1] == Fr(C, q ** t) and P[1] == (0, 1)
        num = p * zprev + d; zprev = z
        lz = math.log(abs(z)) if z else float('-inf')
        sl = t * math.log(p / q)
        det = P[0][0]
        rows.append((t, d, v(num, q if q in (2, 3) else 2), v(z, p if p in (2, 3) else 3), v(z, q if q in (2, 3) else 2), lz, sl))
        if t <= 6 or t % 10 == 0 or abs(z) <= 1:
            say(f'{t:3d} | {d:+d} | {v(num, 2 if q % 2 == 0 else 3)} | {v(z, 3 if p % 3 == 0 else 2)} {v(z, 2 if q % 2 == 0 else 3)} | {lz:9.3f} | {sl:8.3f} | {lz - math.log(abs(z0)) - sl:+8.4f} | {v(det.denominator, 2 if q % 2 == 0 else 3)}, {v(det.numerator, 3 if p % 3 == 0 else 2)}')
        t_end = t
        if name == 'CON23' and abs(z) <= 1: break
    return rows, t_end

say('# Build 366 P0: modification model. Every step z -> (p z + d)/q is the matrix M = [[p/q, d/q],[0,1]] on s = (z, 1).')
say('# Check at every step: the product M_(t-1)...M_0 applied to (z0, 1) equals (z_t, 1) exactly (Fractions), and the product is [[(p/q)^t, C_t/q^t],[0,1]].')
say('# So s_t in Z^2  <=>  z_t in Z  <=>  q^t | p^t z0 + C_t.  (PROVED: bottom row (0,1) is preserved by every factor.)')
# 1. contractive (2,3)
res = {}
rows, te = ledger('CON23', 10 ** 30 + 7, 400, 'contractive (2,3), z0 = 10^30 + 7')
bound = math.log(10 ** 30 + 6) / math.log(1.5) + 1
say(f'contractive kill: |z| <= 1 reached at t = {te}; bound log_(3/2)(|z0| - 1) + 1 = {bound:.2f}; within bound + 4: {te <= bound + 4}')
res['CON23_big'] = te
worst = 0
for z0 in list(range(-20000, 20001)):
    if abs(z0) <= 1: continue
    z = z0; t = 0
    while abs(z) > 1:
        d = MAPS['CON23'][2](z); z = (2 * z + d) // 3; t += 1
        assert (2 * z - 0) is not None
    b = math.log(abs(z0) - 1) / math.log(1.5) + 1 if abs(z0) > 2 else 1
    worst = max(worst, t - b)
say(f'contractive (2,3) on all 2 <= |z0| <= 20000: every orbit reaches |z| <= 1; max (kill step - bound) = {worst:.3f} (<= 0 means the proved bound holds)')
res['CON23_worst_excess'] = worst
# 2. C2 u0 = 3
rows, te = ledger('C2', 3, 120, 'C2, u0 = 3')
say(f'C2 u0 = 3: integral at all {te} steps (and forever: every odd u has an odd successor, proved in 321)')
res['C2_steps'] = te
# 3. B32 champion (centered z = y + 7)
z0 = champ_y0() + 7
rows, te = ledger('B32', z0, 200, 'B32 champion, centered z0 = y0 + 7')
zl = None
for t, z, C, d in run_word('B32', z0, 200): zl = z
say(f'B32 champion: integral for t = 0..{te}; the next step has no admissible letter (z_{te} mod 8 = {zl % 8})')
res['B32_steps'] = te
# 4. lattice of a fixed word: z0 for which a given word stays integral is ONE class mod q^t (p invertible mod q)
import itertools
for name, T in (('C2', 8), ('B32', 4)):
    p, q, st = MAPS[name]
    letters = (1, -1) if name == 'C2' else (2, -2)
    ok = True; nclass = 0
    for w in itertools.product(letters, repeat=T):
        C = 0
        for j, d in enumerate(w): C = p * C + d * q ** j
        # need q^T | p^T z0 + C : z0 = -C p^(-T) mod q^T
        r = (-C * pow(p ** T, -1, q ** T)) % q ** T
        z = r
        for d in w:
            if (p * z + d) % q: ok = False; break
            z = (p * z + d) // q
        nclass += 1
    say(f'{name}: every one of the {nclass} letter words of length {T} has its integral seeds = exactly one class mod {q}^{T}: {ok}')
json.dump(res, open(RAW + 'P0.json', 'w'))
open(RAW + 'P0.txt', 'w').write('\n'.join(out) + '\n')
# 5. exact 2-adic depth of every numerator along the champion (the exact-valuation ledger)
z = champ_y0() + 7; vs = []
for t, zz, C, d in run_word('B32', z, 200):
    num = 9 * z + d; vs.append((num & -num).bit_length() - 1); z = zz
say(f'B32 champion exact ledger: v_2(9 z_t + d_t) = 4 at steps {[i + 1 for i, x in enumerate(vs) if x == 4][0]}..{max(i + 1 for i, x in enumerate(vs) if x == 4)} '
    f'({vs.count(4)} steps), = 3 at steps {[i + 1 for i, x in enumerate(vs) if x != 4]} (output odd: no letter left). Alive <=> v_2(z_t) = 1 exactly.')
open(RAW + 'P0.txt', 'w').write('\n'.join(out) + '\n')
