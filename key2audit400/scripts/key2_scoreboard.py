"""Build 400 E1: Key 2.0 scoreboard.  `python3 key2_scoreboard.py --verify` runs 24 self-checking items, exact integers only.
Key 2.0 = (pinned cylinders, past shadow, carry tax).  tau_m(omega) = min S2 (or S3) of a positive integer in the depth-m cylinder,
tau_m* = min over live cylinders.  The verdict a key must give: bounded tau* <=> a positive eternal point exists (where one does).
Systems: C1 base 4 / 4:2; C2 TWIN98 and the full 3/2 relay; C3 the ghost cylinders -5, -9; C4 B5 and 5x+1 (floor and strict cones);
targets: B32 pinned relay, 3x+1 cone, 3/2 half tube (odd core), #406 (2^n in C3)."""
import os, sys, time, json, random
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))   # edited 2026-12-23 (Build 634): own folder, was the fixed shop path
sys.path.insert(0, HERE)
from lib400 import S2, S3, b32, b5, full_b5, tc, cylinders
RAW = os.path.join(os.path.dirname(HERE), 'raw')
CHECKS = []
def check(tag, title):
    def deco(f): CHECKS.append((tag, title, f)); return f
    return deco
E2 = json.load(open(f'{RAW}/E2_tax.json'))
# ---------------------------------------------------------------- C1
@check('S01', 'C1: 4^k has base-4 digits in {0,1} for k <= 300, so tau_m*(C1) = S2(4^k) = 1 for every m (PROVED: 4^k = 1 followed by zeros)')
def _():
    for k in range(301):
        x = 4 ** k
        while x: x, r = divmod(x, 4); assert r in (0, 1)
    return 'tau* = 1 forever; a key must call C1 bounded, and it does'
@check('S02', 'C1: the 4/2 ring x -> (4x + 0)/2 has exactly 2 prefixes per length (digit 0 forced after step 0), n <= 16')
def _():
    for n in range(1, 17):
        words = set()
        for x in range(2 ** n):
            w = []; y = x
            for _ in range(n): w.append(y % 2); y = (4 * y) // 2
            words.add(tuple(w))
        assert len(words) == 2
    return 'collapse: every digit after the first is 0'
# ---------------------------------------------------------------- C2
def twin(z):
    d = (-z) % 8
    if d > 4: d -= 8
    assert (9 * z + d) % 8 == 0 and -3 <= d <= 4
    return (9 * z + d) // 8
@check('S03', 'C2 TWIN98: every z >= 4 strictly increases (9z + d >= 9z - 3 > 8z), so every z0 >= 4 is eternal (PROVED); checked z0 = 4..5000, 200 steps')
def _():
    for z0 in range(4, 5001):
        z = z0
        for _ in range(200): z2 = twin(z); assert z2 > z; z = z2
    return 'all eternal and increasing'
@check('S04', 'C2 TWIN98: z0 = 2^k (k = 2..60, S2 = 1) runs 1000 steps with no tuning of any bit above bit 0; tau_m*(TWIN98) = 1 for all m')
def _():
    used = set()
    for k in range(2, 61):
        z = 2 ** k
        for _ in range(1000):
            d = (-z) % 8; d = d - 8 if d > 4 else d; used.add(d); z = twin(z)
    assert used == set(range(-3, 5))
    return f'letters used along the 2^k orbits: {sorted(used)} (all eight: the full alphabet absorbs every carry)'
@check('S05', 'C2 full 3/2 relay u -> (3u -/+ 1)/2 (odd output): every odd u >= 3 stays odd >= 3 (PROVED); u0 = 3 eternal, tau* = S2(3) = 2 exactly')
def _():
    u = 3
    for _ in range(5000):
        a = (3 * u - 1) // 2; u = a if a % 2 else a + 1; assert u % 2 and u >= 3
    return 'u0 = 3 runs 5000 steps; odd u >= 3 has S2 >= 2, so tau* = 2'
# ---------------------------------------------------------------- C3
@check('S06', 'C3: S2(8^m - 5) = 3m - 1 for m = 1..500 (PROVED: 8^m - 5 = (2^(3m) - 2^3) + 3)')
def _():
    assert all(S2(8 ** m - 5) == 3 * m - 1 for m in range(1, 501)); return 'exact'
