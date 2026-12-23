"""Build 613: trit-side census of the seven-bit weight-3 equation
    1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,   1 <= f < ... < k,   0 <= a <= b <= c <= CMAX.
For every multiset a <= b <= c <= CMAX the right side N is odd, and it is a solution exactly when N has binary weight 7
(the 1 is the lowest bit; the other six bits are f..k).  Exhaustive over (CMAX + 1)(CMAX + 2)(CMAX + 3)/6 triples, exact integers.
Each solution is filed by STAGE = number of its six non-unit bits that are >= 18 (A: 6, B: 5, C: 4, D: 3, E: 2, F: 1, box: 0).
usage: trits613.py CMAX OUT.json"""
import sys, json, time
sys.dont_write_bytecode = True
CMAX = int(sys.argv[1]); t0 = time.time()
P = [3 ** i for i in range(CMAX + 1)]; sol = []; n = 0
for c in range(CMAX + 1):
    pc = P[c]
    for b in range(c + 1):
        s = P[b] + pc
        for a in range(b + 1):
            if (P[a] + s).bit_count() == 7: sol.append((a, b, c))
        n += b + 1
def stage(a, b, c):
    N = P[a] + P[b] + P[c]; bits = [i for i in range(N.bit_length()) if N >> i & 1]
    assert bits[0] == 0 and len(bits) == 7
    return bits[1:], sum(x >= 18 for x in bits[1:])
rows = []
for a, b, c in sol:
    bits, hi = stage(a, b, c); rows.append(dict(a=a, b=b, c=c, N=P[a] + P[b] + P[c], bits=bits, hi=hi, stage='box ABCDEF'.split()[0] if hi == 0 else 'FEDCBA'[hi - 1]))
json.dump(dict(cmax=CMAX, triples=n, solutions=rows, wall=round(time.time() - t0, 1)), open(sys.argv[2], 'w'), indent=1)
from collections import Counter
print(f'CMAX {CMAX}: {n} triples, {len(rows)} solutions ({sum(r["a"] == 0 for r in rows)} with a = 0, {sum(r["a"] >= 1 for r in rows)} with a >= 1); largest c {max(r["c"] for r in rows)}; '
      f'by stage {dict(sorted(Counter(r["stage"] for r in rows).items()))}; a >= 1 by stage {dict(sorted(Counter(r["stage"] for r in rows if r["a"] >= 1).items()))}  [{time.time() - t0:.0f}s]')
