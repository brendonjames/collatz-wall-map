# Build 463 E1: the two-neighbour forbidden rule and the trap set.
# From the lifetime theorem (detour life <= L + 4, L = zero run after the 1), a 1-position p of g gives a forbidden gap p + 1 iff
#   (i)  offset L1 + 2 is not in J(r_q1), q1 = the previous 1 (L1 = p - q1 - 1 zeros between them), and
#   (ii) if L1 = 1 (p = q1 + 2): offset L2 + 4 is not in J(r_q2), q2 = the 1 before q1 (L2 = its zero run).
# A_L(o) = {r in I_L : o in J(r)} is a finite union of exact intervals; we get it from the exact tree on I_L.
# Then: check the rule against the exact scan (raw/E1_scan_2e5.json), list A_L shares, test the periodic orbits of the induced map
# r -> (3/2)^(L+1) (r - 1) on [1, 3/2) (pure (1 0^L) words), and estimate the trap set Z (orbits with no forbidden gap ever).
# usage: python3 -I -B rule463.py LMAX OUT
import sys, json
sys.dont_write_bytecode = True
from fractions import Fraction as F
H = F(3, 2); LMAX = int(sys.argv[1]); OUT = sys.argv[2]
def cut(I, x, side):
    lo, lc, hi, hc = I
    if side in ('lt', 'le'):
        if x < hi: hi, hc = x, side == 'le'
        elif x == hi: hc = hc and side == 'le'
    else:
        if x > lo: lo, lc = x, side == 'ge'
        elif x == lo: lc = lc and side == 'ge'
    if lo < hi or (lo == hi and lc and hc): return (lo, lc, hi, hc)
    return None
def events(I0):
    ev = []; stack = [(I0, H, F(0), H, 1)]
    while stack:
        I, a, b, mu, i = stack.pop()
        x = (2 - b) / a
        A = cut(I, x, 'lt')
        if A: stack.append((A, H * a, H * b, min(H * mu, H), i + 1))
        if mu <= 1: ev.append((I, i + 1)); continue
        x1 = (1 - b) / a
        C = cut(I, x1, 'le')
        if C: ev.append((C, i + 1))
        Rm = cut(I, x1, 'gt')
        if Rm:
            A1 = cut(Rm, (3 - b) / a, 'lt')
            if A1: stack.append((A1, H * a, H * (b - 1), min(H * (mu - 1), H), i + 1))
    return ev
def IL(L):
    lo = 1 + F(2, 3) ** (L + 1); hi = min(1 + F(2, 3) ** L, H)
    return (lo, True, hi, hi == H)
def inside(I, r):
    lo, lc, hi, hc = I
    return (lo < r or (lc and lo == r)) and (r < hi or (hc and r == hi))
EV = {L: events(IL(L)) for L in range(1, LMAX + 1)}
def Jset(r, L): return {o for I, o in EV[L] if inside(I, r)}
def Lof(r):
    for L in range(1, LMAX + 1):
        if inside(IL(L), r): return L
    return None
out = []
def say(s): out.append(s); print(s, flush=True)
# 1. shares of A_L(L + 2) and A_L(L + 4)
def measure(L, o):
    ivs = sorted([(I[0], I[2]) for I, oo in EV[L] if oo == o])
    tot = F(0); cur = None
    for a, b in ivs:
        if cur and a <= cur[1]: cur = (cur[0], max(cur[1], b))
        else:
            if cur: tot += cur[1] - cur[0]
            cur = (a, b)
    if cur: tot += cur[1] - cur[0]
    lo, _, hi, _ = IL(L)
    return tot / (hi - lo)
say('E1.R1 share of I_L where the next 1 is covered by the previous 1 (offset L + 2 in J), and where a 1 two back reaches (offset L + 4):')
say('   ' + ', '.join(f'L={L}: {float(measure(L, L + 2)):.4f}/{float(measure(L, L + 4)):.4f}' for L in range(1, min(LMAX, 30) + 1)))
# 2. check the two-neighbour rule against the exact scan
S = json.load(open('/mnt/project-files/detour17_463/raw/E1_scan_2e5.json'))
forb = set(S['forb']); N = S['N']
# rebuild g and r exactly up to 60000
M = 60000
X = 3; g = []; rs = []
for q in range(M):
    e = 1 if X >= (1 << (q + 1)) else 0; g.append(e); rs.append(F(X, 1 << (q + 1)) if q else F(3, 2)); X = 3 * (X - e * (1 << (q + 1)))
ones = [q for q in range(M) if g[q]]
bad = 0; checked = 0
for k in range(2, len(ones)):
    p, q1, q2 = ones[k], ones[k - 1], ones[k - 2]
    if p + 1 > 59000: break
    L1 = p - q1 - 1; L2 = q1 - q2 - 1
    if L1 > LMAX or L2 > LMAX: continue
    cov = (L1 + 2) in Jset(rs[q1], L1) or (L1 == 1 and (L2 + 4) in Jset(rs[q2], L2))
    pred = not cov
    checked += 1; bad += (pred != ((p + 1) in forb))
say(f'E1.R2 two-neighbour rule vs the exact scan: {checked} one-positions p checked (p + 1 <= 59000), disagreements {bad}')
# 3. periodic words (1 0^L)^infinity: fixed point r = c/(c - 1), c = (3/2)^(L+1); is its forbidden flag on?
say('E1.R3 pure periodic words (1 0^L)^inf: the fixed point r* = c/(c - 1), c = (3/2)^(L+1); covered => that word has NO forbidden gap at all:')
row = []
for L in range(1, 25):
    c = H ** (L + 1); r = c / (c - 1)
    if not inside(IL(L), r): row.append(f'L={L}: not admissible'); continue
    cov = (L + 2) in Jset(r, L) or (L == 1 and (L + 4) in Jset(r, L))
    row.append(f'L={L}: {"covered (trap)" if cov else "forbidden every period"}')
say('   ' + '; '.join(row))
open(OUT, 'w').write('\n'.join(out) + '\n')
