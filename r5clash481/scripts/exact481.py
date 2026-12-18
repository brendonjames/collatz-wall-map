# Build 481: exact cross-checks and the 3-adic density table.
#  (1) least signed ternary weight w(n) = balanced-ternary digit count: checked against brute force over all signed sums of <= 7 powers, n < 3^8.
#  (2) the C residue-class cost c40 is reproduced by an independent Python DP; the C top window A equals the exact top digits (+-1), k <= 400,
#      and the exact full weight of N = 2^(a+9) - 512 is >= top + bottom and >= 7 for every k <= 400 (exact big integers).
#  (3) valuation pins: v3(N) = 1 + v3(a); v2(N) = 9; M = max(x_r + c_r) pinned by size.
#  (4) the normalized 3-adic window: for a = 2 * 3^(s-1) * m (3 !| m), U = N / 3^s mod 3^t is a bijection of m mod 3^t (checked exhaustively, small t),
#      and the share of unit classes mod 3^t with least weight <= 6 (exact counting DP), t = 1..60.
import sys, os, json, itertools, subprocess
import gmpy2
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
out = {}; L = []
def p(s): L.append(s); print(s)
def w(n):
    n = abs(n); c = 0
    while n:
        r = n % 3
        if r == 1: c += 1; n = (n - 1)//3
        elif r == 2: c += 1; n = (n + 1)//3
        else: n //= 3
    return c
def wdig(dg):
    """least signed weight from the standard ternary digit string (most significant first): balanced-ternary conversion, linear time"""
    c = 0; cnt = 0
    for ch in reversed(dg):
        v = ord(ch) - 48 + c
        if v == 0: c = 0
        elif v == 1: cnt += 1; c = 0
        elif v == 2: cnt += 1; c = 1
        else: c = 1
    return cnt + c
def cost_mod(u, t):
    c0, c1 = 0, 10**9
    for i in range(t):
        d = u % 3; u //= 3; n0 = n1 = 10**9
        for cin, base in ((0, c0), (1, c1)):
            v = d + cin
            if v <= 2: n0 = min(n0, base + v)
            n1 = min(n1, base + 3 - v)
        c0, c1 = n0, n1
    return min(c0, c1)
# (1) brute force
B = 3**8; best = {0: 0}; frontier = {0}
for k in range(1, 8):
    nf = set()
    for v in frontier:
        for e in range(0, 10):
            for s in (1, -1):
                x = v + s * 3**e
                if x not in best: best[x] = k; nf.add(x)
    frontier = nf
ok1 = all(wdig(gmpy2.digits(gmpy2.mpz(n), 3)) == w(n) for n in range(1, B)) and all(w(n) == best[n] for n in range(B) if n in best and best[n] <= 6) and all(n in best and best[n] == w(n) for n in range(B) if w(n) <= 6)
p(f'(1) least signed ternary weight = balanced-ternary digit count, all n < 3^8 with weight <= 6, against brute force over signed sums of powers <= 3^9: {ok1}')
okc = all(cost_mod(u, 6) == min(best.get(u + j * 3**6, 99) if (u + j*3**6) in best else 99 for j in range(-27, 28)) or cost_mod(u, 6) >= 6 for u in range(3**6))
p(f'    residue-class cost c_t (free carry out) agrees with brute-force least weight over lifts, t = 6: {okc}')
out['w_brute'] = ok1; out['cost_brute'] = okc
# (2) exact cross-check against the C kernel
dbg = subprocess.run(['/tmp/clash481', '1', '400', '0'], capture_output=True, text=True).stdout.split('\n')
T = 25; bad = []; mins = 10**9; nchk = 0
for line in dbg:
    if not line.strip(): continue
    k, A, top, Nb, bot = map(int, line.split()); a = 1458 * k
    N = (1 << (a + 9)) - 512
    dg = gmpy2.digits(gmpy2.mpz(N), 3); n = len(dg) - 1
    Aex = int(dg[:T], 3)
    W = wdig(dg); nchk += 1; mins = min(mins, W)
    if abs(Aex - A) > 1 or Nb != N % 3**40 or bot != cost_mod(N % 3**40, 40) or W < top + bot or W < 7: bad.append(k)
