"""Build 526 E2: the x17 lifted lenses (26113, 350318593, 2439069697) against the weight-10 survivors.
Part 1 (twins): every class-mode cheap survivor of 454 whose sample has t == 0 is the lifted twin of an exact relaxed ghost.
  We rebuild the ghost's exact integers (m, i) from the state, check the integer identity (1 + 2^m) 2^i = 3^a1 (A + 3^y), and then
  check it at every x17 lens with t == 0 mod the lens' t-period: an exact identity holds mod every prime, so no lens (lifted or not)
  can kill a lifted twin.  Only the size side can.
Part 2 (4-copy witnesses): each 4-copy ALIVE witness of 454's fixed-i ledger (t mod 1536, m mod 2^9 3^B3, i) is extended to the
  x17 board: t_j -> t_j + 1536 u_j (u_j mod n_p, n_p = lcm(1536, period_p) / 1536) and m -> m + MODm w (w mod 17).  We count
  extensions that fit lens 26113 (n = 17), lens 350318593 (n = 731), both jointly (n = 731), and lens 2439069697 (n = 16541, randomized
  search with an exact recheck).  A found extension certifies the split ALIVE on that lifted board.
usage: e2_526.py OUT.txt OUT.json"""
import sys, re, json, random, ast
import numpy as np
L = 124416; T = 1536
def ordmod(g, p):
    n = p - 1; o = n; t = n; q = 2; f = []
    while q * q <= t:
        if t % q == 0:
            f.append(q)
            while t % q == 0: t //= q
        q += 1
    if t > 1: f.append(t)
    for q in f:
        while o % q == 0 and pow(g, o // q, p) == 1: o //= q
    return o
from math import gcd
LENS = {}
out = []; say = lambda s: (print(s), out.append(s))
for p in (26113, 350318593, 2439069697):
    o2, o3 = ordmod(2, p), ordmod(3, p); need = o3 // gcd(o3, L); n = (T * need // gcd(T, need)) // T
    LENS[p] = dict(o2=o2, o3=o3, need=need, n=n)
    say(f'lens {p}: 2-clock {o2}, 3-clock {o3}, t-period at L = {L}: {need}, sub-lifts per slot over t mod {T}: {n}; 2-clock divides 2^9 3^6 17: {(2**9*3**6*17) % o2 == 0}')
J = {'lenses': {str(p): v for p, v in LENS.items()}}
# ---------- part 1: the twins ----------
R454 = '/mnt/project-files/twobit10split_454/raw/'
def parse_ledger(fn):
    st = None; rows = []
    for line in open(fn):
        if line.startswith('state '): st = ast.literal_eval(line[6:].strip())
        m = re.match(r'\s+ALIVE X = (\[.*?\]), Y = (\[.*?\]): \d+ survivors, e.g. t = (\(.*?\)), m mod 2\^9 3\^7 = (\d+), i = (\d+)', line)
        if m: rows.append((st, ast.literal_eval(m.group(1)), ast.literal_eval(m.group(2)), ast.literal_eval(m.group(3)), int(m.group(4)), int(m.group(5))))
    return rows
cheap = [r for r in parse_ledger(R454 + 'E1_split_all132_k3.txt') if len(r[2]) == 1]
say(f'\nPART 1: {len(cheap)} one-copy ALIVE class-mode splits in 454 (all samples t = 0: {all(r[3] == (0,) for r in cheap)})')
twin_ok = 0; J['twins'] = []
for (hdr, E, i0, F), X, Y, t, mm, ii in cheap:
    a1 = hdr[1]; A = 1 + sum(3 ** x for x in list(E) + list(X)); y = Y[0]
    rhs = 3 ** a1 * (A + 3 ** y)
    # exact integers: find i = v2(rhs) part and m with (1 + 2^m) = rhs / 2^i
    i = (rhs & -rhs).bit_length() - 1; q = rhs >> i
    if q == 1: m, i = 0, i - 1          # 1 + 2^0 = 2: the factor 2 belongs to 1 + 2^m
    else: m = (q - 1).bit_length() - 1
    exact = (1 + 2 ** m) * 2 ** i == rhs
    lens_ok = all(((1 + pow(2, m, p)) * pow(2, i, p) - pow(3, a1, p) * (A + pow(3, y + L * LENS[p]['need'] * 1536 * 17, p))) % p == 0 for p in LENS)
    twin_ok += exact and lens_ok
    J['twins'].append(dict(state=str(hdr), X=X, y=y, m=m, i=i, exact=exact, lenses_blind=lens_ok))
    say(f'  state {hdr[:3]} y = {y}: ghost integers m = {m}, i = {i}: exact identity {exact}; holds at all three x17 lenses with t = 1536*17*period: {lens_ok}')
say(f'  twins rebuilt exactly and blind at every x17 lens: {twin_ok}/{len(cheap)}')
# ---------- part 2: 4-copy witnesses ----------
wit = []
for i in (1, 2, 3, 4, 6, 7, 8, 9):
    for r in parse_ledger(R454 + f'E1_ssfix_{i}_k4.txt'):
        if len(r[2]) == 4: wit.append(r)
say(f'\nPART 2: {len(wit)} four-copy ALIVE witnesses in 454 fixed-i ledgers (i = 1..9)')
def ext_tables(p, Y, t, n):
    return [np.array([pow(3, Y[j] + L * (t[j] + T * u), p) for u in range(n)], dtype=np.int64) for j in range(len(Y))]
J['four'] = []
rnd = random.Random(526)
for (hdr, E, i0, F), X, Y, t, mm, ii in wit:
    a1 = hdr[1]; A = 1 + sum(3 ** x for x in list(E) + list(X)); B3 = 6 + max(a1, 1); MODm = 2 ** 9 * 3 ** B3
    def tgt(p, w):
        m = mm + MODm * w
        return (((1 + pow(2, m, p)) * pow(2, ii, p)) * pow(pow(3, a1, p), -1, p) - A) % p
    row = dict(state=str(hdr), X=X, Y=Y, t=t, m=mm, i=ii)
    # old board check of the witness itself (sanity): 2-adic part is implicit in 454; we recheck the board primes exactly
    # lens 26113: n = 17 -> full enumeration
    res = {}
    for p in (26113, 350318593):
        n = LENS[p]['n']; tb = ext_tables(p, Y, t, n)
        s01 = (tb[0][:, None] + tb[1][None, :]).reshape(-1) % p; o = np.argsort(s01, kind='stable'); s01s = s01[o]
        s23 = (tb[2][:, None] + tb[3][None, :]).reshape(-1) % p
        cnt = 0; ex = None
        for w in range(17):
            keys = (tgt(p, w) - s23) % p
            lo = np.searchsorted(s01s, keys, 'left'); hi = np.searchsorted(s01s, keys, 'right'); c = int((hi - lo).sum()); cnt += c
            if c and ex is None:
                b = int(np.nonzero(hi > lo)[0][0]); a = int(o[lo[b]]); ex = (a // n, a % n, b // n, b % n, w)
        if ex:
            u = ex[:4]; w = ex[4]; chk = sum(pow(3, Y[j] + L * (t[j] + T * u[j]), p) for j in range(4)) % p == tgt(p, w)
        else: chk = None
        res[p] = dict(count=cnt, expected=round(17 * n ** 4 / p, 1), example=ex, recheck=chk)
    # joint 26113 x 350318593 over n = 731 (t mod 1536*731 covers both periods)
    p1, p2 = 26113, 350318593; n = LENS[p2]['n']
    t1 = ext_tables(p1, Y, t, n); t2 = ext_tables(p2, Y, t, n)
    k01 = ((t1[0][:, None] + t1[1][None, :]) % p1).reshape(-1) * p2 + ((t2[0][:, None] + t2[1][None, :]) % p2).reshape(-1)
    o = np.argsort(k01, kind='stable'); k01s = k01[o]
    a23 = ((t1[2][:, None] + t1[3][None, :]) % p1).reshape(-1); b23 = ((t2[2][:, None] + t2[3][None, :]) % p2).reshape(-1)
    cnt = 0; ex = None
    for w in range(17):
        keys = ((tgt(p1, w) - a23) % p1) * p2 + (tgt(p2, w) - b23) % p2
        lo = np.searchsorted(k01s, keys, 'left'); hi = np.searchsorted(k01s, keys, 'right'); c = int((hi - lo).sum()); cnt += c
        if c and ex is None:
            b = int(np.nonzero(hi > lo)[0][0]); a = int(o[lo[b]]); ex = (a // n, a % n, b // n, b % n, w)
    if ex:
        u = ex[:4]; w = ex[4]
        chk = all(sum(pow(3, Y[j] + L * (t[j] + T * u[j]), p) for j in range(4)) % p == tgt(p, w) for p in (p1, p2))
    else: chk = None
    res['joint_26113_350318593'] = dict(count=cnt, expected=round(17 * n ** 4 / (p1 * p2), 1), example=ex, recheck=chk)
    # lens 2439069697: n = 16541, randomized: fix u0, u1, u2, w at random, look up u3 in a table of slot 3
    p = 2439069697; n = LENS[p]['n']
    g3 = pow(3, L * T, p); b3 = pow(3, Y[3] + L * t[3], p); tab3 = {}; cur = b3
    for u in range(n): tab3[cur] = u; cur = cur * g3 % p
    gs = [pow(3, L * T, p)] * 3; bs = [pow(3, Y[j] + L * t[j], p) for j in range(3)]
    found = None; trials = 0
    while trials < 3_000_000 and found is None:
        trials += 1; u = [rnd.randrange(n) for _ in range(3)]; w = rnd.randrange(17)
        s = sum(bs[j] * pow(gs[j], u[j], p) for j in range(3)) % p; need = (tgt(p, w) - s) % p
        if need in tab3: found = (u[0], u[1], u[2], tab3[need], w)
    if found:
        u = found[:4]; chk = sum(pow(3, Y[j] + L * (t[j] + T * u[j]), p) for j in range(4)) % p == tgt(p, found[4])
    else: chk = None
    res[p] = dict(found=found, trials=trials, expected_per_trial=round(n / p, 8), recheck=chk)
    row['res'] = {str(k): v for k, v in res.items()}; J['four'].append(row)
    say(f"  i = {ii} state {hdr[:3]} Y = {Y} t = {t}: 26113 fits {res[26113]['count']} (exp {res[26113]['expected']}), "
        f"350318593 fits {res[350318593]['count']} (exp {res[350318593]['expected']}), joint {res['joint_26113_350318593']['count']} (exp {res['joint_26113_350318593']['expected']}), "
        f"2439069697 extension {'FOUND after ' + str(trials) + ' trials' if found else 'not found in ' + str(trials)}; rechecks "
        f"{res[26113]['recheck']}, {res[350318593]['recheck']}, {res['joint_26113_350318593']['recheck']}, {res[p]['recheck']}")
# ---------- counting ----------
say('\nCOUNTING (expected extensions of one old-board witness, k lifted slots, 17 m-lifts):')
nj = 711263; P3 = 26113 * 350318593 * 2439069697
for k in (1, 2, 3, 4, 5):
    say(f'  k = {k}: lens 26113 {17 * 17 ** k / 26113:.3g}, 350318593 {17 * 731 ** k / 350318593:.3g}, 2439069697 {17 * 16541 ** k / 2439069697:.3g}, all three jointly {17 * nj ** k / P3:.3g}')
J['counting'] = {k: 17 * nj ** k / P3 for k in (1, 2, 3, 4, 5)}
open(sys.argv[1], 'w').write('\n'.join(out) + '\n'); json.dump(J, open(sys.argv[2], 'w'), indent=1, default=str)
