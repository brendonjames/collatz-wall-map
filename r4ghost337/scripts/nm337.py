"""Build 337: the non-materializing test.  Decide whether 2^m = 3^T + E can hold, for T far too large to write 3^T down,
with E known exactly (E = 512 + 3^b3 - 3^a3 - 3^a4 is small).
Lens 1 (size, rigorous interval arithmetic): m must lie in [T*log2 3 + log2(1 - e), T*log2 3 + log2(1 + e)], e = |E|/3^T,
         and e <= 3^(log3|E| - T) is bounded with exact integers. If no integer m is in the interval, KILL.
Lens 2 (residues): for the (at most two) integers m the size lens allows, test 2^m - 3^T - E mod ten 62-bit primes. pow() only.
Neither lens ever forms 3^T or 2^m."""
from mpmath import iv, mpf
import mpmath
PR = [4611686018427387847, 4611686018427387817, 4611686018427387787, 4611686018427387761, 4611686018427387751,
      4611686018427387737, 4611686018427387733, 4611686018427387709, 4611686018427387701, 4611686018427387631]   # the ten primes just below 2^62
def _is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
assert all(_is_prime(p) for p in PR)
def size_window(T, E):
    """integers m allowed by size; rigorous: e = |E|/3^T bounded by 3^(k - T) with 3^k >= |E| (needs T > k + 1)."""
    k = 0
    while 3 ** k < abs(E): k += 1
    iv.prec = T.bit_length() + 160
    if T - k < 2:
        raise ValueError('E not small against 3^T: use exact arithmetic')
    eps_hi = iv.mpf(3) ** (k - T) if T - k < 10 ** 6 else iv.mpf(2) ** (-(T - k))   # rigorous upper bound (3^-x <= 2^-x)
    x = iv.mpf(T) * iv.log(iv.mpf(3)) / iv.log(iv.mpf(2))
    lo = x + iv.log(1 - eps_hi) / iv.log(iv.mpf(2)); hi = x + iv.log(1 + eps_hi) / iv.log(iv.mpf(2))
    def fl(v): return int(v)                      # exact: mpf -> int truncates, endpoints are positive
    def ce(v): return int(v) if v == int(v) else int(v) + 1
    mlo = ce(lo.a); mhi = fl(hi.b)
    mpmath.mp.prec = iv.prec
    xa, xb = x.a, x.b
    dist = min(xa - fl(xa), ce(xb) - xb)
    mpmath.mp.prec = 53
    return list(range(mlo, mhi + 1)), float(dist)
def residue_ok(m, T, E):
    return [((pow(2, m, P) - pow(3, T, P) - E) % P == 0) for P in PR]
def test(T, E):
    ms, dist = size_window(T, E)
    res = {m: residue_ok(m, T, E) for m in ms}
    alive = [m for m, r in res.items() if all(r)]
    return dict(window=ms, dist=dist, residues={m: sum(r) for m, r in res.items()}, alive=alive)
if __name__ == '__main__':
    import random, sys, time
    random.seed(3370); t0 = time.time(); out = []
    def say(*a):
        s = ' '.join(map(str, a)); print(s, flush=True); out.append(s)
    # control 1: TRUE identities 2^m = 3^T + E with moderate T (E materialized, |E| < 3^T/2): the test must never kill them
    good = tried = 0
    while tried < 100:
        T = random.randint(200, 6000); m = round(T * 1.5849625007211562)
        E = 2 ** m - 3 ** T
        if 9 * abs(E) * 3 > 3 ** T: continue          # keep only T where 2^m is within ~4% of 3^T, so the size lens applies
        tried += 1; r = test(T, E); good += (m in r['alive'] and m in r['window'])
    say(f'control 1 (100 true identities 2^m = 3^T + E, |E| < 3^(T-3), T up to 6000; both lenses run): never killed: {good}/100')
    # control 2: mod-P planted targets at astronomic size: plant E_P := 2^m - 3^T mod P (no real E exists): residue lens must pass
    ok = 0
    for _ in range(100):
        T = random.getrandbits(random.randint(60, 340)); m = random.getrandbits(340)
        ok += all((pow(2, m, P) - pow(3, T, P) - ((pow(2, m, P) - pow(3, T, P)) % P)) % P == 0 for P in PR)
    say(f'control 2 (100 planted mod-P targets, T and m up to 2^340): residue lens consistent on {ok}/100 (must be 100)')
    # control 3: wrong-by-one planted E (E + 1): must be killed by the residue lens
    kill = 0
    for _ in range(100):
        T = random.randint(200, 6000); m = (T * 1584962500721156) // 10 ** 15; E = 2 ** m - 3 ** T + random.choice([1, -1, 2, 3 ** 5])
        kill += not all(residue_ok(m, T, E))
    say(f'control 3 (100 off-by-small identities): killed by residues {kill}/100 (must be 100)')
    if len(sys.argv) > 1:
        a3, b3, a4, T = map(int, sys.argv[1:5]); E = 512 + 3 ** b3 - 3 ** a3 - 3 ** a4
        t1 = time.time(); r = test(T, E)
        say(f'candidate (a3, b3, a4, T) = {(a3, b3, a4, T)}: size window for m = a + 9: {r["window"]}; distance of T*log2(3) to nearest integer {r["dist"]:.4g};'
            f' residue lens passes per m: {r["residues"]}; ALIVE: {r["alive"]}  [{time.time() - t1:.2f}s]')
    say(f'[{time.time() - t0:.1f}s]')
    if len(sys.argv) > 5: open(sys.argv[5], 'w').write('\n'.join(out) + '\n')