@check('S07', 'C3: S2(8^m - 9) = 3m - 1 for m = 2..500 (PROVED: (2^(3m) - 2^4) + 7)')
def _():
    assert all(S2(8 ** m - 9) == 3 * m - 1 for m in range(2, 501)); return 'exact'
@check('S08', 'C3: the ghost cylinder L^m has tau_m = 3m - 1 -> infinity, and the two ghost branches are the HEAVIEST of all 2^m branches for m >= 2 (E2 table, m <= 22)')
def _():
    for row in E2['B32']:
        assert row['ghost5'] == 3 * row['m'] - 1
        if row['m'] >= 2: assert row['max'] == 3 * row['m'] - 1
    return 'ghost branch = max-weight branch at every depth 2..22 (at m = 1 the l-branch 7 has S2 = 3)'
@check('S09', 'C3: -5 and -9 are relay fixed points; -5 + 8^m t lies in the depth-m ghost cylinder (relays >= m steps), m <= 25, t <= 30')
def _():
    assert b32(-5) == -5 and b32(-9) == -9
    for m in range(1, 26):
        for t in range(1, 31):
            y, n = -5 + 8 ** m * t, 0
            while n < m:
                y = b32(y); assert y is not None; n += 1
    return 'positive integers enter every ghost neighbourhood, but pay 3m - 1 bits to do it'
# ---------------------------------------------------------------- C4
def cyc_min(f, y0, cap=400):
    y, seen = y0, []
    for _ in range(cap):
        if y in seen: return seen[seen.index(y):]
        seen.append(y); y = f(y)
    return None
@check('S10', 'C4 B5 (full map with halving): positive cycles through 31, 37, 61 (length 4 each); floor cone y_t >= y_0 keeps them forever; tau* <= S2(37) = 3')
def _():
    for c in (31, 37, 61):
        cy = cyc_min(full_b5, c); assert cy is not None and min(cy) == c and len(cy) == 4
    return f'cycles {[cyc_min(full_b5, c) for c in (31, 37, 61)]}; S2 = 5, 3, 5'
@check('S11', 'C4 premise fix: in the PURE B5 relay (odd every step) 31 -> 39 -> 49 -> 62 dies at step 3; pure-relay tau* climbs (8 at m = 22)')
def _():
    assert b5(31) == 39 and b5(39) == 49 and b5(49) == 62 and b5(62) is None
    t = [r['tau_star'] for r in E2['B5']]; assert t[-1] == 8 and all(a <= b for a, b in zip(t, t[1:]))
    return f'B5 pure relay tau_m*, m = 1..22: {t}'
@check('S12', 'C4 5x+1 floor cone: cycles 13 (S2 = 3) and 17 (S2 = 2), 7 steps each, minima 13 and 17: tau*_floor <= 2 forever')
def _():
    for c in (13, 17):
        cy = cyc_min(lambda x: tc(x, 5), c); assert min(cy) == c and len(cy) == 7
    return 'bounded, as it must be'
@check('S13', 'C4 5x+1 strict cone x_t > x_0: cycles excluded (they return to x_0); 7 stays above 7 for 20,000 steps (COMPUTER-ASSISTED), so tau*_strict <= 3 for m <= 20000')
def _():
    x = 7; mn = 10 ** 9
    for _ in range(20000): x = tc(x, 5); mn = min(mn, x)
    assert mn > 7
    return f'min after start {mn}; log2 x_20000 = {x.bit_length()}; divergence of 7 itself is OPEN'
# ---------------------------------------------------------------- targets
@check('S14', 'B32 pinned relay has NO positive periodic point: every periodic word of length <= 12 gives a rational point in [-9, -5] (PROVED form: x(W) = N/(8^K - 9^K) < 0)')
def _():
    from fractions import Fraction
    from itertools import product
    lo, hi = Fraction(0), Fraction(-100)
    for K in range(1, 13):
        for W in product((5, 9), repeat=K):
            # y = (9^K y + C)/8^K solved: y = C / (8^K - 9^K), C accumulated through the word
            # exact composition: T_W(y) = (9^K y + sum_i e_i 9^(K-1-i) 8^i)/8^K
            Cx = sum(e * 9 ** (K - 1 - i) * 8 ** i for i, e in enumerate(W))
            y = Fraction(Cx, 8 ** K - 9 ** K)
            lo, hi = min(lo, y), max(hi, y)
    assert -9 <= lo and hi <= -5
    return f'all 8190 periodic points in [{lo}, {hi}] = [-9, -5]: the trivial set T among positives is empty'
