"""Build 337 E1: fixed (a3, c1) slices of the ghost, over ALL (a, a4, c2), by finite lenses.
Slice equation:  2^(a+9) - C = 3^a4 (3^c2 - 1),   C = 512 + 3^a3 (3^c1 - 1)  fixed,   a = 0 mod 2*3^(a3-1) (G1), a + 9 >= 1467.
Exponent clock E. Lenses: every prime p < PMAX (p != 2, 3) whose 2-clock and 3-clock both divide E, plus the 2-adic lens mod 2^(v2(E)+2)
(3^x mod 2^k has period 2^(k-2); the left side is -C there because a + 9 >= k).  A residue triple (a, a4, c2) mod E survives iff every
lens agrees.  Hash matching: equal residue vectors always give equal hashes, so a KILL (zero matches) is exact; a hash collision could
only fake a survival, never a kill.   Usage: slice337.py E PMAX tag"""
import sys, time, json
import numpy as np
from sympy import primerange
E, PMAX, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
def v(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
t0 = time.time()
primes = [p for p in primerange(5, PMAX) if pow(2, E, p) == 1 and pow(3, E, p) == 1]
k2 = v(E, 2) + 2
lens = [(p, False) for p in primes] + [(1 << k2, True)]
rng = np.random.default_rng(337)
KEY = rng.integers(1, 2 ** 62, size=len(lens), dtype=np.int64).astype(np.uint64)
x = np.arange(E)
H = np.zeros(E * E, dtype=np.uint64)
T3 = []; T2 = []
for (m, is2), key in zip(lens, KEY):
    t3 = np.array([pow(3, int(i), m) for i in range(E)], dtype=np.int64)
    t2 = np.array([pow(2, int(i), m) for i in range(E)], dtype=np.int64)
    T3.append(t3); T2.append(t2)
    R = (t3[:, None] * ((t3[None, :] - 1) % m)) % m          # [a4, c2]
    H += R.reshape(-1).astype(np.uint64) * key
Hs = np.sort(H)
say_out = []
def say(*a):
    s = ' '.join(map(str, a)); print(s, flush=True); say_out.append(s)
say(f'# E = {E}; lens primes below {PMAX} with both clocks dividing E: {len(primes)} {primes[:12]}{"..." if len(primes) > 12 else ""}; 2-adic lens mod 2^{k2}; [{time.time()-t0:.1f}s]')
def slice_count(a3, c1, anchor=False):
    C = 512 + 3 ** a3 * (3 ** c1 - 1)
    g = np.gcd(E, 2 * 3 ** (a3 - 1))
    A = np.arange(0, E, g) if not anchor else np.array([0])
    L = np.zeros(len(A), dtype=np.uint64)
    for (m, is2), key, t2 in zip(lens, KEY, T2):
        if is2: r = np.full(len(A), (-C) % m if not anchor else (2 ** 9 - C) % m, dtype=np.int64)
        else: r = (t2[(A + 9) % E] - C % m) % m
        L += r.astype(np.uint64) * key
    cnt = np.searchsorted(Hs, L, 'right') - np.searchsorted(Hs, L, 'left')
    return int(cnt.sum()), int((cnt > 0).sum()), len(A)
rows = []
for a3 in range(7, 16):
    line = []
    for c1 in range(1, 21):
        tot, alive_a, na = slice_count(a3, c1); rows.append(dict(a3=a3, c1=c1, triples=tot, a_alive=alive_a, a_res=na))
        line.append(tot)
    say(f'a3 = {a3:2d}: surviving (a, a4, c2) triples mod E for c1 = 1..20: {line}')
closed = sum(1 for r in rows if r['triples'] == 0)
say(f'closed slices: {closed} / {len(rows)}')
# lethal control: the anchor world a = 0 EXACTLY (honest 2-adic left side 2^9 - C = -3^a3 (3^c1 - 1)): the cancellation tuple
# a4 = b3, c2 = -c1 solves every lens, so the slice must SURVIVE there.  It is not a real solution (c2 < 0); it is the local shadow of 2^8.
for a3, c1 in ((7, 1), (11, 6), (15, 20)):
    tot, al, na = slice_count(a3, c1, anchor=True)
    say(f'control: anchor world (a = 0 exactly) for slice a3 = {a3}, c1 = {c1}: surviving (a4, c2) pairs {tot} (must be > 0)')
say(f'[{time.time() - t0:.1f}s]')
open(f'/mnt/project-files/r4ghost337/raw/{TAG}.txt', 'w').write('\n'.join(say_out) + '\n')
json.dump(rows, open(f'/mnt/project-files/r4ghost337/raw/{TAG}.json', 'w'))
