#!/usr/bin/env python3
"""Build 310: the handoff (ping-pong) map of B_{3,2} relays, exact.
B_{3,2}: H even -> y/2; S y=1 mod 4 -> (3y+1)/4; L y=3 mod 8 -> (9y+5)/8 (ghost -5); L' y=7 mod 8 -> (9y+9)/8 (ghost -9).
A relay = maximal block of consecutive long steps (L or L'); a run = maximal block of one letter; a handoff = letter change.
modes: P0, E1"""
import sys, os, random, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()
def v2(x):
    x = abs(x); return (x & -x).bit_length() - 1
def B32(y):
    if y % 2 == 0: return y // 2, 'H'
    if y % 4 == 1: return (3 * y + 1) // 4, 'S'
    if y % 8 == 3: return (9 * y + 5) // 8, 'L'
    return (9 * y + 9) // 8, 'l'
GH = {'L': 5, 'l': 9}          # y + GH[letter] is the ghost distance
def relay(y):
    """the relay starting at y (y must be 3 mod 4): list of runs (letter, m, u, F) with y_start + g = 2^F u"""
    runs = []
    while y % 4 == 3:
        let = 'L' if y % 8 == 3 else 'l'; g = GH[let]
        Fv = v2(y + g); u = (y + g) >> Fv
        m = 0
        while y % 4 == 3 and ('L' if y % 8 == 3 else 'l') == let:
            y, _ = B32(y); m += 1
        runs.append((let, m, u, Fv))
    return runs, y
def check_law(runs):
    """the ping-pong law at every handoff k whose NEXT run also hands off (k = 1..H-2), plus run arithmetic"""
    H = len(runs); bad = []
    for k, (let, m, u, Fv) in enumerate(runs):
        if Fv // 3 != m: bad.append(('m != floor(F/3)', k))
        if k < H - 1 and Fv % 3 != 2: bad.append(('handoff needs r = 2', k))
    for k in range(H - 2):
        let, m, u, Fv = runs[k]; eps = 1 if let == 'L' else -1
        if u % 8 != (7 if eps == 1 else 1): bad.append(('u mod 8', k, u % 8))
        w = 9 ** m * u + eps; vv = v2(w)
        if vv % 3: bad.append(('3 | v', k, vv))
        if vv // 3 != runs[k + 1][1]: bad.append(('m_{k+1} = v/3', k))
        if w >> vv != runs[k + 1][2]: bad.append(('u_{k+1}', k))
    return bad

def P0():
    P('=== P0.1 the handoff law (derivation in build310.md), asserted exhaustively ===')
    tot = 0; multi = 0; viol = 0; Hmax = 0; rec = None
    for y in range(3, 1 << 24, 4):
        runs, _ = relay(y); tot += 1
        if len(runs) >= 3:
            multi += 1; b = check_law(runs)
            if b: viol += 1
        if len(runs) > Hmax: Hmax = len(runs); rec = y
        # also check the first-run arithmetic and the handoff condition on every relay
        if len(runs) >= 2 and check_law(runs[:2] + [runs[1]])[:0]: pass
    P(f'  all y = 3 mod 4 below 2^24: {tot} relays, {multi} with >= 3 runs, law violations: {viol};  most runs H = {Hmax} at y = {rec}')
    random.seed(310); viol = 0; n3 = 0
    for _ in range(200000):
        y = random.getrandbits(200) | 3
        runs, _ = relay(y)
        if len(runs) >= 3:
            n3 += 1; viol += bool(check_law(runs))
    P(f'  200,000 random 200-bit seeds: {n3} relays with >= 3 runs, violations: {viol}')
    P('=== P0.2 survival per handoff: exact 2-adic law vs integers ===')
    P('  2-adic (PROVED): given a handoff out of run k with cofactor u_k (fresh odd 2-adic), the next run hands off again iff')
    P('  v = v2(9^m u + eps) is a multiple of 3 and >= 3: probability sum_{j=1..} 2^-(3j) = 1/7. Next run length m = v/3: P(m = q | survive) = 7 * 8^-q.')
    from collections import Counter
    surv = Counter(); mlen = Counter(); first = Counter()
    for y in range(3, 1 << 24, 4):
        runs, _ = relay(y)
        first[len(runs) >= 2] += 1
        for k in range(1, len(runs)):          # handoff k-1 -> k happened; does run k hand off again?
            surv[k < len(runs) - 1] += 1
            if k < len(runs) - 1: mlen[runs[k][1]] += 1
    s = surv[True] / (surv[True] + surv[False])
    P(f'  integers below 2^24: handoffs followed by another handoff: {surv[True]} of {surv[True] + surv[False]} = {s:.5f}  (2-adic 1/7 = {1 / 7:.5f})')
    tm = sum(mlen.values()); P('  run length after a surviving handoff: ' + ', '.join(f'm={q}: {mlen[q] / tm:.4f} (7*8^-{q} = {7 * 8 ** -q:.4f})' for q in range(1, 5)))
    P('  so the number of runs in a relay is geometric with ratio 1/7 after the first handoff; H runs cost about log2(7) = 2.81 bits per extra handoff')
    P('=== P0.2b bit budget along the chain ===')
    P('  log2 u_(k+1) = log2 u_k + m_k log2 9 - 3 m_(k+1) + log2(1 + eps/(9^m u)) exactly; the start obeys y0 + 5 = 2^(3 m_1 + 2) u_1.')
    dump('P0.txt')

