# Build 398 P0: from-scratch rate of the greedy {2,3}-unit decomposition.
# Lemma A (trivial integrality): |q log2 3 - p| >= 2^-p for p, q >= 1.  Lemma B: q_{r+1} < 2^{p_r}.
# Lemma C (ladder): if 8 p_r q_{r+1} <= m (m = floor(log2 R)), the largest unit u <= R has R - u < R ln2 / q_{r+1}.
# f(m) := log2 q_{r*(m)+1} + log2(1/ln 2), r*(m) = max{r : 8 p_r q_{r+1} <= m}: bits removed per greedy step at size m (PROVED lower bound).
import sys, math, json
sys.dont_write_bytecode = True
import mpmath as mp
mp.mp.dps = 3000
out = []
def say(s): out.append(s); print(s, flush=True)
al = mp.log(3, 2)
# continued fraction of log2 3 with convergents p/q (p ~ q log2 3)
a = []; x = al; P = [0, 1]; Qd = [1, 0]; conv = []
for i in range(400):
    ai = int(mp.floor(x)); a.append(ai)
    P.append(ai * P[-1] + P[-2]); Qd.append(ai * Qd[-1] + Qd[-2])
    conv.append((P[-1], Qd[-1]))
    fr = x - ai
    if fr == 0: break
    x = 1 / fr
    if Qd[-1] > 10 ** 900: break
say(f'partial quotients of log2 3: [{a[0]}; {", ".join(map(str, a[1:30]))}, …] ({len(a)} terms to q ~ 10^{len(str(conv[-1][1])) - 1}; 3000-digit arithmetic)')
# exact integer checks of convergent sides and of Lemma A for small p
okA = True
for p in range(1, 400):
    for q in range(1, p + 1):
        th = q * al - p
        if abs(th) < mp.mpf(2) ** (-p): okA = False
say(f'Lemma A |q log2 3 - p| >= 2^-p, checked for all 1 <= q <= p < 400: {okA}')
exact_sides = all((3 ** q > 2 ** p) == (q * al > p) for p, q in conv if q < 20000 and q > 0)
say(f'convergent sides agree with exact integer comparison 3^q vs 2^p for q < 20000: {exact_sides}')
okB = all(conv[i + 1][1] < 2 ** min(conv[i][0], 4000) for i in range(1, len(conv) - 1) if conv[i][0] < 4000)
say(f'Lemma B q_(r+1) < 2^(p_r) on all computed convergents with p_r < 4000: {okB}')
gr = max(mp.log(conv[i + 1][1], 2) / mp.log(conv[i][1], 2) for i in range(2, len(conv) - 1))
say(f'largest observed log q_(r+1) / log q_r over the computed convergents (an empirical polynomial exponent): {mp.nstr(gr, 6)}')
# f(m) at scales m = 2^j
def rstar(m):
    best = None
    for r in range(1, len(conv) - 1):
        p, q = conv[r]; q1 = conv[r + 1][1]
        if p >= 1 and 8 * p * q1 <= m: best = r
    return best
say('m | r*(m) | (p_r, q_r) | q_(r+1) | f(m) bits per greedy step (PROVED floor) | f(m)/log2 m | unconditional floor log2(log2 m - log2 log2 m - 4) - 0.47')
rows = []
for j in list(range(6, 40)) + [50, 64, 80, 100, 128, 160, 200, 256, 320, 400, 512, 640, 800, 1000]:
    m = 2 ** j; r = rstar(m)
    if r is None: continue
    p, q = conv[r]; q1 = conv[r + 1][1]
    fm = mp.log(q1, 2) - mp.log(mp.log(2), 2)
    lm = mp.mpf(j)
    unc = mp.log(lm - mp.log(lm, 2) - 4, 2) - 0.47 if lm - mp.log(lm, 2) - 4 > 1 else mp.mpf(0)
    rows.append((j, float(fm), float(fm / lm)))
    say(f'2^{j} | {r} | ({p if p < 10**12 else "~10^%d" % (len(str(p)) - 1)}, {q if q < 10**12 else "~10^%d" % (len(str(q)) - 1)}) | {q1 if q1 < 10**12 else "~10^%d" % (len(str(q1)) - 1)} | {mp.nstr(fm, 6)} | {mp.nstr(fm / lm, 4)} | {mp.nstr(unc, 4)}')
