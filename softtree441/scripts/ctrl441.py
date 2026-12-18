# Build 441 lethal controls C1-C4.  usage: ctrl441.py TIE_BIN OUT
import sys, subprocess, math
sys.dont_write_bytecode = True
from fractions import Fraction as F
import sympy
TIE = sys.argv[1]; OUT = sys.argv[2]
out = []; fails = 0
def say(s): out.append(s); print(s, flush=True)
def check(name, ok, detail=''):
    global fails
    fails += (not ok); say(f'{"PASS" if ok else "FAIL"} {name} {detail}')
def landing(x0):
    x, K, U = x0, 0, 0
    while x % 2 == 0: x //= 2; K += 1
    odd = []
    while x != 1:
        odd.append(x); y = 3 * x + 1; U += 1
        while y % 2 == 0: y //= 2; K += 1
        x = y
    return U, K, odd
# C1: the free bound never exceeds the true q (positive control) and reproduces 397's 259/300
viol = 0; tested = 0
for b in range(1, 61):
    U, K, _ = landing(3 ** b); n = U + b; B = 2 ** K - 3 ** n
    if B.bit_length() > 110: continue
    r = 6 * math.prod(sympy.factorint(B).keys())
    q = K * math.log(2) / math.log(r); qf = K * math.log(2) / math.log(6 * B)
    tested += 1; viol += q < qf - 1e-12
check('C1a free bound q_free <= q on fully factored 3^b, b <= 60 with B < 2^110', viol == 0, f'({tested} seeds, violations {viol})')
cnt = sum(1 for b in range(1, 301) if (lambda U, K: 6 * (2 ** K - 3 ** (U + b)) < 2 ** K)(*landing(3 ** b)[:2]))
check('C1b free count on 3^b, b <= 300, equals the archived 259', cnt == 259, f'(got {cnt})')
# C2: the step law and the coupon-collector closed form; a mis-centred alphabet must break the law (negative control)
def law_ok(dfun):
    for e in range(1, 8):
        for r in range(8):
            s = 9 * e + dfun(r + e) - dfun(r)
            if s % 8 or s // 8 - e not in (0, 1): return False
            if (s // 8 - e == 1) != (dfun(r) <= e - 4): return False
    return True
def d_ok(z):
    r = (-z) % 8; return r - 8 if r > 4 else r
def d_bad(z):
    r = (-z) % 8; return r - 8 if r > 3 else r          # alphabet {-4..3}
check('C2a step law holds for the true alphabet {-3..4}', law_ok(d_ok))
check('C2b step law (as stated) FAILS for the mis-centred alphabet {-4..3}', not law_ok(d_bad))
mean = sum(F(8, k) for k in range(1, 8))
check('C2c mean escape = 8 (1 + 1/2 + ... + 1/7) exactly', mean == F(8 * 363, 140), f'(= {mean} = {float(mean):.6f})')
# C3: drift identity 2^K / (3^U x0) = prod (1 + 1/(3x)) exactly on odd x0 < 3000; dropping the last factor must break it
ok = True; broke = True
for x0 in range(3, 3000, 2):
    U, K, odd = landing(x0)
    p = math.prod(F(3 * x + 1, 3 * x) for x in odd)
    ok &= (p == F(2 ** K, 3 ** U * x0))
    p2 = p / F(3 * odd[-1] + 1, 3 * odd[-1])
    broke &= (p2 != F(2 ** K, 3 ** U * x0))
check('C3a drift identity exact on odd seeds 3..2999', ok)
check('C3b identity breaks when the final factor is dropped (negative control)', broke)
# C4: the C sweep against Python on [4, 20000], and the fixed block as the positive tie control
def f(z): return (9 * z + d_ok(z)) // 8
hist = {}
for z0 in range(4, 20001):
    a, b, t = z0, z0 + 1, 0
    while b - a <= 7: a, b, t = f(a), f(b), t + 1
    hist[t] = hist.get(t, 0) + 1
res = subprocess.run([TIE, '4', '20000', '500'], capture_output=True, text=True).stdout.split('\n')
ch = {int(l.split()[1]): int(l.split()[2]) for l in res if l.startswith('hist')}
check('C4a C sweep histogram == Python histogram on [4, 20000]', ch == hist)
res = subprocess.run([TIE, '-4', '2', '400'], capture_output=True, text=True).stdout
cap = int(res.strip().split('\n')[-1].split()[-1])
check('C4b fixed block [-4, 3]: all 7 neighbour pairs never escape (C reports 7 capped at 400 steps)', cap == 7, f'(capped {cap})')
res = subprocess.run([TIE, '4', '500', '600'], capture_output=True, text=True).stdout
check('C4c archived 397 maximum 63 at z0 = 93 on [4, 500] reproduced', 'record 93 63' in res and 'max 63' in res)
say(f'CTRL SUMMARY: {"ALL PASS" if fails == 0 else f"{fails} FAIL"}')
open(OUT, 'w').write('\n'.join(out) + '\n')