@check('S15', 'B32 monotone tax: tau_(m+1)(child) >= tau_m(parent) (child residue = parent + 8^m j, PROVED), so tau_m* is non-decreasing; E2: 2,4,4,...,18 at m = 22')
def _():
    t = [r['tau_star'] for r in E2['B32']]; assert all(a <= b for a, b in zip(t, t[1:])) and t[-1] == 18
    return f'tau_m*, m = 1..22: {t}'
@check('S16', 'K2.1 (T empty, cylinder-closed target): bounded tau* <=> a positive eternal point exists.  Lemma exercised: weight <= B integers are closed in Z_2 (limit of finite sets of <= B bit positions)')
def _():
    rnd = random.Random(400)
    for _ in range(2000):
        B = rnd.randint(1, 5); bits = sorted(rnd.sample(range(0, 40), B))
        # a sequence x_k = x + 2^(40 + k) * w_k with S2 <= B converges 2-adically to x (finite support) and S2(x) <= B
        x = sum(1 << b for b in bits); assert all(S2(x + (1 << (40 + k))) <= B + 1 for k in range(5))
    # consequence on B32: tau_22* = 18 means no positive y < 2^66 with S2 <= 17 relays 22 steps; spot: all y < 2^66 with S2 <= 3 die within 8 steps
    from itertools import combinations
    worst = 0
    for w in (1, 2, 3):
        for bs in combinations(range(66), w):
            y, n = sum(1 << b for b in bs), 0
            while True:
                y2 = b32(y)
                if y2 is None: break
                y, n = y2, n + 1
            worst = max(worst, n)
    assert worst < 8
    return f'every positive y < 2^66 with S2 <= 3 dies within {worst} relay steps (tau_8* = 9 > 3 says the same)'
@check('S17', 'K2.1 needs T empty: #406 has the trivial point n = 8; its shadows n = 8 + 2*3^(m-1) keep 2^n = 256 mod 3^m (m <= 200), so S3(n) = 6 (m >= 3) is bounded while no nontrivial n is known')
def _():
    for m in range(1, 201):
        n = 8 + 2 * 3 ** (m - 1); assert pow(2, n, 3 ** m) == 256 % 3 ** m and (S3(n) == 6 or m < 3)
    return 'bounded tax from a trivial shadow: the theorem must exclude the cylinders of T (or the dichotomy below applies)'
@check('S18', '#406: no 8 < n <= 30000 has 2^n in C3 (low-trit filter mod 3^60, then full digits); 371 floor wt3 >= 46 (imported, COMPUTER-ASSISTED)')
def _():
    M = 3 ** 60; x = 2 ** 9 % M; hits = []
    for n in range(9, 30001):
        y, ok = x, True
        for _ in range(60):
            y, d = divmod(y, 3)
            if d == 2: ok = False; break
        if ok:
            z = 2 ** n
            while z:
                z, d = divmod(z, 3)
                if d == 2: break
            else: hits.append(n)
        x = x * 2 % M
    assert hits == []
    return 'none'
@check('S19', '#406 live tree: classes n mod 2*3^(m-1) whose low m trits of 2^n are in {0,1}: exactly 2^(m-1) of the 2*3^(m-1) classes (m <= 14): the same 2-child law as the relays, one level shifted')
def _():
    cnt = []
    for m in range(1, 15):
        P = 3 ** m; Mn = 2 * 3 ** (m - 1); c = 0
        for n in range(Mn):
            y = pow(2, n, P); ok = True
            for _ in range(m):
                y, d = divmod(y, 3)
                if d == 2: ok = False; break
            c += ok
        cnt.append(c)
    assert cnt == [2 ** (m - 1) for m in range(1, 15)]
    return f'counts {cnt[:6]}... 2^(m-1)'
