"""P0 for fixtree434: the mx+1 self-encoding fixed-point tree in exact Python integers, to depth NMAX.
Node at level n: x mod 2^n with pi_n(x) = x mod 2^n, carried as (x, Y = T^n(x), U).  Split iff Y even (both children fixed),
die iff Y odd.  Child b: Y' = T(Y + b m^U), U' = U + b.
Prints: Fix(pi_n); splitter counts by U parity; the E-splitter grandchild rate q_n = P(bit 1 of Y = 0 | splitter, U even);
the share of nodes whose Y is 'small' (Y < 2^16, i.e. sitting on a short orbit); and the growth exponent of Fix.
usage: p0_434.py m NMAX"""
import sys, math
sys.dont_write_bytecode = True
m = int(sys.argv[1]); NMAX = int(sys.argv[2])
def T(y): return (m*y + 1) >> 1 if y & 1 else y >> 1
lvl = [(0, 0, 0), (1, T(1), 1)]
rows = []
viol = 0
for n in range(1, NMAX + 1):
    sE = sO = qE = small = 0; nxt = []
    for x, Y, U in lvl:
        if Y < (1 << 16): small += 1
        if Y & 1: continue
        if U & 1: sO += 1
        else:
            sE += 1; qE += ((Y >> 1) & 1) == 0
        if n == NMAX: continue
        kids = []
        for b in (0, 1):
            Yb = Y + b * m**U; kids.append((x + (b << n), T(Yb), U + b))
        # PROVED rule check: U odd -> exactly one child splits; U even -> both or none (for m = 3 mod 4)
        k = [(c[1] & 1) == 0 for c in kids]
        if m % 4 == 3:
            if (U & 1) and k[0] == k[1]: viol += 1
            if not (U & 1) and k[0] != k[1]: viol += 1
        else:
            if k[0] == k[1]: viol += 1
        nxt.extend(kids)
    rows.append((n, len(lvl), sE + sO, sE, sO, qE, small))
    lvl = nxt
print(f"m = {m}: n | Fix(pi_n) | splitters | E-splitters | O-splitters | q_n (E-splitters with bit1(Y)=0) | nodes with Y < 2^16")
for n, F, s, sE, sO, qE, sm in rows:
    if n <= 12 or n % 8 == 0 or n == NMAX:
        print(f"{n:4d} {F:8d} {s:8d} {sE:7d} {sO:7d}   {qE/sE if sE else float('nan'):.4f}   {sm}")
print(f"parity-rule violations (U odd: exactly one child splits; U even: both or none; m = 1 mod 4: always exactly one): {viol}")
# growth exponent: Fix ~ n^gamma
for a, b in sorted({(16, 32), (32, 64), (64, 128), (NMAX // 2, NMAX)}):
    if b <= NMAX: print(f" log-log slope of Fix over n = {a}..{b}: {math.log(rows[b-1][1]/rows[a-1][1])/math.log(b/a):.3f}")
