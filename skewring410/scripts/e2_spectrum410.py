"""e2_spectrum410.py (Build 410), E2: the one-sided weighted norm, eigenstates, and the two-time carry cost brackets.
Exact integers throughout. Reads raw/E2_relaytree_m30.txt (relaytree410.c) for the branch data.
usage: e2_spectrum410.py RAWDIR"""
import sys, itertools
from math import comb
RAW = sys.argv[1]
def s2(x): return bin(x).count('1')
def Ly(y):
    r = y % 8
    return (9 * y + 5) // 8 if r == 3 else (9 * y + 9) // 8 if r == 7 else None
def run(y, m):
    for _ in range(m):
        y = Ly(y)
        if y is None: return None
    return y
def branches(m):
    out = []
    def rec(k, r, R, w):
        if k == m: out.append((r, R, w)); return
        for c in (3, 7):
            j = (c - R) % 8; y = R + 9 ** k * j
            rec(k + 1, r + 8 ** k * j, (9 * y + (5 if c == 3 else 9)) // 8, w + ('-' if c == 3 else '+'))
    rec(0, 0, 0, ''); return out
print('E2.1 the one-sided weighted norm ||L^m||_(rho -> rho) = sup rho^(S2(L^m n) - S2(n)) is INFINITE for every m >= 1')
for m in range(1, 11):
    o = 1; x = 2 % 9 ** m
    while x != 1: x = x * 2 % 9 ** m; o += 1
    assert o == 2 * 3 ** (2 * m - 1)
print('  order of 2 mod 9^m = 2 * 3^(2m-1) = every unit class, checked m = 1..10 (so 2 reaches every class prime to 3)')
for m in range(1, 7):
    br = branches(m); good = [b for b in br if b[1] % 3]
    r, R, w = min(good, key=lambda b: b[0])
    ex = []
    K = (R).bit_length()
    while len(ex) < 4:
        K += 1
        if (pow(2, K, 9 ** m) - R) % 9 ** m == 0:
            t = (2 ** K - R) // 9 ** m; n = r + 8 ** m * t
            assert run(n, m) == 2 ** K
            ex.append((K, s2(n)))
    print(f'  m = {m}: {len(good)} of {2 ** m} branches have image class prime to 3 (exactly the words ending in L-); branch {w}: '
          f'n with L^m n = 2^K: ' + ', '.join(f'K={K}: S2(n)={s}' for K, s in ex) + ' ...')
print('  PROVED: S2(t) >= (K - bitlen R)/S2(9^m) because S2 is submultiplicative and 2^K - R carries K - bitlen(R) ones,')
print('          so S2(n) = S2(r) + S2(t) -> infinity along the branch and rho^(1 - S2(n)) -> infinity.')
print('\nE2.2 eigenstates: integer periodic points of the pinned relay, all words of length <= 12 (vacuum OFF)')
ints = set()
for k in range(1, 13):
    for W in itertools.product((3, 7), repeat=k):
        # exact: y_{i+1} = (9 y_i + e_i)/8  =>  y_k = (9^k y + sum_i e_i 9^(k-1-i) 8^i) / 8^k
        S = sum((5 if c == 3 else 9) * 9 ** (k - 1 - i) * 8 ** i for i, c in enumerate(W))
        if (8 ** k - 9 ** k) != 0 and S % (8 ** k - 9 ** k) == 0:
            y = S // (8 ** k - 9 ** k)
            yy = y; okw = True
            for c in W:
                if yy % 8 != c: okw = False; break
                yy = (9 * yy + (5 if c == 3 else 9)) // 8
            if okw and yy == y: ints.add(y)
print(f'  integer periodic points: {sorted(ints)}  (all words of length <= 12, 8190 words); every periodic point is S/(8^k - 9^k) < 0')
print('\nE2.3 the two-time carry cost Delta_m = min S2(n) + S2(L^m n) on the y-chart relay: bracket per depth')
D = {}; L = {}
for ln in open(f'{RAW}/E2_relaytree_m30.txt'):
    f = ln.split()
    if f[0] == 'D': D[int(f[2])] = dict(tau=int(f[4]), symY0=int(f[8]), symZ0=int(f[10]), mu12=int(f[12]), lb3=int(f[14]))
    if f[0] == 'L': L.setdefault(int(f[1]), []).append((int(f[2], 16), int(f[3], 16)))
lowt = [sum(1 << b for b in bits) for k in (1, 2, 3) for bits in itertools.combinations(range(48), k)]
print('  m  tau*  t=0 value  t-search UB  window(2^20)  lower bound  bracket  | model tau  excess | z-chart t=0')
win = {}
for ln in open(f'{RAW}/E2_window_2p20.txt'):
    if ln.startswith('## target B32 relay (y'): grab = True; continue
    if ln.startswith('##'): grab = False; continue
    if 'grab' in dir() and grab and ln.strip() and ln.strip()[0].isdigit():
        for tok in ln.split():
            a, b = tok.split(':')
            if b != 'dead': win[int(a)] = int(b)
        grab = False
for m in range(1, 31):
    d = D[m]; ub = d['symY0']
    for r, R in L.get(m, []):
        base = s2(r)
        if base + 2 >= ub: continue
        for t in itertools.chain(range(1, 1 << 12), lowt):
            v = base + s2(t) + s2(R + 9 ** m * t)
            if v < ub: ub = v
    lb = min(d['mu12'], d['lb3'])
    if d['mu12'] <= d['lb3']: lb = d['mu12']
    lb = max(lb, d['tau'] + 1)
    lb = min(lb, ub)
    w = win.get(m)
    ub2 = min(ub, w) if w is not None else ub
    # random-residue model: 2^m live residues among 8^m; smallest weight w with expected count >= 1
    tot = 0; wm = None
    for k in range(3 * m + 1):
        tot += comb(3 * m, k)
        if 2 ** m * tot >= 8 ** m: wm = k; break
    br = f'{lb}' if lb == ub2 else f'[{lb}, {ub2}]'
    print(f'  {m:2d}  {d["tau"]:3d}   {d["symY0"]:5d}      {ub:5d}       {str(w) if w is not None else "-":>5s}       {lb:5d}     {br:>9s} |   {wm:3d}    {d["tau"] - wm:+d}  |  {d["symZ0"]}')
print('  lower bound: Delta_m = min_w [S2(r_w) + mu_w]; mu_w in {1, 2} is decided exactly (relaytree410.c), every other branch pays >= S2(r_w) + 3.')