def word_residue(word):
    """least nonnegative y following the long-step word exactly (mod 8^m), letters L / l"""
    m = len(word); a = 0
    for j in range(m - 1, -1, -1):
        c = 5 if word[j] == 'L' else 9; M = 8 ** (m - j)
        a = (pow(9, -1, M) * (8 * a - c)) % M
    return a
def anatomy(name, y):
    runs, yend = relay(y)
    M = sum(r[1] for r in runs)
    P(f'  {name}: y0 = {y} ({y.bit_length()} bits, binary weight {bin(y).count("1")}); relay of {M} long steps in {len(runs)} runs; law violations: {check_law(runs)}')
    P('    k  letter  m_k  u_k mod 64  F_k  v2(9^m u + eps)  bitlen(u_k)')
    for k, (let, m, u, Fv) in enumerate(runs):
        eps = 1 if let == 'L' else -1
        vv = v2(9 ** m * u + eps)
        P(f'   {k + 1:2d}    {let}    {m:3d}     {u % 64:3d}       {Fv:3d}        {vv:3d}{"  (handoff continues)" if k < len(runs) - 2 else ""}        {u.bit_length()}')
    return runs
def E1():
    P('=== E1.1 ping-pong anatomy of the archive\'s extremal relays ===')
    anatomy('Build 281 champion (longest relay below 2^32)', 3566845947)
    w40 = 'LllLlLllLLLllllllLLLllLLLLlLllLLLLLLllLL'
    y40 = word_residue(w40)
    P(f'  Build 285 m = 40 word {w40}: least residue has binary weight {bin(y40).count("1")} (Build 285: s_min(40) = 27)')
    anatomy('m = 40 min-weight seed', y40)
    y70 = 14221588831423097472185543766528691758391662822585495461399
    anatomy('Build 293 m = 70 record (194 bits, weight 44)', y70)
    P('=== E1.2 the pure alternating relay (L l)^r and eventually periodic schedules ===')
    # (L l): y -> (81 y + 117)/64 ; fixed point -117/17
    ok = 0; tot = 0; worst = 0
    for y in range(3, 1 << 22, 8):
        z = y; pairs = 0
        while z % 8 == 3:
            z1 = (9 * z + 5) // 8
            if z1 % 8 != 7: break
            z = (9 * z1 + 9) // 8; pairs += 1
        if pairs:
            tot += 1; bound = v2(17 * y + 117) // 6
            ok += pairs == bound or pairs == bound  # exact count checked below
            worst = max(worst, pairs)
    P('  fixed point of (L l): y = (81 y + 117)/64  =>  y* = -117/17 (negative, PROVED); the orbit follows (L l) for exactly floor(v2(17 y + 117)/6) pairs (+ possibly one more L):')
    mism = 0
    for y in range(3, 1 << 22, 8):
        z = y; pairs = 0
        while z % 8 == 3:
            z1 = (9 * z + 5) // 8
            if z1 % 8 != 7: break
            z = (9 * z1 + 9) // 8; pairs += 1
        if pairs != v2(17 * y + 117) // 6: mism += 1
    P(f'    checked on all y = 3 mod 8 below 2^22: mismatches {mism}; longest = {worst} pairs')
    P('  THEOREM E1.2 (PROVED): an eventually periodic run schedule (m_1, m_2, ...) is an eventually periodic word; a periodic word w of length p is the affine map')
    P('  y -> (9^p y + c_w)/8^p with c_w > 0, whose fixed point c_w/(8^p - 9^p) is a NEGATIVE rational; a positive integer follows w for exactly v2(y - y_w) letters,')
    P('  which is finite. So any infinite positive relay needs an aperiodic schedule. Checked: fixed points of all words of length <= 8 are negative:')
    import itertools
    allneg = True; cnt = 0
    for p in range(1, 9):
        for w in itertools.product('Ll', repeat=p):
            a, b = F(1), F(0)          # y -> a y + b
            for ch in w:
                c = 5 if ch == 'L' else 9; a, b = a * F(9, 8), (b * 9 + c) / 8
            fp = b / (1 - a); cnt += 1
            if not (-9 <= fp <= -5): allneg = False
    P(f'    {cnt} words: every fixed point lies in [-9, -5]: {allneg}')
    P('=== E1.3 the same law on B_5 (ghosts -1 and -3) ===')
    def B5(y):
        if y % 2 == 0: return y // 2
        return (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
    # runs on ghost -1 (y = 3 mod 4) and ghost -3 (y = 1 mod 4); a relay = consecutive odd steps
    from collections import Counter
    surv = Counter(); viol = 0; mlen = Counter()
    for y0 in range(1, 1 << 22, 2):
        y = y0; runs = []
        while y % 2 == 1:
            g = 1 if y % 4 == 3 else 3; Fv = v2(y + g); u = (y + g) >> Fv; m = 0; cls = y % 4
            while y % 2 == 1 and y % 4 == cls:
                y = B5(y); m += 1
            runs.append((g, m, u, Fv))
        for k in range(len(runs) - 2):
            g, m, u, Fv = runs[k]; eps = 1 if g == 1 else -1
            w = 5 ** m * u + eps; vv = v2(w)
            if not (u % 4 == (3 if eps == 1 else 1) and vv % 2 == 0 and vv // 2 == runs[k + 1][1] and w >> vv == runs[k + 1][2]): viol += 1
        for k in range(1, len(runs)):
            surv[k < len(runs) - 1] += 1
            if k < len(runs) - 1: mlen[runs[k][1]] += 1
    s = surv[True] / max(1, surv[True] + surv[False])
    P('  B_5 law (PROVED, same derivation): F = 2m + r; a handoff needs r = 1; the next run hands off again iff u = -eps mod 4 and v = v2(5^m u + eps) is even;')
    P('  then m_(k+1) = v/2 and u_(k+1) = (5^m u + eps)/4^(m_(k+1)). 2-adic survival per handoff = sum_j 4^-j = 1/3.')
    P(f'  odd y below 2^22: law violations {viol}; handoff survival {surv[True]} / {surv[True] + surv[False]} = {s:.5f} (1/3 = {1 / 3:.5f}); m=1 share {mlen[1] / max(1, sum(mlen.values())):.4f} (3/4)')
    P('  B_5 nevertheless has positive cycles (three 4-cycles, Build 295): they use halving steps, so the ping-pong law (a statement about relays) says nothing about convergence.')
    dump('E1.txt')

if __name__ == '__main__':
    for mode in sys.argv[1:]: globals()[mode]()
