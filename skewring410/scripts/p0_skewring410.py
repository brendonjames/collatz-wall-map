"""p0_skewring410.py (Build 410), P0: exact operator engines and the twisted exchange relations.
Every letter is a partial injection on basis states |n>: n in its residue class -> (a n + b) / c, then the vacuum
projector (|m> -> 0 unless m >= lo). Vectors are dicts {n: Fraction}. Everything is exact integer arithmetic.
usage: p0_skewring410.py  (writes to stdout)"""
from fractions import Fraction
import itertools
class Letter:
    def __init__(s, name, mod, res, a, b, c, lo=1): s.name, s.mod, s.res, s.a, s.b, s.c, s.lo = name, mod, res, a, b, c, lo
    def __call__(s, n):
        if n % s.mod != s.res: return None
        v = s.a * n + s.b
        if v % s.c: return None
        v //= s.c
        return v if (s.lo is None or v >= s.lo) else None
def apply(L, vec):
    out = {}
    for n, c in vec.items():
        m = L(n)
        if m is not None: out[m] = out.get(m, 0) + c
    return {k: v for k, v in out.items() if v}
# ---- the seven systems (letters) -------------------------------------------------------------------------------
SYSTEMS = {
  'B32 relay, y-chart (y >= 1)':      [Letter('L-', 8, 3, 9, 5, 8), Letter('L+', 8, 7, 9, 9, 8)],
  'B32 relay, z-chart (z >= 8)':      [Letter('L-', 8, 2, 9, -2, 8, 8), Letter('L+', 8, 6, 9, 2, 8, 8)],
  '3x+1 (x/2, (3x+1)/2)':             [Letter('L0', 2, 0, 1, 0, 2), Letter('L1', 2, 1, 3, 1, 2)],
  '3/2 ceiling ring':                 [Letter('E', 2, 0, 3, 0, 2), Letter('O', 2, 1, 3, 1, 2)],
  'C1 4/2 (n -> 2n)':                 [Letter('M2', 1, 0, 4, 0, 2)],
  'C2 TWIN98 (8 letters)':            [Letter(f'd{d:+d}', 8, (-d) % 8, 9, d, 8) for d in range(-3, 5)],
  'C2 full (3u+-1)/2 relay on odd u': [Letter('+', 4, 3, 3, 1, 2), Letter('-', 4, 1, 3, -1, 2)],
  'C3 B32 relay, vacuum OFF':         [Letter('L-', 8, 3, 9, 5, 8, None), Letter('L+', 8, 7, 9, 9, 8, None)],
  'C4 B32P':                          [Letter('L-', 8, 3, 9, 5, 8), Letter('L+', 8, 7, 9, -7, 8)],
  'C4 B5 full':                       [Letter('H', 2, 0, 1, 0, 2), Letter('A', 4, 3, 5, 1, 4), Letter('B', 4, 1, 5, 3, 4)],
  'C4 5x+1':                          [Letter('L0', 2, 0, 1, 0, 2), Letter('L1', 2, 1, 5, 1, 2)],
}
N = 10000; ok_all = True
def say(tag, msg, ok=True):
    global ok_all; ok_all &= ok; print(f'[{"PASS" if ok else "FAIL"}] {tag}: {msg}')
print('P0.1 engine table on [1, 10000]: domain density, letters with overlapping domains, overlapping ranges, total map injective?')
for name, Ls in SYSTEMS.items():
    rng = range(-20, N + 1) if 'OFF' in name else range(1, N + 1)
    dom = {L.name: {n for n in rng if L(n) is not None} for L in Ls}
    ran = {L.name: {L(n) for n in dom[L.name]} for L in Ls}
    dov = [(a.name, b.name) for a, b in itertools.combinations(Ls, 2) if dom[a.name] & dom[b.name]]
    rov = [(a.name, b.name) for a, b in itertools.combinations(Ls, 2) if ran[a.name] & ran[b.name]]
    imgs = [L(n) for L in Ls for n in dom[L.name]]
    inj = len(imgs) == len(set(imgs))
    tot = len(set().union(*dom.values()))
    print(f'  {name:36s} domain density {Fraction(tot, len(rng))!s:>12} = {tot/len(rng):.4f}; domain overlaps {dov or "none"}; '
          f'range overlaps {rov or "none"}; injective {inj}')
