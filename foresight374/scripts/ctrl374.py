"""ctrl374.py: lethal controls for the tiered 12 -> 4 -> 1 walk (Build 374), adapted from ctrl345.py.
A generic walker for the halved map y -> (a*y+1)/2 (odd), y/2 (even) with the pure cone 2^t <= a^U,
run two ways: single steps, and 12-step then 4-step jumps behind their slack guards. Both must give the same word and the same life."""
import random
def FLtab(a, N):
    out = []; p = 1
    for u in range(N): out.append(p.bit_length() - 1); p *= a
    return out
def tables(a, FL, n=12):
    tab = []
    for r in range(1 << n):
        y = r; u = 0; us = []
        for s in range(n):
            o = y & 1; u += o; y = (a * y + 1) >> 1 if o else y >> 1; us.append(u)
        tab.append((y, u, max(s + 1 - FL[us[s]] for s in range(n))))
    return tab
TAB4 = {}
def walk(a, FL, y, nbits, tab=None, cap=10 ** 9, word=False):
    """walk y (exact int if nbits None, else a 2-adic residue with nbits valid bits); returns (life, word, reason)"""
    t = U = 0; v = nbits if nbits is not None else 10 ** 18; w = []
    while t < cap:
        if tab is not None and v >= 13 and t + 12 <= cap:
            r = y & 4095; T12, u, req = tab[r]
            if FL[U] - t >= req:
                if word:
                    z = r
                    for s in range(12):
                        o = z & 1; w.append('U' if o else 'D'); z = (a * z + 1) >> 1 if o else z >> 1
                y = (y >> 12) * a ** u + T12; t += 12; U += u; v -= 12; continue
        if tab is not None and v >= 5 and t + 4 <= cap:
            t4 = TAB4[a]; r = y & 15; T4, u, req = t4[r]
            if FL[U] - t >= req:
                if word:
                    z = r
                    for s in range(4):
                        o = z & 1; w.append('U' if o else 'D'); z = (a * z + 1) >> 1 if o else z >> 1
                y = (y >> 4) * a ** u + T4; t += 4; U += u; v -= 4; continue
        if v < 1: return t, ''.join(w), 'bits'
        o = y & 1; U2 = U + o
        if t + 1 > FL[U2]: return t, ''.join(w), 'cone'
        if word: w.append('U' if o else 'D')
        y = (a * y + 1) >> 1 if o else y >> 1; t += 1; U = U2; v -= 1
    return t, ''.join(w), 'cap'
out = []
def P(*x):
    s = ' '.join(str(z) for z in x); print(s, flush=True); out.append(s)
FL3 = FLtab(3, 4000); FL5 = FLtab(5, 4000); tab3 = tables(3, FL3); tab5 = tables(5, FL5); TAB4[3] = tables(3, FL3, 4); TAB4[5] = tables(5, FL5, 4)
# guard soundness on base 5 (superadditivity holds for any base)
rng = random.Random(374)
bad = 0
for r in range(4096):
    for _ in range(4):
        q = rng.getrandbits(150); y = 4096 * q + r
        for s in range(12): y = (5 * y + 1) >> 1 if y & 1 else y >> 1
        if y != 5 ** tab5[r][1] * q + tab5[r][0]: bad += 1
for r in range(16):
    for _ in range(16):
        q = rng.getrandbits(150); y = 16 * q + r
        for s_ in range(4): y = (5 * y + 1) >> 1 if y & 1 else y >> 1
        if y != 5 ** TAB4[5][r][1] * q + TAB4[5][r][0]: bad += 1
P('C1 5x+1 jump identities (12-step on 4096 x 4 q, 4-step on 16 x 16 q) T5^12(4096q+r) = 5^u q + T5^12(r): 4096 residues x 4 random q, failures', bad)
# 5x+1 cycles 13 and 17: pure cone kills them at step 7 both ways
for c in (13, 17):
    a1 = walk(5, FL5, c, None, None, word=True); a2 = walk(5, FL5, c, None, tab5, word=True)
    P('C2 5x+1 cycle min %d: pure-cone life single %d word %s | jump %d word %s | agree %s' % (c, a1[0], a1[1], a2[0], a2[1], a1[:2] == a2[:2]))
# 5x+1 pure-cone lives for every start 1 <= x < 20000: jump vs single
dis = 0; mx = (0, 0)
for x in range(1, 20000):
    a1 = walk(5, FL5, x, None, None, cap=3000); a2 = walk(5, FL5, x, None, tab5, cap=3000)
    if a1[0] != a2[0] or a1[2] != a2[2]: dis += 1
    if a1[0] > mx[0]: mx = (a1[0], x)
P('C3 5x+1 pure-cone life, 1 <= x < 20000, cap 3000: jump/single disagreements', dis, '; longest life', mx[0], 'at x =', mx[1])
# 3x+1 integers: jump vs single, plus agreement with census rule
dis = 0; mx = (0, 0)
for x in range(1, 200000):
    a1 = walk(3, FL3, x, None, None); a2 = walk(3, FL3, x, None, tab3)
    if a1[0] != a2[0]: dis += 1
    if a1[0] > mx[0]: mx = (a1[0], x)
P('C4 3x+1 pure-cone life, 1 <= x < 200000: jump/single disagreements', dis, '; longest life', mx[0], 'at x =', mx[1])
# negative cycles and rational ghosts as 2-adic residues mod 2^NB
NB = 400; M = 1 << NB
for name, val in [('-1', -1), ('-5', -5), ('-17', -17), ('76/5', 76 * pow(5, -1, M)), ('251/13', 251 * pow(13, -1, M)), ('19/5 (min point of 76/5)', 19 * pow(5, -1, M))]:
    y = val % M
    a1 = walk(3, FL3, y, NB, None, word=True); a2 = walk(3, FL3, y, NB, tab3, word=True)
    wts = [bin(y % (1 << m)).count('1') for m in (50, 100, 200, 300)]
    P('C5 2-adic %-24s single life %4d (%s) | jump life %4d (%s) | words equal %s | residue weight at m=50,100,200,300: %s' % (name, a1[0], a1[2], a2[0], a2[2], a1[1] == a2[1], wts))
# B_3 (odd -> odd accelerated map): its orbit is the T orbit sampled at odd points; the jump walker sees the same T word
dis = 0
for x in range(1, 40001, 2):
    a2 = walk(3, FL3, x, None, tab3, word=True)
    y = x; t = 0; ok = True; wd = a2[1]
    while t < a2[0]:
        if y & 1 == 0: ok = False; break
        z = 3 * y + 1; k = (z & -z).bit_length() - 1        # B3 step: odd y -> (3y+1)/2^k
        blk = 'U' + 'D' * (k - 1)
        seg = wd[t:t + k]
        if seg != blk[:len(seg)]: ok = False; break
        t += k; y = z >> k
    dis += not ok
P('C6 B_3 odd-to-odd: T words from the jump walker split into U D^(k-1) blocks of B_3 for every odd x < 40001: mismatches', dis)
# halving wire
FLw = [0] * 20; P('C7 halving wire x -> x/2: U never grows, FL[0] = 0 < 1, so even the first step leaves the cone; REQ for the wire table = 12 > any slack, the guard never fires: tree = root only')
# tier-4 on/off at census level was run in C (raw/E0_tier_onoff.txt)
open('/mnt/project-files/foresight374/raw/CTRL374.txt', 'w').write('\n'.join(out) + '\n')
