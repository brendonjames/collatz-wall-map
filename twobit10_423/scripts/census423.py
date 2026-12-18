"""Build 423 P0: exact census of S_3(2^i + 2^j) for 0 <= i < j <= 800 at weight 10 (and the true {0,1} hits for every
weight <= 12), plus the mod-8 parity pins for weight 10."""
import sys, collections
sys.dont_write_bytecode = True
import gmpy2
out = []
def say(s): print(s); out.append(s)
J = 800; hits = collections.defaultdict(list); true01 = collections.defaultdict(list)
for j in range(1, J + 1):
    for i in range(j):
        d = gmpy2.digits(gmpy2.mpz(2) ** i + gmpy2.mpz(2) ** j, 3)
        s = sum(map(int, d))
        if s <= 12:
            hits[s].append((i, j))
            if '2' not in d: true01[s].append((i, j))
for s in sorted(hits): say(f'S3 = {s:2d}: {len(hits[s])} pairs; digits all in {{0,1}}: {true01[s]}')
say(f'weight 10: {len(hits[10])} pairs, all with a digit 2: {not true01[10]}; first/last: {hits[10][:6]} ... {hits[10][-4:]}')
# parity: 10 powers of 3 with o odd exponents sum to 10 + 2o mod 8
pins = {}
for i in range(0, 6):
    lhs = {(2 ** i + 2 ** j) % 8 for j in range(i + 1, i + 12)}
    pins[i] = sorted(o for o in range(11) if (10 + 2 * o) % 8 in lhs)
say(f'mod-8 parity pins (allowed odd-exponent counts o by i; i >= 3 same as i = 3): {pins}')
say(f'i = 0 impossible (odd left side, even right side): {pins[0] == []}')
open('/mnt/project-files/twobit10_423/raw/P0_census.txt', 'w').write('\n'.join(out) + '\n')
