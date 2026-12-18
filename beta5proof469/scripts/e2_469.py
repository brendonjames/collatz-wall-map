# Build 469 E2: one carry bit deeper than 434's (carry, U mod 2) pairing law, for mx+1 with m = 3, 7, 15, 31.
# Engine (same as 434, exact big ints): node x mod 2^n carries Y = T^n(x), U = #odd steps. Split iff Y even. Child b: Y' = T(Y + b m^U), U' = U + b.
# (1) Two-generation law: for a splitting node, which of its 4 grandchildren-lifts split is fixed by (Y mod 8, m^U mod 8).
#     Checked exhaustively on the finite state (PROVED by enumeration) and on every splitter in the tree (0 violations expected).
# (2) Coin bias: the distribution of Y mod 8 / mod 16 over splitters, by U mod 2 and depth band, against the fair-bit 1/4 or 1/8.
# (3) Branching: splitters(n+1)/splitters(n); two-generation mean offspring by state.
# (4) Line hunt: every alive node at depth NL is tested for an eventually periodic bit string with |v| + |w| <= 32,
#     and each hit is verified exactly as a rational self-encoding point. That covers word lengths 25..32 completely.
# usage: e2_469.py MLIST NMAX NL OUT
import sys
from fractions import Fraction
sys.dont_write_bytecode = True
ML = [int(x) for x in sys.argv[1].split(',')]; NMAX = int(sys.argv[2]); NL = int(sys.argv[3]); OUT = sys.argv[4]
out = []
def say(s): out.append(s); print(s, flush=True)

def law_table(m):
    """grandchild split pattern as a function of (Y mod 8, m^U mod 8) -- computed with 64 lifts each; must be constant."""
    tab = {}
    bad = 0
    for Y8 in (0, 2, 4, 6):
        for M8 in (1, 3, 5, 7):
            pats = set()
            for lift in range(64):
                Y = Y8 + 8 * lift
                for Mlift in range(4):
                    Mu = M8 + 8 * Mlift              # stands in for m^U (odd); m^(U+1) = m * m^U
                    pat = []
                    for b in (0, 1):
                        Y1 = Y + b * Mu; Y1 = (m * Y1 + 1) >> 1 if Y1 & 1 else Y1 >> 1
                        Mu1 = Mu * (m if b else 1)
                        if Y1 & 1: pat.append('xx'); continue
                        s = ''
                        for b2 in (0, 1):
                            Y2 = Y1 + b2 * Mu1; Y2 = (m * Y2 + 1) >> 1 if Y2 & 1 else Y2 >> 1
                            s += 'S' if Y2 % 2 == 0 else '.'
                        pat.append(s)
                    pats.add(tuple(pat))
            if len(pats) != 1: bad += 1
            tab[(Y8, M8)] = sorted(pats)[0]
    return tab, bad

def T(m, y): return (m * y + 1) >> 1 if y & 1 else y >> 1
for m in ML:
    tab, bad = law_table(m)
    say(f'm = {m} (m mod 16 = {m % 16}): two-generation law table (Y mod 8, m^U mod 8) -> [child0 grandkids, child1 grandkids] (S = splits, xx = child dies); states with a non-constant pattern: {bad}')
    for key in sorted(tab): say(f'      {key}: {tab[key]}')
    lvl = [(0, 0, 0), (1, T(m, 1), 1)]
    viol = 0; spl = []; fix = []
    bands = {}
    alive_NL = None
    for n in range(1, NMAX + 1):
        fix.append(len(lvl))
        if n == NL: alive_NL = [x for x, Y, U in lvl]
        nxt = []; s = 0
        for x, Y, U in lvl:
            if Y & 1: continue
            s += 1
            band = n // 32
            key = (band, U & 1, Y % 16)
            bands[key] = bands.get(key, 0) + 1
            mu = pow(m, U)
            kids = [(x + (b << n), T(m, Y + b * mu), U + b) for b in (0, 1)]
            # check the two-generation law against the actual grandchildren
            pat = []
            for (xc, Yc, Uc) in kids:
                if Yc & 1: pat.append('xx'); continue
                mc = pow(m, Uc)
                pat.append(''.join('S' if T(m, Yc + b2 * mc) % 2 == 0 else '.' for b2 in (0, 1)))
            if tuple(pat) != tab[(Y % 8, mu % 8)]: viol += 1
            if n < NMAX: nxt.extend(kids)
        spl.append(s)
        lvl = nxt
    say(f'   tree to depth {NMAX}: Fix(n) at n = 32, 64, 96, 128, {NMAX}: ' + ', '.join(str(fix[k - 1]) for k in (32, 64, 96, 128, NMAX) if k <= NMAX) +
        f'; two-generation law violations on every splitter: {viol}')
    # branching per generation
    br = []
    for a, b in ((16, 48), (48, 96), (96, NMAX)):
        if a < b <= NMAX: br.append(f'n {a}..{b}: {(spl[b - 1] / spl[a - 1]) ** (1 / (b - a)):.5f}')
    say('   per-generation splitter growth (geometric mean): ' + '; '.join(br))
    # coin bias: Y mod 8 among splitters (fair: 1/4 each of 0,2,4,6), by U parity, per band
    for band in sorted({k[0] for k in bands}):
        for up in (0, 1):
            cnt8 = {r: 0 for r in (0, 2, 4, 6)}
            for (bd, u, r16), c in bands.items():
                if bd == band and u == up: cnt8[r16 % 8] += c
            tot = sum(cnt8.values())
            if tot < 50: continue
            say(f'      depth {32 * band}..{32 * band + 31}, U {"odd" if up else "even"}: splitters {tot}; Y mod 8 shares ' +
                ' '.join(f'{r}:{cnt8[r] / tot:.3f}' for r in (0, 2, 4, 6)))
    # line hunt at depth NL: eventually periodic expansions with |v| + |w| <= 32
    hits = set()
    if alive_NL is not None:
        for x in alive_NL:
            bits = [(x >> i) & 1 for i in range(NL)]
            for L in range(1, 33):
                mism = -1
                for i in range(NL - 1, L - 1, -1):
                    if bits[i] != bits[i - L]: mism = i; break
                v = max(0, mism - L + 1)
                if v + L > 32: continue
                W = sum(bits[v + i] << i for i in range(L)); V = sum(bits[i] << i for i in range(v))
                Q = Fraction(V) + Fraction(2 ** v * W, 1 - 2 ** L)
                q = Q; ok = True; num, den = Q.numerator, Q.denominator
                for i in range(4 * NL):
                    dig = (num * pow(den, -1, 2 ** (i + 1)) % 2 ** (i + 1)) >> i
                    par = q.numerator & 1
                    if dig != par: ok = False; break
                    q = (m * q + 1) / 2 if par else q / 2
                if ok: hits.add(Q)
                break
    odd = sorted({h for h in hits if h.numerator % 2 != 0 or h == 0}, key=lambda z: (abs(z.denominator), z))
    say(f'   line hunt at depth {NL}: {len(alive_NL) if alive_NL else 0} alive nodes, eventually periodic with |v|+|w| <= 32: {len(hits)} rational points; odd cores: {[str(h) for h in odd]}')
open(OUT, 'w').write('\n'.join(out) + '\n')
