"""Build 625: three-bit weight 4 at EVERY odd-trit count o (o = number of odd exponents among a, b, c, d), with 580's o = 2 as the regression.
    2^i + 2^j + 2^k = 3^a + 3^b + 3^c + 3^d,   i <= j <= k,   a <= b <= c <= d   (repeats allowed on both sides, as in 580's 4,384 = 3^7 + 1 + 3^7 + 9)
P1 (by hand, re-checked here on residues): 3^odd = 3 and 3^even = 1 (mod 8), so the right side is 4 + 2o (mod 8): 4, 6, 0, 2, 4 for o = 0..4.
   If i >= 3 the left side is 0 (mod 8).  So for every o != 2 the smallest 2-exponent is at most 2: stage A (all 2-exponents large) is EMPTY.
P2: the small-exponent patterns that survive mod 2^T for T = 12: for each o and each multiset of 2-exponents below T (the large ones are 0 mod 2^T),
   is the left side's low part in the set of right-side residues mod 2^T with that o?  (3^x mod 2^T has period 2^(T-2); exact table.)
E1: exact census of every solution with all trit exponents below E (default 160), split by o; each 4-trit sum tested for being a sum of three
   powers of 2 (with repeats) in exact integers, every representation listed.
usage: census625.py OUT.txt OUT.json [E]"""
import sys, json, itertools, time
from collections import Counter
sys.dont_write_bytecode = True
OUT, OUTJ = sys.argv[1], sys.argv[2]; E = int(sys.argv[3]) if len(sys.argv) > 3 else 160
out = []; say = lambda s: (out.append(s), print(s, flush=True)); t0 = time.time()
# ---- P1
r8 = {o: (3 * o + (4 - o)) % 8 for o in range(5)}
chk8 = all(pow(3, x, 8) == (3 if x % 2 else 1) for x in range(64))
say(f'P1 mod 8: 3^odd = 3, 3^even = 1 (checked x < 64: {chk8}); right side = 4 + 2o mod 8: {r8}; a left side with every 2-exponent >= 3 is 0 mod 8, '
    f'so only o = 2 can have all three 2-exponents >= 3 -> stage A is EMPTY for o = 0, 1, 3, 4 (PROVED)')
# ---- P2: surviving small patterns mod 2^T
T = 12; M = 1 << T; per = 1 << (T - 2)
odd_res = sorted({pow(3, x, M) for x in range(1, 2 * per, 2)}); even_res = sorted({pow(3, x, M) for x in range(0, 2 * per, 2)})
pats = {}
for o in range(5):
    S = {0}
    for part in [odd_res] * o + [even_res] * (4 - o):          # sumset, one trit at a time (exact, mod 2^T)
        S = {(x + y) % M for x in S for y in part}
    keep = []
    for s in range(4):                       # s = how many 2-exponents are below T
        for small in itertools.combinations_with_replacement(range(T), s):
            low = sum(1 << e for e in small) % M
            if low in S: keep.append(small)
    pats[o] = keep
    say(f'P2 o = {o}: right side hits {len(S)} of {M} residues mod 2^{T}; small 2-exponent patterns (below {T}) that survive mod 2^{T}: '
        f'{sum(1 for k in keep if len(k) == 0)} with none small, {sum(1 for k in keep if len(k) == 1)} with one, {sum(1 for k in keep if len(k) == 2)} with two, {sum(1 for k in keep if len(k) == 3)} with three')
# ---- E1: exact census below E
P3 = [3 ** x for x in range(E)]
def reps3(V):
    """all i <= j <= k with 2^i + 2^j + 2^k = V"""
    res = []
    for k in range(V.bit_length()):
        R = V - (1 << k)
        if R <= 0: break
        for j in range(k + 1):
            R2 = R - (1 << j)
            if R2 <= 0: break
            if R2 & (R2 - 1) == 0:
                i = R2.bit_length() - 1
                if i <= j: res.append((i, j, k))
    return res
sols = {o: [] for o in range(5)}
for q in itertools.combinations_with_replacement(range(E), 4):
    V = P3[q[0]] + P3[q[1]] + P3[q[2]] + P3[q[3]]
    if bin(V).count('1') > 3: continue
    for r in reps3(V): sols[sum(x & 1 for x in q)].append((V, q, r))
for o in range(5):
    L = sorted(sols[o]); mx = max((v for v, _, _ in L), default=0); mt = max((max(q) for _, q, _ in L), default=-1)
    say(f'E1 o = {o}: {len(L)} solutions with every trit exponent below {E}; largest value {mx}; largest trit exponent {mt}'
        + ('; P1 check: every one has i <= 2' if o != 2 and all(r[0] <= 2 for _, _, r in L) else ('' if o == 2 else '; P1 VIOLATED')))
    for v, q, r in L: say(f'   {v} = 3^{q[0]} + 3^{q[1]} + 3^{q[2]} + 3^{q[3]} = 2^{r[0]} + 2^{r[1]} + 2^{r[2]}')
say(f'time {time.time() - t0:.1f} s')
open(OUT, 'w').write('\n'.join(out) + '\n')
json.dump(dict(E=E, T=T, r8=r8, pats={str(o): [list(p) for p in v] for o, v in pats.items()}, sols={str(o): [[str(v), list(q), list(r)] for v, q, r in sorted(L)] for o, L in sols.items()}), open(OUTJ, 'w'))
