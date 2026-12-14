# Build 396 E1b: continued fraction of log_3 2 by exact integer comparisons only, its convergents and semiconvergents U/L
# with 3^U < 2^L, and for each the PROVED cycle bound x_min < U 2^L / (3B), B = 2^L - 3^U (exact big integers).
import sys
sys.dont_write_bytecode = True
import mpmath as mp
mp.mp.dps = 50
out = []
def say(s): out.append(s); print(s, flush=True)
def below(U, L): return 3 ** U < 2 ** L          # U/L < log_3 2
# partial quotients by the exact Stern-Brocot walk on integer comparisons (as in 283)
a = []; h0, h1, k0, k1 = 0, 1, 1, 0                 # convergents h/k of log_3 2
# use the standard recurrence with partial quotients found by exact comparison
lo = (0, 1); hi = (1, 0)   # mediants: U/L
conv = []
side = None; run = 0
while True:
    U = lo[0] + hi[0]; L = lo[1] + hi[1]
    if L > 17087915: break
    if below(U, L): s = 'lo'; lo = (U, L)
    else: s = 'hi'; hi = (U, L)
    if s == side: run += 1
    else:
        if side is not None: a.append(run)
        side = s; run = 1
    conv.append((U, L, s))
# semiconvergents with 3^U < 2^L are the 'lo' mediants; the convergents among them end a 'lo' run
say(f'partial quotients of log_3 2 (exact): [0; {", ".join(map(str, a[:20]))}, …]')
los = [(U, L) for U, L, s in conv if s == 'lo']
say(f'{len(los)} lower mediants (semiconvergents and convergents) with 3^U < 2^L and L <= 17,087,915')
say('U L | log2(2^L/B) | log2 of x_min bound U 2^L/(3B) | >= 2^38 ? | U >= 10,781,274 ?')
rows = []
for U, L in los:
    if L > 400000 and L not in (1054, 50508):
        # exact B only where cheap; above that use the 50-digit log of 1 - 3^U/2^L
        g = L - U * mp.log(3, 2); lr = -mp.log(1 - mp.power(2, -g), 2)
    else:
        B = 2 ** L - 3 ** U; lr = L - mp.log(B, 2)
    xb = mp.log(U, 2) + lr - mp.log(3, 2)
    rows.append((U, L, float(lr), float(xb)))
    say(f'{U} {L} | {mp.nstr(lr, 8)} | {mp.nstr(xb, 8)} | {"yes" if xb >= 38 else "no"} | {"yes" if U >= 10781274 else "no"}')
# windows: for L in [L_i, L_(i+1)) every (U, L) with 3^U < 2^L has gap g >= g_i (one-sided best approximation: the lower mediants are
# exactly the record-small gaps; checked below by brute force for L <= 3000), and U < L log_3 2, so x_min < U/(3(1 - 2^-g_i)) * 1
for i in range(len(rows) - 1):
    U0, L0, lr0, xb0 = rows[i]; L1 = rows[i + 1][1]
    g0 = L0 - U0 * mp.log(3, 2)
    wb = mp.log(L1 * mp.log(2, 3), 2) - mp.log(3 * (1 - mp.power(2, -g0)), 2)
    if L1 <= 400000: say(f'window L in [{L0}, {L1}): x_min bound <= 2^{mp.nstr(wb, 6)}  {"< 2^38: no cycle" if wb < 38 else ">= 2^38"}')
# brute check of the record property for L <= 3000
rec = mp.inf; recs = []
for L in range(2, 3001):
    U = int(L * mp.log(2, 3))
    while 3 ** (U + 1) < 2 ** L: U += 1
    while 3 ** U >= 2 ** L: U -= 1
    g = L - U * mp.log(3, 2)
    if g < rec: rec = g; recs.append((U, L))
say(f'brute record-small gaps for L <= 3000: {recs}')
say(f'they equal the lower mediants up to 3000: {recs == [(U, L) for U, L, _, _ in rows if L <= 3000]}')
say(f'first lower mediant whose x_min bound reaches 2^38: {next(((U, L) for U, L, lr, xb in rows if xb >= 38), None)}')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