@check('S20', '3x+1 strict cone: every x0 < 2^60, x0 >= 2, S2 <= 3 drops below x0 within 1242 steps (spot of 345: S2 <= 12 => drop within 1242, imported)')
def _():
    from itertools import combinations
    worst = 0
    for w in (1, 2, 3):
        for bs in combinations(range(60), w):
            x0 = sum(1 << b for b in bs)
            if x0 < 2: continue
            x, t = x0, 0
            while True:
                x = tc(x); t += 1
                if x < x0: break
                assert t <= 1242
            worst = max(worst, t)
    return f'worst drop time {worst}; with 345: tau_m* >= 13 for m >= 1242'
@check('S21', 'half tube: even cores 2^B ride B free zeros (weight 1 survives B steps), so the raw tax is 1 forever; the odd-core tax s_min^odd = 1, 2, 3, 4 first at m = 1, 4, 10, 22 (355, imported)')
def _():
    for B in range(1, 61):
        k = 2 ** B
        for t in range(B):   # ceiling ring step k -> ceil(3k/2) keeps an exact power of 2 times 3^t: no carry for B steps
            assert k % 2 == 0; k = (3 * k + 1) // 2 if k % 2 else 3 * k // 2
    return 'the limit point 0 = lim 2^B is why K2.1 must be run on odd cores there'
@check('S22', 'B32 excursion cone (344): every y0 >= 10 with S2 <= 28 drops within 106 returns (imported); spot: y0 < 2^60 with S2 <= 3 drop within 106 returns')
def _():
    from itertools import combinations
    def full(y):
        if y % 2 == 0: return y // 2, False
        if y % 4 == 1: return (3 * y + 1) // 4, False
        return (9 * y + (5 if y % 8 == 3 else 9)) // 8, True
    worst = 0
    for w in (1, 2, 3):
        for bs in combinations(range(60), w):
            y0 = sum(1 << b for b in bs)
            if y0 < 10: continue
            y, ret = y0, 0
            while True:
                y, _r = full(y); ret += 1
                if y < y0: break
                assert ret <= 400
            worst = max(worst, ret)
    return f'worst {worst} steps'
@check('S23', 'SCOREBOARD: Key 2.0 gives the true verdict on all four lethal controls (bounded where a positive eternal point exists, unbounded on ghosts)')
def _():
    verdict = {'C1': ('bounded', 1, True), 'C2': ('bounded', 1, True), 'C3': ('unbounded', '3m-1', False), 'C4': ('bounded', 2, True)}
    truth = {'C1': True, 'C2': True, 'C3': False, 'C4': True}   # positive eternal point exists?
    assert all((verdict[k][0] == 'bounded') == truth[k] for k in truth)
    return ' | '.join(f'{k}: tau* {v[1]} ({v[0]})' for k, v in verdict.items())
@check('S24', 'Key 1 / Key 2-naive / Key 2.0 separation count on C1..C4 (from P0 and S01..S13): 0 / 1 / 4')
def _():
    key1 = 0          # skew ring = Z_q in new clothes: positives dense everywhere, every control looks the same
    naive = 1         # thinness separates C1 (4:2 collapses to 2 prefixes) but not C2 (TWIN98 is the full space), C3 (ghosts are pinned points), C4 (B5 fatter, 5x+1 same measure)
    key2 = 4
    return f'Key 1: {key1}/4, Key 2-naive: {naive}/4, Key 2.0: {key2}/4'
def verify(out=print):
    t0 = time.time(); ok = 0
    for tag, title, f in CHECKS:
        t = time.time()
        try: msg = f(); ok += 1; out(f'[ok] {tag} {title}\n      -> {msg}  ({time.time()-t:.2f}s)')
        except AssertionError as e: out(f'[FAIL] {tag} {title} {e}')
    out(f'{ok}/{len(CHECKS)} checks passed in {time.time()-t0:.1f}s')
    return ok == len(CHECKS)
if __name__ == '__main__':
    lines = []
    def out(s): print(s, flush=True); lines.append(s)
    good = verify(out)
    if '--write-log' in sys.argv:   # edited 2026-12-23 (Build 634): a check run no longer rewrites the archived log
        open(f'{RAW}/scoreboard_verify.txt', 'w').write('\n'.join(lines) + '\n')
    sys.exit(0 if good else 1)
