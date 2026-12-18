"""Build 457 P0: exact check of the census candidates; weight histogram; the weight-3 list; pins (checked on residues).
Writes raw/P0.txt."""
import sys
sys.dont_write_bytecode = True
R = '/mnt/project-files/sixbitw3_457/raw/'
def digs(v):
    d = []
    while v: d.append(v % 3); v //= 3
    return d
out = []
def exact(fn):
    hits = {}
    for line in open(fn):
        e = list(map(int, line.split()[1:])); v = sum(2 ** x for x in e); d = digs(v)
        if max(d) <= 1: hits[v] = (e, sum(d), [k for k, t in enumerate(d) if t])
    return hits
H = exact(R + 'P0_census_candidates_k260.txt')
from collections import Counter
hist = Counter(w for _, w, _ in H.values())
out.append(f'census k <= 260 with f = 0: {len(H)} genuine six-bit numbers with all ternary digits in {{0, 1}}; weights {dict(sorted(hist.items()))}')
w3 = sorted((v, e, z) for v, (e, w, z) in H.items() if w == 3)
out.append(f'weight 3 (= 3^a + 3^b + 3^c): {len(w3)} values')
for v, e, z in w3: out.append(f'   {v} = ' + ' + '.join(f'2^{x}' for x in e) + ' = ' + ' + '.join(f'3^{t}' for t in z))
out.append(f'largest top exponent among all genuine hits: {max(e[-1] for e, _, _ in H.values())}; among weight 3: {max((e[-1] for _, e, _ in w3), default=None)}')
Hall = exact(R + 'P0_census_allf_k60.txt')
odd3 = [v for v, (e, w, z) in Hall.items() if w == 3 and e[0] != 0]
out.append(f'pin test (all f, k <= 60): weight-3 hits with f != 0: {len(odd3)} (expected 0: the right side is odd)')
# pins on residues
pins = []
# a >= 1, all free exponents >= 3: LHS = 1 mod 8; RHS = 3 + 2 o3 mod 8 -> o3 = 3 (all of a, b, c odd)
pins.append(('a >= 1, g >= 3: a, b, c all odd (mod 8)', all(((1 - (3 + 2 * o)) % 8 == 0) == (o == 3) for o in range(4))))
# mod 3: 1 + sum_{5 free} (-1)^x == 0 (a >= 1)  <=>  o in {0, 3}
ok = all(((1 + (5 - o) - o) % 3 == 0) == (o in (0, 3)) for o in range(6)); pins.append(('a >= 1: odd count among the 5 free exponents is 0 or 3 (mod 3)', ok))
# a = 0: 2^g + ... + 2^k (5 powers) = 3^b + 3^c, b >= 1; mod 3: sum (-1)^x == 2 == -1  <=>  (#even - #odd) == 2 mod 3 -> o in {0? }
ok2 = [o for o in range(6) if ((5 - o) - o) % 3 == 2]; pins.append((f'a = 0 branch (five-bit weight 2, b >= 1): odd count in {ok2} (mod 3)', ok2 == [0, 3]))
# a = 0, mod 8: 3^b + 3^c = 3^b (1 + 3^m) -> 2 or 4 mod 8 * odd -> g in {1, 2}
pins.append(('a = 0 branch: g in {1, 2} (3^b (1 + 3^m) has 2-part 2 or 4)', all(((1 + pow(3, m, 64)) & -(1 + pow(3, m, 64))) in (2, 4) for m in range(1, 200))))
for s, ok in pins: out.append(f'pin [{"OK" if ok else "FAIL"}] {s}')
open(R + 'P0.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