say(f'min over listed scales of f(m)/log2 m: {min(r[2] for r in rows):.4f}  (for 2^6 <= m <= 2^1000; past 2^1000 the 400 computed partial quotients no longer certify r*)')
# the explicit infinitely-often scales n_r = m_r * ceil(log2 m_r), m_r = 8 p_r q_(r+1)
say('infinitely-often scales (unconditional): m_r = 8 p_r q_(r+1), f >= log2 q_(r+1) + 0.53 >= (1/2) log2(m_r/16) + 0.53 for every m >= m_r')
for r in range(1, 12):
    p, q = conv[r]; q1 = conv[r + 1][1]; mr = 8 * p * q1
    say(f'   r = {r}: m_r = {mr}, log2 q_(r+1) = {mp.nstr(mp.log(q1, 2), 5)} >= (1/2)log2(m_r/16) = {mp.nstr(mp.log(mr / 16, 2) / 2, 5)}: {mp.log(q1, 2) >= mp.log(mr / 16, 2) / 2}')
# exact infimum over each constancy interval [m_r, m_(r+1)): f_r / log2 m_(r+1)
ms = []
for r in range(1, len(conv) - 2):
    p, q = conv[r]; q1 = conv[r + 1][1]; p1 = conv[r + 1][0]; q2 = conv[r + 2][1]
    lo, hi = 8 * p * q1, 8 * p1 * q2
    if hi > 2 ** 1000 or hi <= lo: continue
    if lo < 2 ** 7: lo = 2 ** 7
    if hi <= lo: continue
    fr = mp.log(q1, 2) - mp.log(mp.log(2), 2)
    ms.append((float(fr / mp.log(hi, 2)), r, float(mp.log(lo, 2)), float(mp.log(hi, 2))))
mn = min(ms)
say(f'infimum of f(m)/log2 m over 2^7 <= m < 2^1000, taken interval by interval: {mn[0]:.4f} (interval r = {mn[1]}, log2 m in [{mn[2]:.2f}, {mn[3]:.2f}))')
# lethal control: every step of Build 365's greedy witnesses must remove at least f(bitsize) bits
import os
G = json.load(open('/mnt/project-files/projprox365/raw/E1_greedy.json'))
def f_of(mb):
    r = rstar(mb)
    return float(mp.log(conv[r + 1][1], 2) - mp.log(mp.log(2), 2)) if r else 0.0
bad = 0; steps = 0; worst = None
for rec in G:
    n = rec['n']
    if n > 20000: continue
    R = 2 ** n - 1
    for (aa, bb) in rec['terms'][1:]:
        u = 2 ** aa * 3 ** bb; mb = R.bit_length() - 1
        if R >= 2 ** 64:
            rem = R - u
            got = float(mp.log(R, 2) - (mp.log(rem, 2) if rem else -mp.inf))
            need = f_of(mb); steps += 1
            if got < need: bad += 1
            sl = got - need
            if worst is None or sl < worst[0]: worst = (sl, n, mb, got, need)
        R -= u
say(f'lethal control on 365 greedy witnesses (n <= 20000, steps with R >= 2^64): {steps} steps, {bad} below the floor f; tightest slack {worst[0]:.3f} bits (n = {worst[1]}, bitsize {worst[2]}, removed {worst[3]:.3f}, floor {worst[4]:.3f})')
json.dump(dict(a=a[:200], rows=rows), open(sys.argv[1] + '.json', 'w'))
open(sys.argv[1] + '.txt', 'w').write('\n'.join(out) + '\n')
