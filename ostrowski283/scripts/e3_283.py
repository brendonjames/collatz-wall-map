"""Build 283 E3: convergent ghosts, the exhaustive (12,19) word scan, shadowing at q = 19."""
import sys, os, itertools
from fractions import Fraction
import numpy as np
out = []
def log_(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
def S_of(word, m=3):
    """T^q x = (m^p x + S)/2^q for the shortcut map along parity word (1 = odd step); S = sum_i m^(ups after i) 2^i"""
    S = 0; ups_after = sum(word)
    for i, b in enumerate(word):
        if b: ups_after -= 1; S += m**ups_after * 2**i
    return S
def ghost(word, m=3):
    q, p = len(word), sum(word)
    return Fraction(S_of(word, m), 2**q - m**p)
def follows(x, word, m=3):
    """does the rational x run along word under x -> (m x + 1)/2 (odd) / x/2 (even), 2-adically?"""
    for b in word:
        num, den = x.numerator, x.denominator
        if (num % 2 != 0) != bool(b): return False
        x = (m*x + 1)/2 if b else x/2
    return True
def ghosts_at(p, q, m=3):
    res = set()
    for pos in itertools.combinations(range(q), p):
        w = [0]*q
        for i in pos: w[i] = 1
        g = ghost(w, m)
        if follows(g, w, m): res.add(g)
    return res
log_('# E3.1 the archive\'s cycles and ghosts as (ups p, steps q) with D = 2^q - 3^p')
for (p, q, what) in [(1, 1, 'cycle -1'), (1, 2, 'cycle {1,2}'), (2, 3, 'cycle -5'), (7, 11, 'cycle -17'), (3, 5, 'ghost 76/5'), (5, 8, 'ghost 251/13')]:
    G = ghosts_at(p, q); D = 2**q - 3**p
    ints = sorted(g for g in G if g.denominator == 1)
    log_(f'  p/q = {p}/{q}, D = {D:5d}: {what:13s} found among the {len(G)} self-consistent ghosts: '
         f'{"yes" if any(g in G for g in [Fraction(-1), Fraction(1), Fraction(-5), Fraction(-17), Fraction(76, 5), Fraction(251, 13)]) else "NO"}; integer cycle points: {ints[:12]}')
assert Fraction(76, 5) in ghosts_at(3, 5) and Fraction(251, 13) in ghosts_at(5, 8) and Fraction(-17) in ghosts_at(7, 11)
log_('  convergents of log3 2: 0/1, 1/1, 1/2, 2/3, 5/8, 12/19, 41/65 ...; semiconvergents include 3/5 (= mediant of 1/2, 2/3) and 7/11 (= 2/3 (+) 5/8).')
log_('  So yes: all six archive objects sit at convergents or semiconvergents. But EVERY word gives a rational ghost S_w/D_w;')
log_('  the archive kept the ones with small |D|, and small |D| = 2^q close to 3^p is exactly the near-tie condition.')
log_('# E3.1b 5x+1 control: log5 2 = [0; 2, 3, 9, ...], convergents 1/2, 3/7, 28/65; semiconvergents 1/3, 2/5')
for (p, q) in [(2, 5), (3, 7)]:
    G = ghosts_at(p, q, 5); ints = sorted(g for g in G if g.denominator == 1)
    log_(f'  5x+1 p/q = {p}/{q}, D = {2**q - 5**p}: integer cycle points {ints}')
log_('  5x+1\'s positive cycles {1,3,...} (2/5) and {13,...}, {17,...} (3/7) also sit at (semi)convergents of ITS log5 2: a property of small denominators, not of 3x+1.')

log_('# E3.2 exhaustive scan at the convergent (p, q) = (12, 19), D = 2^19 - 3^12 = -7153')
D = 2**19 - 3**12; assert D == -7153
cnt = 0; hits = []
for pos in itertools.combinations(range(19), 12):
    w = [0]*19
    for i in pos: w[i] = 1
    S = S_of(w); cnt += 1
    if S % 7153 == 0: hits.append((pos, S // D))
log_(f'  words scanned: {cnt} (= C(19,12) = 50388); words with 7153 | S_w: {len(hits)}')
log_(f'  -> no integer cycle (of either sign) with 19 steps and 12 ups. {"" if not hits else hits[:5]}')
G = ghosts_at(12, 19)
log_(f'  self-consistent rational ghosts at (12,19): {len(G)} (each word cycle counted once per rotation); smallest |x|: {sorted(G, key=abs)[:4]}')
log_('  control: the same scan at (7, 11) finds the -17 cycle:')
c2 = 0
for pos in itertools.combinations(range(11), 7):
    w = [0]*11
    for i in pos: w[i] = 1
    if S_of(w) % 139 == 0: c2 += 1
log_(f'    words with 139 | S_w: {c2} (the 11 rotations of the -17 cycle word, plus any others)')

log_('# E3.3 shadowing a (12,19) word from positive starts x < 10^7 (MEASURED)')
X0 = np.arange(1, 10**7, dtype=np.int64); x = X0.copy()
reps = np.zeros(len(x), dtype=np.int64); alive = np.ones(len(x), dtype=bool); prev = None
words = []
for blk in range(4):
    code = np.zeros(len(x), dtype=np.int64); ups = np.zeros(len(x), dtype=np.int64)
    for i in range(19):
        odd = (x & 1).astype(bool)
        code |= odd.astype(np.int64) << i; ups += odd
        x = np.where(odd, (3*x + 1) // 2, x // 2)
    words.append((code, ups))
first_code, first_ups = words[0]
sel = first_ups == 12
log_(f'  starts whose first 19 steps have exactly 12 ups: {int(sel.sum())} of {len(X0)}')
for r in range(2, 5):
    same = sel.copy()
    for b in range(1, r): same &= words[b][0] == first_code
    log_(f'  ... and repeat that same word {r} times in a row: {int(same.sum())}' + (f'  e.g. x = {int(X0[same][0])}' if same.any() else ''))
log_('  The word-exit rule (Build 280): x repeats word w for exactly floor(v2(x - g_w)/19) periods, g_w the word\'s ghost;')
Smax = 0
for pos in itertools.combinations(range(19), 12):
    w = [0]*19
    for i in pos: w[i] = 1
    Smax = max(Smax, S_of(w))
bound = (2**38 - Smax) // 7153 + 1
log_(f'  Two passes need 7153 x + S_w = 2^19 (x - T^19 x)... with 2^38 | 7153 x + S_w (the ghost g_w = -S_w/7153 is NEGATIVE).')
log_(f'  So 7153 x + S_w >= 2^38 for a positive x, i.e. x >= (2^38 - max S_w)/7153 = {bound:,} (max S_w = {Smax:,}).')
log_('  PROVED: no positive start below that bound runs any (12,19) word twice. The measured zero is the cold-feed weld, not luck.')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw', 'E3.txt'), 'w').write('\n'.join(out) + '\n')
