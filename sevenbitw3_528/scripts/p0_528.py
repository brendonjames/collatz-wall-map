"""Build 528 P0: exact check of the seven-bit weight-3 census candidates, the mod 8 / mod 3 pins, and a brute-force cross-check.
usage: p0_528.py CANDFILE KMAX OUT.txt OUT.json"""
import sys, json, itertools
cand = [tuple(int(x) for x in l.split()[1:]) for l in open(sys.argv[1]) if l.startswith('C ')]
KMAX = int(sys.argv[2]); out = []; say = lambda s: (print(s), out.append(s))
def three_pow3(N):
    """all (a <= b <= c) with 3^a + 3^b + 3^c = N"""
    d = []; x = N
    while x: d.append(x % 3); x //= 3
    if sum(d) > 3: return []
    exps = [i for i, v in enumerate(d) for _ in range(v)]
    res = set()
    if len(exps) == 3: res.add(tuple(exps))
    # a digit pattern with digit sum < 3 can still be three powers via 3^e = 3^(e-1) + 3^(e-1) + 3^(e-1): only the one-digit case
    if len(exps) == 1 and exps[0] >= 1: res.add((exps[0] - 1,) * 3)
    if len(exps) == 2:   # 3^e + 3^f with one of them split?  3^e = 3 * 3^(e-1) needs three terms: not possible with 2 -> 3 terms unless split into 3: no
        pass
    return sorted(res)
sols = []
for t in cand:
    N = 1 + sum(2 ** e for e in t); r = three_pow3(N)
    for abc in r: sols.append(dict(bits=[0] + list(t), N=N, abc=list(abc)))
say(f'census KMAX = {KMAX}: {len(cand)} candidates from the mod 3^39 filter, {len(sols)} exact solutions')
for s in sols: say(f"  {s['N']} = 1 + " + ' + '.join(f'2^{e}' for e in s['bits'][1:]) + ' = ' + ' + '.join(f'3^{a}' for a in s['abc']))
# brute-force cross-check of the census up to k <= 40 (independent of the C filter)
bf = []
for t in itertools.combinations(range(1, 41), 6):
    N = 1 + sum(2 ** e for e in t)
    if three_pow3(N): bf.append(N)
c40 = sorted(s['N'] for s in sols if max(s['bits']) <= 40)
say(f'brute force over all 6-subsets of 1..40: {len(bf)} solutions; census restricted to k <= 40: {len(c40)}; identical: {sorted(bf) == c40}')
# pins
# mod 8: RHS = 3 + 2*o3 (o3 = number of odd trit exponents); LHS = 1 + 2^f + 2^g + 2^h mod 8 (only bits 1, 2 matter)
pin8 = all((3 + 2 * sum(a % 2 for a in s['abc'])) % 8 == (1 + sum(2 ** e for e in s['bits'][1:])) % 8 for s in sols)
# mod 3: if a >= 1 then RHS == 0 mod 3, LHS == 1 + #even bits - #odd bits (over the six nonzero bits)
pin3 = all((1 + sum(1 if e % 2 == 0 else -1 for e in s['bits'][1:])) % 3 == 0 for s in sols if min(s['abc']) >= 1)
odd_counts = sorted(set(sum(e % 2 for e in s['bits'][1:]) for s in sols if min(s['abc']) >= 1))
say(f'mod 8 pin (3 + 2 * #odd trits == 1 + 2^f + 2^g + 2^h mod 8) holds on every solution: {pin8}')
say(f'mod 3 pin for a >= 1 (1 + #even - #odd == 0 mod 3, i.e. #odd among six free bits in {{2, 5}}) holds: {pin3}; observed odd counts {odd_counts}')
a0 = [s for s in sols if min(s['abc']) == 0]
say(f'branch a = 0: {len(a0)} solutions; branch a >= 1: {len(sols) - len(a0)}')
json.dump(dict(KMAX=KMAX, ncand=len(cand), sols=sols, bf40=len(bf), pin8=pin8, pin3=pin3, odd_counts=odd_counts), open(sys.argv[4], 'w'), indent=1)
open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
