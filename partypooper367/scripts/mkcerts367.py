# Build 367: offline factor certificates (sympy, timed) for the standard-library gauntlet.
# The gauntlet re-verifies every certificate at run time: product == number, every factor passes a strong probable-prime test.
import sys, math, random, json
sys.path.insert(0, '/mnt/project-files/frobmod366/scripts')
from lib366 import factor, run_word, run_pxplus1, champ_y0, triple
CERTS = {}
def cert(n, secs=8):
    n = abs(n)
    if n <= 1: return True
    if n in CERTS: return True
    f = factor(n, secs)
    if f is None: return False
    CERTS[n] = sorted(p for p, e in f.items() for _ in range(e))
    return True
# G5: #406 splits, n <= 64
for n in range(1, 65):
    assert cert(2 ** n - 1)
    D = 0; x = 2 ** n
    while x: x //= 3; D += 1
    assert cert(2 ** n - 3 ** (D - 1))
# G6: four-term family, the 364 recipe; keep the first 12 that factor
rng = random.Random(364); G6 = []
while len(G6) < 12:
    i = rng.randrange(0, 6); m = rng.randrange(20, 80); x = rng.randrange(5, 40); y = x + rng.randrange(5, 40); a1 = rng.randrange(0, 6)
    A = 2 ** i * (1 + 2 ** m); B = 3 ** a1 * (1 + 3 ** x + 3 ** y); g = math.gcd(A, B); A //= g; B //= g
    if all(cert(v, 5) for v in (A, B, A + B)): G6.append((i, m, x, y, a1))
# G8: trajectory identities
G8 = {}
def keep(name, items):
    G8[name] = []
    for t, a, b, c in items:
        A, B, C, g = triple(a, b, c)
        if all(cert(v, 6) for v in (A, B, C)): G8[name].append(t)
for x0 in (27, 71):
    keep(f'3x+1 x0={x0}', [(t, 3 ** U * x0, C, 2 ** K * x) for t, U, K, x, C in run_pxplus1(3, x0, 200) if True][:200])
keep('5x+1 x0=7', [(t, 5 ** U * 7, C, 2 ** K * x) for t, U, K, x, C in run_pxplus1(5, 7, 100) if t % 5 == 0])
keep('C2 u0=3', [(t, 3 ** t * 3, C, 2 ** t * z) for t, z, C, d in run_word('C2', 3, 100) if t % 5 == 0])
z0 = champ_y0() + 7
keep('B32 champion', [(t, 9 ** t * z0, C, 8 ** t * z) for t, z, C, d in run_word('B32', z0, 100) if t % 6 == 0 or t == 76])
# G9: 3^p + 1, p prime
G9 = []
for p in range(2, 200):
    if all(p % d for d in range(2, int(p ** 0.5) + 1)) and cert(3 ** p + 1, 6): G9.append(p)
json.dump({'CERTS': {str(k): v for k, v in CERTS.items()}, 'G6': G6, 'G8': G8, 'G9': G9}, open('/mnt/project-files/partypooper367/raw/certs367.json', 'w'))
print('certs', len(CERTS), 'primes', sum(len(v) for v in CERTS.values()), 'G6', len(G6), 'G8', {k: len(v) for k, v in G8.items()}, 'G9', len(G9), G9[-1])
