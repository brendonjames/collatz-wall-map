#!/usr/bin/env python3
"""Build 496 P0: mirror tank laws for 9/8, 5/4, 7/4.  Tape-by-tape checks B = 2..14, brute force over every m < q^B for
small B, the general-M law, the 7/4 shift forced by its fixed points, and lethal controls.  Writes raw/P0_mirror.txt."""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from machines496 import MACH, step, tapes
out = open(os.path.join(HERE, '..', 'raw', 'P0_mirror.txt'), 'w')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
ALL = True
def chk(label, ok):
    global ALL
    ALL = ALL and ok; P(('PASS ' if ok else 'FAIL ') + label)
# (1) mirror commutes and swaps letters; fixed points
for nm, (q, p, D, f, c, fx) in MACH.items():
    ok = True
    for z in range(-20001, 20001):
        if z % q in f:
            w = c - z
            ok &= (w % q in f) and (w % q != z % q) and step(nm, w) == c - step(nm, z)
        else:
            ok &= (c - z) % q not in f
    chk(f'{nm}: T(c - z) = c - T(z), c = {c}, letters swapped, |z| <= 20000', ok)
    chk(f'{nm}: fixed points {fx}, mirror swaps them', all(step(nm, x) == x for x in fx) and c - fx[0] == fx[1])
# (2) 7/4 shift: T(4a + r) = 7a + f(r); demanding the fixed points -3, -1 forces f = (4, 6); the mirror equation
#     f(1) + f(3) = 7 - 3c/4 then gives c = -4.
sols = [(f1, f3) for f1 in range(-30, 31) for f3 in range(-30, 31)
        if 7 * (-1) + f1 == -3 and 7 * (-1) + f3 == -1]
chk(f'7/4: fixed points -3, -1 force (f(1), f(3)) = {sols}', sols == [(4, 6)])
chk('7/4: mirror equation f(1) + f(3) = 7 - 3c/4 holds at c = -4', 4 + 6 == 7 - 3 * (-4) // 4)
# lethal control: the B5-style shift f = r + 1 on p = 7 has no letter-swapping mirror c in [-400, 400]
bad = [cc for cc in range(-400, 401, 4) if all(
    (7 * ((cc - z) // 4) + ((cc - z) % 4) + 1) == cc - (7 * (z // 4) + z % 4 + 1) for z in range(-41, 41) if z % 4 in (1, 3))]
chk(f'lethal: 7/4 with f(r) = r + 1 has no mirror (found {bad})', bad == [])
# (3) tape-by-tape mirror pairing, edges, mod-4 law, general-M law
def law4(nm, B, n):
    q, p, D, f, c, fx = MACH[nm]
    K = (p ** B + c) % 4
    # n_r - n_{K - r} = [r = p^B + e1] + [r = p^B + e2] - [r = e1] - [r = e2]   (mod 4), e = fixed points
    return all(n[r] - n[(K - r) % 4] == sum(((p ** B + e - r) % 4 == 0) - ((e - r) % 4 == 0) for e in fx) for r in range(4))
for nm, (q, p, D, f, c, fx) in MACH.items():
    okp = oke = okl = okM = True
    for B in range(2, 15):
        T = tapes(nm, B); byw = {w: (m, C) for w, m, C in T}
        swap = {D[0]: D[1], D[1]: D[0]}
        edge = {tuple([D[0]] * B), tuple([D[1]] * B)}
        for w, m, C in T:
            wb = tuple(swap[d] for d in w); mb, Cb = byw[wb]
            if w in edge:
                # constant tape shadows a fixed point: m = q^B + e, C = p^B + e
                e = m - q ** B
                oke &= e in fx and C == p ** B + e
            else:
                okp &= mb == q ** B + c - m and Cb == p ** B + c - C
        n = [0] * 4
        for w, m, C in T: n[C % 4] += 1
        okl &= law4(nm, B, n)
        for M in (8, 12, 16, 25, 49, 81):
            K = p ** B + c; cnt = {}
            for w, m, C in T: cnt[C % M] = cnt.get(C % M, 0) + 1
            for r in range(M):
                lhs = cnt.get(r, 0) - cnt.get((K - r) % M, 0)
                rhs = sum(((p ** B + e - r) % M == 0) - ((e - r) % M == 0) for e in fx)
                okM &= lhs == rhs
    chk(f'{nm}: generic tapes pair m <-> q^B + c - m, C <-> p^B + c - C (every tape, B = 2..14)', okp)
    chk(f'{nm}: the two constant tapes are the edge tapes, tanks p^B + e for the fixed points e', oke)
    chk(f'{nm}: mod-4 mirror law, B = 2..14', okl)
    chk(f'{nm}: general-M law for M = 8, 12, 16, 25, 49, 81, B = 2..14', okM)
# (4) brute force: every m < q^B that survives B steps, against the DFS tape list
for nm, (q, p, D, f, c, fx) in MACH.items():
    ok = True
    for B in range(1, (7 if q == 8 else 10)):
        bf = {}
        for m in range(q ** B):
            z = m; w = []
            for _ in range(B):
                if z % q not in f: z = None; break
                w.append(z % q); z = step(nm, z)
            if z is not None: bf[tuple(w)] = (m, z)
        ok &= bf == {w: (m, C) for w, m, C in tapes(nm, B)}
    chk(f'{nm}: brute force over every m < q^B (B <= {6 if q == 8 else 9}) equals the DFS tapes', ok)
# (5) the closed forms that follow
P('closed forms (n0, n1, n2, n3) = 2^(B-2) + ... :')
P('  9/8, every B >= 2:     (x + 1, -x, -x, x - 1)      x = n0 - 2^(B-2) - 1      free channel: (+,-,-,+)')
P('  5/4, every B >= 1:     (y + 1, y, -y, -y - 1)      y = n1 - 2^(B-2)          free channel: (+,+,-,-)')
P('  7/4, B even:           (y + 1, y, -y, -y - 1)      y = n1 - 2^(B-2)          free channel: (+,+,-,-)')
P('  7/4, B odd:            (y + 1, -y - 1, -y, y)      y = n3 - 2^(B-2)          free channel: (+,-,-,+)')
P('  odd tanks n1 + n3 = 2^(B-1) - 1 on 5/4 (every B) and on 7/4 (every B); on 9/8 n1 + n3 = 2^(B-1) - 1 as well')
for nm in MACH:
    ok = True
    for B in range(2, 15):
        n = [0] * 4
        for w, m, C in tapes(nm, B): n[C % 4] += 1
        ok &= n[1] + n[3] == 2 ** (B - 1) - 1
    chk(f'{nm}: odd-tank count = 2^(B-1) - 1, B = 2..14', ok)
P('ALL P0 CHECKS PASS' if ALL else 'P0 FAILURES')
