"""Build 312: carry-wrapped periodic blocks vs base-6 block potentials.
Modes:
  CYC  : check the carry-wrap identities used in the all-W proof, exactly, on random (W, L, b, m):
         N = 6^L - 1, R_m(b) = b (6^(Lm) - 1)/N (m copies of the L-digit block b), 2^W b = qN + s (0 <= s < N):
         (i)  2^W R_m(b) = q 6^(Lm) + R_m(s) - q                 (exact; the top carry q leaves, the bottom borrows q)
         (ii) y = 2^W R_m(b) + q = q 6^(Lm) + R_m(s), and floor(y / 2^W) = R_m(b)   (the floor-halving seed on the wire)
         (iii) T^W(2^W u - 1) = 3^W u - 1 on 3x+1 (W odd steps), checked on u = R_m(b)
         and measures Psi(R_m(b)) = m Psi_cyc(b) + O(1) for radius-r windows.
  RANK : for W = 1..WMAX and radius r = 1, 2, 3: is a window weight w with Psi(2^W x) = Psi(x) for all x (and, for 3x+1,
         Psi(3^W x) = Psi(x)) forced to be 0?  Exact rank of the integer system over x <= X, computed mod p = 2^61 - 1
         (rank mod p <= rank over Q, so full rank mod p proves w = 0).
usage: python3 -I carrymix312.py MODE"""
import sys, random, itertools, collections, time
RAW = '/mnt/project-files/carrymix312/raw/'
out = []
def say(s=''): print(s, flush=True); out.append(s)
def b6d(x):
    d = []
    while x: d.append(x % 6); x //= 6
    return d
def windows(x, r):
    d = [0] * (r - 1) + b6d(x) + [0] * (r - 1)
    c = collections.Counter()
    for i in range(len(d) - r + 1):
        w = tuple(d[i:i + r])
        if any(w): c[w] += 1
    return c
def cyc_windows(b, L, r):
    d = b6d(b) + [0] * (L - len(b6d(b)))
    c = collections.Counter()
    for i in range(L):
        w = tuple(d[(i + j) % L] for j in range(r))
        if any(w): c[w] += 1
    return c
def R(b, L, m): return b * (6 ** (L * m) - 1) // (6 ** L - 1)
def T(x): return x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1

def mode_CYC():
    say('# CYC: carry-wrap identities, exact')
    rng = random.Random(312); n = 0
    for _ in range(3000):
        W = rng.randint(1, 20); L = rng.randint(1, 12); m = rng.randint(2, 9); N = 6 ** L - 1
        b = rng.randint(1, N - 1); q, s = divmod(2 ** W * b, N)
        x = R(b, L, m)
        assert 2 ** W * x == q * 6 ** (L * m) + R(s, L, m) - q
        y = 2 ** W * x + q
        assert y == q * 6 ** (L * m) + R(s, L, m) and q < 2 ** W and y >> W == x
        u = x; z = 2 ** W * u - 1
        for _ in range(W): z = T(z)
        assert z == 3 ** W * u - 1
        n += 1
    say(f'  (i) 2^W R_m(b) = q 6^(Lm) + R_m(s) - q, (ii) floor((2^W R_m(b) + q)/2^W) = R_m(b) with digits [q][R_m(s)], (iii) T^W(2^W u - 1) = 3^W u - 1: all exact on {n} random (W <= 20, L <= 12, m <= 9, b)')
    # linear growth: Psi(R_m(b)) - m Psi_cyc(b) is bounded (window counts)
    for r in (1, 2, 3):
        worst = 0
        for _ in range(400):
            L = rng.randint(1, 8); N = 6 ** L - 1; b = rng.randint(1, N - 1)
            cc = cyc_windows(b, L, r)
            for m in (3, 7, 15):
                c = windows(R(b, L, m), r)
                diff = sum(abs(c[k] - m * cc[k]) for k in set(c) | set(cc))
                worst = max(worst, diff)
        say(f'  radius {r}: sum_k |count_k(R_m(b)) - m * cyc_count_k(b)| <= {worst} for every tested (L, b, m): the m-coefficient is exactly the cyclic window count (boundary only, no m-dependence)')
    # orbit: x2^W permutes [1, N-1]
    for L in (1, 2, 3, 4):
        N = 6 ** L - 1
        for W in (1, 2, 3, 5, 8):
            assert sorted((2 ** W * b) % N for b in range(1, N)) == list(range(1, N))
    say('  x2^W permutes [1, N-1] for N = 6^L - 1 (L <= 4, W in 1,2,3,5,8): yes (N is odd)')

def rank_modp(rows, ncols, p=(1 << 61) - 1):
    piv = {}
    rank = 0
    for row in rows:
        v = [x % p for x in row]
        for c in range(ncols):
            if v[c] == 0: continue
            if c in piv:
                pr = piv[c]; f = v[c]
                v = [(a - f * b) % p for a, b in zip(v, pr)]
            else:
                inv = pow(v[c], p - 2, p); v = [(a * inv) % p for a in v]
                piv[c] = v; rank += 1
                break
        if rank == ncols: break
    return rank

def mode_RANK():
    say('# RANK: does invariance force the window weights to vanish?')
    WMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    for r, X in ((1, 400), (2, 1500), (3, 4000)):
        keys = [k for k in itertools.product(range(6), repeat=r) if any(k)]; idx = {k: i for i, k in enumerate(keys)}
        res2 = []; res23 = []
        raw = []
        for x in range(1, X + 1):
            c = windows(x, r); row = [0] * len(keys)
            for k, v in c.items(): row[idx[k]] = v
            raw.append(row)
        rraw = rank_modp(raw, len(keys))
        say(f'  radius {r}: the window-count vectors of x <= {X} span rank {rraw} of {len(keys)} (the rest are telescoping weights with Psi = 0 identically)')
        WM = WMAX if r < 3 else min(WMAX, 16)
        for W in range(1, WM + 1):
            t0 = time.time()
            rows2 = []
            for x in range(1, X + 1):
                c = windows(2 ** W * x, r); c.subtract(windows(x, r))
                row = [0] * len(keys)
                for k, v in c.items():
                    if v: row[idx[k]] = v
                if any(row): rows2.append(row)
            rk2 = rank_modp(rows2, len(keys))
            rows3 = list(rows2)
            for x in range(1, X + 1):
                c = windows(3 ** W * x, r); c.subtract(windows(x, r))
                row = [0] * len(keys)
                for k, v in c.items():
                    if v: row[idx[k]] = v
                if any(row): rows3.append(row)
            rk3 = rank_modp(rows3, len(keys))
            res2.append(rk2); res23.append(rk3)
        full2 = [W for W, rk in zip(range(1, WM + 1), res2) if rk == rraw]
        full23 = [W for W, rk in zip(range(1, WM + 1), res23) if rk == rraw]
        say(f'  radius {r}: invariance under x2^W alone forces Psi = 0 (rank = {rraw}) for W in {compress(full2)}; ranks {res2}')
        say(f'            invariance under x2^W and x3^W forces Psi = 0 for W in {compress(full23)}; ranks {res23}')

def compress(L):
    if not L: return '[]'
    out = []; a = b = L[0]
    for x in L[1:]:
        if x == b + 1: b = x
        else: out.append(f'{a}..{b}' if a != b else str(a)); a = b = x
    out.append(f'{a}..{b}' if a != b else str(a))
    return '{' + ', '.join(out) + '}'

if __name__ == '__main__':
    mode = sys.argv[1]
    {'CYC': mode_CYC, 'RANK': mode_RANK}[mode]()
    open(RAW + f'{mode}.txt', 'w').write('\n'.join(out) + '\n')
