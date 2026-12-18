"""Build 527 E2: refine the three-lens join survivors with the 480-wheel lenses 97 * 414721 * 23041.
Each survivor (a, c, b, d) of the join claims 2^i + 2^j + 2^k = V := 3^a + 3^c + 3^b + 3^d with exactly one of i, j, k odd.
All three primes have 2-clock dividing 480 (48, 160, 480), and 480 is even, so exponent parity survives reduction mod 480.
So V mod M (M = 97 * 414721 * 23041) must lie in R480 = { 2^i + 2^j + 2^k mod M : i, j, k mod 480, exactly one odd }.
A survivor whose V mod M is outside R480 is dead (exact: V is computed from exact powers mod M).
usage: refine527.py SURVFILE OUT.txt [plant a c b d i j k]"""
import sys, numpy as np, random, re
M = 97 * 414721 * 23041
p2 = np.array([pow(2, e, M) for e in range(480)], dtype=np.uint64)
ev, od = p2[0::2], p2[1::2]
iu = np.triu_indices(240)                      # unordered even pairs j <= k
pairs = (ev[iu[0]] + ev[iu[1]]) % np.uint64(M)
R = np.unique(((od[:, None] + pairs[None, :]) % np.uint64(M)).reshape(-1))
out = [f'M = 97 * 414721 * 23041 = {M}; |R480| = {len(R)} (density {len(R) / M:.3e})']
def inR(v): i = np.searchsorted(R, np.uint64(v)); return i < len(R) and int(R[i]) == v
surv = [tuple(int(x) for x in l.split()[1:5]) for l in open(sys.argv[1]) if l.startswith('SURV')]
uniq = sorted(set(surv))
alive = [s for s in uniq if inR(sum(pow(3, e, M) for e in s) % M)]
out.append(f'join survivors {len(surv)} ({len(uniq)} distinct (a, c, b, d)); alive after the 480-wheel lenses: {len(alive)}')
for s in alive: out.append(f'  ALIVE {s}')
# control: the same membership test on a planted identity (V = 3^a + 3^c + 3^b + 3^d shifted by a planted 2^i + 2^j + 2^k - V0)
if len(sys.argv) > 3:
    a, c, b, d, i, j, k = map(int, sys.argv[4:11])
    V0 = pow(3, a, M) + pow(3, c, M) + pow(3, b, M) + pow(3, d, M); E = (V0 - pow(2, i, M) - pow(2, j, M) - pow(2, k, M)) % M
    out.append(f'plant ({a}, {c}, {b}, {d} | {i}, {j}, {k}): V - E = 2^i + 2^j + 2^k mod M in R480: {inR((V0 - E) % M)}')
# lethal: every genuine small identity 3^a + 3^c + 3^b + 3^d = 2^i + 2^j + 2^k (a, b odd, c, d even, one odd exponent, all < 30)
pw2 = {2 ** e: e for e in range(80)}; gen = []
for a in range(1, 30, 2):
    for c in range(0, 30, 2):
        for b in range(a, 30, 2):
            for d in range(0, 30, 2):
                V = 3 ** a + 3 ** c + 3 ** b + 3 ** d
                for i in range(V.bit_length()):
                    for j in range(i, V.bit_length()):
                        r = V - 2 ** i - 2 ** j
                        if r > 0 and r in pw2 and pw2[r] >= j and (i % 2 + j % 2 + pw2[r] % 2) == 1: gen.append((a, c, b, d, i, j, pw2[r]))
gpass = sum(inR(sum(pow(3, e, M) for e in g[:4]) % M) for g in gen)
out.append(f'lethal: genuine small identities (exponents < 30) found by brute force: {len(gen)}; passing the 480-wheel test: {gpass}')
rnd = random.Random(527); hits = sum(inR(rnd.randrange(M)) for _ in range(200000))
out.append(f'random residues landing in R480: {hits} of 200000 (density check)')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
