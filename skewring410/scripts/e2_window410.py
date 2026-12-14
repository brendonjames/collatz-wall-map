"""e2_window410.py (Build 410): the two-time carry cost  sym_m(n) = S2(n) + S2(L^m n)  over a finite window.
Delta_m(N) = min { S2(n) + S2(L^m n) : 1 <= n <= N, L^m |n> != 0 }  for every system of the gauntlet, m = 1..MMAX.
Exact integer arithmetic in numpy uint64; any orbit that would pass 2^62 is dropped and counted (only 5x+1 and the
ceiling ring can do that inside 40 steps). usage: e2_window410.py LOGN MMAX"""
import sys, numpy as np
LOGN, MMAX = int(sys.argv[1]), int(sys.argv[2])
N = 1 << LOGN; CAP = np.uint64(1) << np.uint64(62)
U = np.uint64
def b32y(y):                                     # target: pinned relay, y-coordinates (Build 400's tax lives here)
    r = y % U(8); out = np.zeros_like(y)
    a = r == 3; out[a] = (U(9) * y[a] + U(5)) // U(8)
    b = r == 7; out[b] = (U(9) * y[b] + U(9)) // U(8)
    return out, a | b
def b32z(z):                                     # same relay in the brief's z = y + 7 coordinates (z >= 8)
    r = z % U(8); out = np.zeros_like(z)
    a = r == 2; out[a] = (U(9) * z[a] - U(2)) // U(8)
    b = r == 6; out[b] = (U(9) * z[b] + U(2)) // U(8)
    return out, a | b
def twin(z): return (U(9) * z + U(4)) // U(8), np.ones(z.shape, bool)
def relay32(u):                                  # full (3u +- 1)/2 relay on odd u >= 3 (C2)
    r = u % U(4); out = np.zeros_like(u)
    a = r == 3; out[a] = (U(3) * u[a] + U(1)) // U(2)
    b = r == 1; out[b] = (U(3) * u[b] - U(1)) // U(2)
    return out, a | b
def c1(n): return U(2) * n, np.ones(n.shape, bool)
def ceil32(x): return (U(3) * x + U(1)) // U(2), np.ones(x.shape, bool)
def b32p(y):
    r = y % U(8); out = np.zeros_like(y)
    a = r == 3; out[a] = (U(9) * y[a] + U(5)) // U(8)
    b = r == 7; out[b] = (U(9) * y[b] - U(7)) // U(8)
    return out, a | b
def b5(y):
    r = y % U(4); out = y // U(2)
    a = r == 3; out[a] = (U(5) * y[a] + U(1)) // U(4)
    b = r == 1; out[b] = (U(5) * y[b] + U(3)) // U(4)
    return out, np.ones(y.shape, bool)
def fivex(x):
    out = x // U(2); o = (x & U(1)) == 1; out[o] = (U(5) * x[o] + U(1)) // U(2)
    return out, np.ones(x.shape, bool)
def threex_cut(x):                               # 3x+1 shortcut with the vacuum {1, 2, 4} projected to zero
    out = x // U(2); o = (x & U(1)) == 1; out[o] = (U(3) * x[o] + U(1)) // U(2)
    return out, ~((out == 1) | (out == 2) | (out == 4))
def oddcore(u):                                  # 3x+1 pure excursion: odd u -> odd part of 3u+1, vacuum {1} cut
    v = U(3) * u + U(1)
    while True:
        e = (v & U(1)) == 0
        if not e.any(): break
        v[e] >>= U(1)
    return v, v != 1
def oddcore5(u):                                 # 5x+1 pure excursion: odd u -> odd part of 5u+1, vacuum {1} cut
    v = U(5) * u + U(1)
    while True:
        e = (v & U(1)) == 0
        if not e.any(): break
        v[e] >>= U(1)
    return v, v != 1
def b5odd(y):                                    # B5 odd-return: odd y -> relay letter, then strip halvings; vacuum {1} cut
    r = y % U(4); v = np.where(r == 3, (U(5) * y + U(1)) // U(4), (U(5) * y + U(3)) // U(4))
    while True:
        e = (v & U(1)) == 0
        if not e.any(): break
        v[e] >>= U(1)
    return v, v != 1
SYS = [  # name, step, domain filter on the starting window
    ('target B32 relay (y >= 1)', b32y, lambda n: n >= 1),
    ('target B32 relay, z = y+7 >= 8', b32z, lambda n: n >= 8),
    ('target 3x+1, vacuum {1,2,4} cut', threex_cut, lambda n: ~((n == 1) | (n == 2) | (n == 4))),
    ('target 3x+1 odd-core excursion (odd u >= 3)', oddcore, lambda n: ((n & U(1)) == 1) & (n >= 3)),
    ('target 3/2 ceiling ring', ceil32, lambda n: n >= 1),
    ('C1 4/2 (n -> 2n)', c1, lambda n: n >= 1),
    ('C2 TWIN98 (z >= 4)', twin, lambda n: n >= 4),
    ('C2 full (3u+-1)/2 relay (odd u >= 3)', relay32, lambda n: ((n & U(1)) == 1) & (n >= 3)),
    ('C4 B32P (y >= 1)', b32p, lambda n: n >= 1),
    ('C4 B5 full map', b5, lambda n: n >= 1),
    ('C4 5x+1', fivex, lambda n: n >= 1),
    ('C4 5x+1 odd-core excursion (odd u >= 3)', oddcore5, lambda n: ((n & U(1)) == 1) & (n >= 3)),
    ('C4 B5 odd-return (odd y >= 3)', b5odd, lambda n: ((n & U(1)) == 1) & (n >= 3)),
]
if len(sys.argv) > 3: SYS = [t for t in SYS if sys.argv[3] in t[0]]
print(f'window [1, 2^{LOGN}], m = 1..{MMAX}; Delta_m = min S2(n) + S2(L^m n) over survivors; argmin = smallest such n')
for name, f, dom in SYS:
    n0 = np.arange(1, N + 1, dtype=np.uint64); n0 = n0[dom(n0)]
    s0 = np.bitwise_count(n0).astype(np.int64); cur = n0.copy(); dropped = 0
    line = []
    for m in range(1, MMAX + 1):
        nxt, ok = f(cur)
        big = ok & (nxt >= CAP); dropped += int(big.sum()); ok &= ~big
        n0, s0, cur = n0[ok], s0[ok], nxt[ok]
        if len(cur) == 0: line.append((m, None, 0, None)); break
        tot = s0 + np.bitwise_count(cur).astype(np.int64)
        k = int(tot.min()); i = int(np.flatnonzero(tot == k)[0])
        line.append((m, k, len(cur), int(n0[i])))
    print(f'\n## {name}   (orbits dropped above 2^62: {dropped})')
    print('  ' + '  '.join(f'{m}:{k}' if k is not None else f'{m}:dead' for m, k, c, a in line))
    print('  survivors: ' + ' '.join(f'{m}:{c}' for m, k, c, a in line[:12]) + ' ...')
    print('  argmin n:  ' + ' '.join(f'{m}:{a}' for m, k, c, a in line if m in (1, 2, 4, 8, 12, 16, 20, 25, 30, 35, 40)))
