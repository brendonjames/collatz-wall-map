"""Build 583: exact decision of every census candidate.
Weight here is the #406 weight: N has ternary digits only 0 and 1, and w of them are 1 (so the digit sum is w and no digit is 2).
Step 1 (exact necessary test): the low 400 ternary digits of N = 2^i + 2^j are the digits of N mod 3^400; their sum must be <= WMAX.
Step 2 (exact): full ternary expansion of the survivors; record digit sum, number of 1s and of 2s.
usage: exact583.py WMAX OUT.txt OUT.json CANDFILE..."""
import sys, json
sys.dont_write_bytecode = True
WMAX = int(sys.argv[1]); M = 3 ** 400
def digits3(N):
    d = []; B = 3 ** 20
    while N:
        N, r = divmod(N, B)
        for _ in range(20): d.append(r % 3); r //= 3
    while d and d[-1] == 0: d.pop()
    return d
def low400(n):
    s = 0
    for _ in range(400): s += n % 3; n //= 3
    return s
cands = set()
for fn in sys.argv[4:]:
    for l in open(fn): i, j, _ = map(int, l.split()); cands.add((i, j))
out = []; sols = {}
for i, j in sorted(cands):
    l4 = low400((pow(2, i, M) + pow(2, j, M)) % M)
    if l4 > WMAX: out.append(f'{i} {j} low400 {l4} DEAD'); continue
    d = digits3(2 ** i + 2 ** j); ones, twos = d.count(1), d.count(2)
    out.append(f'{i} {j} low400 {l4} digitsum {sum(d)} ones {ones} twos {twos}')
    if twos == 0 and ones <= WMAX: sols.setdefault(ones, []).append([i, j])
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
json.dump({str(w): sols.get(w, []) for w in range(1, WMAX + 1)}, open(sys.argv[3], 'w'))
print({w: len(sols.get(w, [])) for w in range(1, WMAX + 1)})