# ---- P0.2 TWIN98 premise --------------------------------------------------------------------------------------
T = SYSTEMS['C2 TWIN98 (8 letters)']
good = all(sum(L(z) is not None for L in T) == 1 and next(L(z) for L in T if L(z) is not None) == (9 * z + 4) // 8 for z in range(1, N + 1))
say('P0.2a', 'TWIN98: every z in [1, 10000] has exactly one live letter and the sum operator is |z> -> |floor((9z+4)/8)>', good)
P = SYSTEMS['B32 relay, z-chart (z >= 8)']
dead = sorted({z % 8 for z in range(8, 8 + 64) if all(L(z) is None for L in P)})
say('P0.2b', f'pinned d in {{-2,+2}} (z-chart): residues killed mod 8 = {dead} (6 of 8)', len(dead) == 6)
# ---- P0.3 exchange relation  L_e o B_{8,r} = [r = r_e] tau_{c_e} o M_9 -----------------------------------------
def exch(Ls, chart):
    rows = []
    for L in Ls:
        for r in range(8):
            vals = [(L(8 * n + r), n) for n in range(1, N + 1)]
            live = [(v, n) for v, n in vals if v is not None]
            if not live: continue
            cs = {v - 9 * n for v, n in live}
            rows.append((L.name, r, len(live), cs))
    return rows
for chart in ('B32 relay, z-chart (z >= 8)', 'B32 relay, y-chart (y >= 1)', 'C4 B32P'):
    rows = exch(SYSTEMS[chart], chart)
    txt = '; '.join(f'{nm} o B(8,{r}) = tau_{min(cs)} o M9 on all {k} n' for nm, r, k, cs in rows)
    say('P0.3', f'{chart}: exactly one digit r survives per letter, offset constant: {txt}',
        all(len(cs) == 1 and k == N for nm, r, k, cs in rows) and len(rows) == 2)
c_true = [(9 * r + 4) // 8 for r in range(8)]; c_brief = [-(-9 * r // 8) for r in range(8)]
okT = all(next(L(8 * n + r) for L in T if L(8 * n + r) is not None) == 9 * n + c_true[r] for n in range(1, 2001) for r in range(8))
say('P0.3b', f'TWIN98: sum_e L_e o B(8,r) = tau_c(r) o M9 for EVERY r, c(r) = floor((9r+4)/8) = {c_true}; '
    f'the brief\'s ceil(9r/8) = {c_brief} differs at r = {[r for r in range(8) if c_true[r] != c_brief[r]]}', okT and c_true != c_brief)
# depth-k version (lift law): every word W of length k satisfies W o B(8^k, r) = [r = r_W] tau_{R_W} o M_{9^k}
Y = SYSTEMS['B32 relay, y-chart (y >= 1)']
def word_apply(W, n):
    for L in W:
        n = L(n)
        if n is None: return None
    return n
bad = 0; cnt = 0
for k in range(1, 5):
    for W in itertools.product(Y, repeat=k):
        W = W[::-1]  # apply first letter first
        live = [r for r in range(8 ** k) if word_apply(W, r + 8 ** k) is not None]
        if len(live) != 1: bad += 1; continue
        r = live[0]; R0 = word_apply(W, r + 8 ** k) - 9 ** k
        for n in range(1, 200):
            cnt += 1
            if word_apply(W, 8 ** k * n + r) != 9 ** k * n + R0: bad += 1
say('P0.3c', f'lift law, words of length k <= 4 (30 words x 199 n): each word keeps exactly one base-8^k digit block and acts as tau_R o M_(9^k); {cnt} checks, {bad} failures', bad == 0)
C1 = SYSTEMS['C1 4/2 (n -> 2n)'][0]
say('P0.3d', 'C1: L = M2 = B2 exactly, so L o B(4,r) = B(8,2r) and [L, B2] = 0 on [1, 10000]: the base never changes',
    all(C1(4 * n + r) == 8 * n + 2 * r for n in range(1, N + 1) for r in range(4)) and all(C1(2 * n) == 2 * C1(n) for n in range(1, N + 1)))
# ---- P0.4 vacuum placement: ghosts ------------------------------------------------------------------------------
off = SYSTEMS['C3 B32 relay, vacuum OFF']
fix_off = [y for y in range(-200, 201) if any(L(y) == y for L in off)]
fix_on = [y for y in range(1, 100001) if any(L(y) == y for L in Y)]
say('P0.4a', f'vacuum OFF: eigenvalue-1 basis states of the pinned relay in [-200, 200] = {fix_off}; vacuum ON (y >= 1): {len(fix_on)} in [1, 100000]',
    fix_off == [-9, -5] and fix_on == [])
zlit = [Letter('L-', 8, 2, 9, -2, 8, 1), Letter('L+', 8, 6, 9, 2, 8, 1)]
fz = [z for z in range(1, 1000) if any(L(z) == z for L in zlit)]
say('P0.4b', f'z-chart with the brief\'s literal vacuum n >= 1: fixed states {fz}. The ghost -5 sits at z = 2 > 0 and SURVIVES; only z >= 8 removes it', fz == [2])
# ---- P0.5 C4 periodic spans ---------------------------------------------------------------------------------
def orbit(Ls, n, k):
    out = [n]
    for _ in range(k):
        nx = [L(n) for L in Ls if L(n) is not None]
        if len(nx) != 1: return out + [None]
        n = nx[0]; out.append(n)
    return out
o7 = orbit(SYSTEMS['C4 B32P'], 7, 3)
ob = [orbit(SYSTEMS['C4 B5 full'], s, 4) for s in (31, 37, 61)]
o5 = [orbit(SYSTEMS['C4 5x+1'], s, 7) for s in (13, 17)]
say('P0.5', f'C4 eigen/periodic states: B32P 7 -> {o7}; B5 {ob}; 5x+1 {o5}',
    o7 == [7, 7, 7, 7] and all(o[0] == o[-1] for o in ob + o5))
print('\nP0 ALL PASS' if ok_all else '\nP0 HAS FAILURES')
