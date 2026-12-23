"""Build 400 P0: why Key 2-naive (score a system by how thin its pinned limit set is) cannot separate the lethal controls.
(a) cylinder counts / measures / dimensions of the pinned sets of B32 (ratio 9/8) and B5 (ratio 5/4), depth m <= 20, exact enumeration;
(b) 3x+1 and 5x+1: the parity-word map x -> (x_t mod 2)_{t<m} is a bijection Z/2^m -> {0,1}^m for both (m <= 20 exhaustive),
    so h = Q5^{-1} o Q3 is an isometry of Z_2 and every parity cylinder has measure 2^-m in both; yet 5x+1 has positive cycles 13, 17;
(c) the ghosts -5, -9 are points of the B32 pinned set, and -5 + 8^m t (t >= 1, positive) relays >= m steps (m <= 20, t <= 50)."""
import os, sys, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))   # edited 2026-12-23 (Build 635): own folder, was the fixed shop path
sys.path.insert(0, HERE)
from lib400 import cylinders, b32, tc, S2
from fractions import Fraction
import math
RAW = os.path.join(os.path.dirname(HERE), 'raw')
out = []; say = lambda s: (out.append(s), print(s, flush=True))
t0 = time.time()
lv = {k: cylinders(k, 20, keep_levels=True) for k in ('B32', 'B5')}
for name, q in (('B32', 8), ('B5', 4)):
    cnt = [len(lv[name][m]) for m in range(21)]
    assert cnt == [2 ** m for m in range(21)]
    meas = Fraction(cnt[20], q ** 20)
    say(f'(a) {name}: live depth-m cylinders = 2^m for m = 0..20 (exact enumeration); measure at m = 20 = {meas} = (2/{q})^20; '
        f'box dimension log 2 / log {q} = {math.log(2)/math.log(q):.6f}')
say(f'(a) VERDICT: counts are identical (2^m both), but the brief\'s "identical measure 4^-m, dimension 1/3" holds only for B32; '
    f'B5 has measure 2^-m and dimension 1/2.  B5 is the FATTER set, and it is B5 that has positive cycles: thinness points the wrong way at best.')
def parity_word(x, m, a):
    w = 0
    for t in range(m):
        w |= (x & 1) << t; x = tc(x, a)
    return w
for m in (8, 12, 16, 20):
    M = 2 ** m
    ok = all(len(set(parity_word(x, m, a) for x in range(M))) == M for a in (3, 5)) if m <= 16 else None
    if m == 20:   # 2^20: check bijection for both via a bytearray
        ok = True
        for a in (3, 5):
            seen = bytearray(M)
            for x in range(M): seen[parity_word(x, m, a)] = 1
            ok &= all(seen)
    say(f'(b) m = {m}: parity-word map is a bijection Z/2^{m} -> {{0,1}}^{m} for 3x+1 and for 5x+1: {ok}')
    assert ok
# h = Q5^-1 o Q3 respects every congruence level: x = x' mod 2^k  <=>  h(x) = h(x') mod 2^k (k <= 16)
m = 16; M = 2 ** m
inv5 = [0] * M
for x in range(M): inv5[parity_word(x, m, 5)] = x
h = [inv5[parity_word(x, m, 3)] for x in range(M)]
iso = all((h[x] - h[x ^ (1 << k)]) % (2 ** (k + 1)) != 0 and (h[x] - h[x ^ (1 << k)]) % (2 ** k) == 0 for x in range(0, M, 97) for k in range(m))
say(f'(b) h = Q5^-1 o Q3 mod 2^16 preserves the exact 2-adic distance of every tested pair (|x - x\'|_2 = |h(x) - h(x\')|_2): {iso}; h(13) = {h[13]}, h(17) = {h[17]}')
assert iso
for c in (13, 17):
    x, orb = c, []
    for _ in range(7): orb.append(x); x = tc(x, 5)
    assert x == c
    say(f'(b) 5x+1 positive cycle through {c}: {orb}; 3x+1 has the same cylinder measures, so measure cannot see this cycle')
def relay_len(y, cap):
    n = 0
    while n < cap:
        y2 = b32(y)
        if y2 is None: break
        y, n = y2, n + 1
    return n
assert b32(-5) == -5 and b32(-9) == -9
bad = 0
for mm in range(1, 21):
    for t in range(1, 51):
        bad += relay_len(-5 + 8 ** mm * t, mm + 3) < mm or relay_len(-9 + 8 ** mm * t, mm + 3) < mm
say(f'(c) ghosts: -5 and -9 are fixed by the relay (points of the pinned set); -5 + 8^m t and -9 + 8^m t (t = 1..50, m = 1..20) relay >= m steps: '
    f'failures {bad}.  Every neighbourhood of a ghost holds positive integers, so no topological / measure key can separate them.')
assert bad == 0
say(f'P0 done in {time.time()-t0:.0f}s: Key 2-naive fails C3 (ghost neighbourhoods) and C4 (5x+1 and B5 are as thin or thinner, with positive cycles).')
if '--write-log' in sys.argv:   # edited 2026-12-23 (Build 635): a plain run no longer rewrites the archived results
    open(f'{RAW}/P0_naive.txt', 'w').write('\n'.join(out) + '\n')