p(f'(2) C kernel vs exact big integers, k = 1..{nchk} (a <= {1458*nchk}): top digits within 1, bottom residue exact, c40 matches Python, full weight >= top + bottom and >= 7: {not bad} (least full weight {mins})')
out['exact_k'] = nchk; out['exact_bad'] = bad; out['exact_minweight'] = mins
# (3) valuation pins
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
okv = all(v3((1 << (a + 9)) - 512) == 1 + v3(a) and (((1 << (a + 9)) - 512) & ((1 << 10) - 1)) == 512 for a in range(1458, 1458 * 60, 1458))
p(f'(3) v3(N) = 1 + v3(a) and v2(N) = 9 exactly, a = 1458k, k < 60: {okv}')
# min x_r pin: three terms 3^x (3^c - 1); if the minimum x is shared by 1 or 2 terms, v3(sum) = min x; if by all 3, v3 > min x
okm = True
for xs in itertools.product(range(4), repeat=3):
    for cs in itertools.product(range(1, 5), repeat=3):
        S = sum(3**x * (3**c - 1) for x, c in zip(xs, cs)); mn = min(xs); nmin = xs.count(mn)
        okm &= (v3(S) == mn) if nmin < 3 else (v3(S) > mn)
p(f'    min-x pin: v3(sum) = min x_r unless all three x_r are equal (then v3(sum) > min x_r), exhaustive x < 4, c <= 4: {okm}')
# size pin: 2 * 3^(M-1) <= N < 3^(M+1)
okM = True
for xs in itertools.product(range(4), repeat=3):
    for cs in itertools.product(range(1, 4), repeat=3):
        S = sum(3**x * (3**c - 1) for x, c in zip(xs, cs)); M = max(x + c for x, c in zip(xs, cs))
        okM &= 2 * 3**(M - 1) <= S < 3**(M + 1)
p(f'    size pin 2*3^(M-1) <= RHS < 3^(M+1), M = max(x_r + c_r), exhaustive small cases: {okM}')
out['val'] = okv; out['minx'] = okm; out['size'] = okM
# (4) normalized 3-adic window
okb = True
for s in (2, 3, 4):
    for t in (3, 4, 5):
        seen = set(); mod = 3**t
        for m in range(1, 3 * mod):
            if m % 3 == 0 or m >= mod + 3: continue
        ms = [m for m in range(1, mod) if m % 3]
        img = set()
        for m in ms:
            a = 2 * 3**(s - 1) * m
            Nm = pow(2, a + 9, 3**(s + t + 2)) - 512
            U = (Nm // 3**s) % mod
            img.add(U)
        okb &= len(img) == len(ms) and all(u % 3 for u in img)
p(f'(4) for a = 2*3^(s-1)*m: U = N/3^s mod 3^t takes every unit class exactly once as m runs over units mod 3^t (s = 2..4, t = 3..5): {okb}')
out['bij'] = okb
# counting DP: number of residues u mod 3^t, u a unit, with c_t(u) <= 6. State = (min cost with carry 0, min cost with carry 1), capped at 7.
CAP = 7
def step(state, d):
    c0, c1 = state; n0 = n1 = 99
    for cin, base in ((0, c0), (1, c1)):
        v = d + cin
        if v <= 2: n0 = min(n0, base + v)
        n1 = min(n1, base + 3 - v)
    return (min(n0, CAP), min(n1, CAP))
dens = {}
cnt = {}
for d in (1, 2):
    st = step((0, 99), d); cnt[st] = cnt.get(st, 0) + 1
for t in range(1, 61):
    if t > 1:
        nc = {}
        for st, c in cnt.items():
            for d in range(3):
                s2 = step(st, d); nc[s2] = nc.get(s2, 0) + c
        cnt = nc
    good = sum(c for (c0, c1), c in cnt.items() if min(c0, c1) <= 6)
    dens[t] = (good, 2 * 3**(t - 1))
p('    share of unit classes mod 3^t with least weight <= 6 (= share of a = 0 mod 1458 NOT killed by the 3^t window, any v3(a)):')
p('    ' + '  '.join(f't={t}: {dens[t][0] / dens[t][1]:.3g}' for t in (5, 10, 15, 20, 25, 30, 40, 50, 60)))
out['density'] = {t: list(v) for t, v in dens.items()}
json.dump(out, open(os.path.join(RAW, 'exact.json'), 'w'), indent=1)
open(os.path.join(RAW, 'P0_exact.txt'), 'w').write('\n'.join(L) + '\n')
