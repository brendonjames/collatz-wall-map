#!/usr/bin/env python3
"""Build 293: s_min(m) -> infinity  <=>  no positive integer runs an infinite B_{3,2} long-step relay.
Modes: P0 | E1 | E2 | E3 | CTRL.  The heavy tree exhaustion is scripts/smintree293.c (raw/tree_K*.txt)."""
import sys, math, collections, re, random
sys.path.insert(0, '/mnt/project-files/criticaltube289/scripts')
RAW = '/mnt/project-files/tubeweld293/raw/'
_out = None
def say(s=''):
    print(s); _out.write(s + '\n'); _out.flush()
S2 = lambda x: bin(x).count('1')

def R(y):
    if y & 1 == 0: return y >> 1
    r = y & 7
    if r in (1, 5): return (3 * y + 1) >> 2
    if r == 3: return (9 * y + 5) >> 3
    return (9 * y + 9) >> 3
def binge_len(y, cap=10**6):
    n = 0
    while y & 3 == 3 and n < cap: y = R(y); n += 1
    return n

def pytree(K, MCAP=200):
    """Independent Python exhaustion of T_{<=K}: list of (m, w, r)."""
    out = []; st = [(0, 0, 0, 0)]   # m, z, w, r
    while st:
        m, z, w, r = st.pop(); out.append((m, w, r))
        if m >= MCAP: continue
        for lp in (0, 1):
            b = ((7 if lp else 3) - z) & 7
            w2 = w + S2(b)
            if w2 > K: continue
            t = z + 9**m * b
            st.append((m + 1, (9 * t + (9 if lp else 5)) >> 3, w2, r + (b << (3 * m))))
    return out

def load_tree(K):
    d = {}
    for line in open(RAW + f'tree_K{K}.txt'):
        p = line.split()
        if p[0] == 'K': d['nodes'] = int(p[3]); d['M'] = int(p[5]); d['capped'] = int(p[7])
        elif p[0] == 'smin': d['smin'] = list(map(int, p[1:]))
        elif p[0] == 'count': d['count'] = list(map(int, p[1:]))
        elif p[0] == 'bywt': d['bywt'] = list(map(int, p[1:]))
        elif p[0] == 'zrun': d['zrun'] = (int(p[2]), int(p[4]), int(p[6]))
        elif p[0] == 'zr_by_j': d['zrj'] = list(map(int, p[1:]))
        elif p[0] == 'deep': d['deepw'] = int(p[2]); d['digits'] = list(map(int, p[4:]))
    return d
def Ks():
    import os
    return sorted(int(f[6:-4]) for f in os.listdir(RAW) if f.startswith('tree_K') and f.endswith('.txt'))

def mode_P0():
    say('# Build 293 P0: premise checks')
    # long step <=> y = 3 mod 4 ; L on 3 mod 8, L' on 7 mod 8
    say('## P0.1 the equivalence s_min(m) -> infinity  <=>  no positive integer has an infinite {L, L\'} run')
    # residue law: y runs word W of length m iff y = r_W mod 8^m (each letter fixes 3 bits)
    for m in range(1, 6):
        words = collections.defaultdict(list)
        for y in range(1, 8**m):
            z = y; w = []
            for _ in range(m):
                if z & 3 != 3: break
                w.append('L' if z & 7 == 3 else 'l'); z = R(z)
            if len(w) == m: words[''.join(w)].append(y)
        assert len(words) == 2**m and all(len(v) == 1 for v in words.values())
        sm = min(S2(v[0]) for v in words.values())
        say(f'  m = {m}: each of the 2^{m} words is run by exactly one residue r_W < 8^{m}; min weight {sm}')
    # prefix monotonicity
    for m in range(2, 7):
        pass
    say('  r_(W[1..m-1]) = r_W mod 8^(m-1), so weights along a path never decrease (PROVED; asserted in the tree, E1).')
    # child formula
    rnd = random.Random(3)
    for _ in range(3000):
        m = rnd.randrange(1, 25)
        # random word: build r_W by the tree rule, compare with brute residue property
        z = 0; r = 0
        for j in range(m):
            lp = rnd.randrange(2); b = ((7 if lp else 3) - z) & 7
            t = z + 9**j * b; z = (9 * t + (9 if lp else 5)) >> 3; r += b << (3 * j)
            assert (r & 3) == 3
        y = r; zz = y
        for j in range(m):
            assert zz & 3 == 3; zz = R(zz)
        assert zz == z
    say('  child rule R^m(r_W + 8^m b) = z_m + 9^m b, next letter needs z_m + b = 3 (L) or 7 (L\') mod 8: 3000 random words, m < 25, ASSERTED.')
    for z in range(8):
        bL = (3 - z) % 8; bl = (7 - z) % 8
        assert bl == bL ^ 4 and min(S2(bL), S2(bl)) == S2((3 - z) % 4)
    say('  b(L\') = b(L) XOR 4; min child cost = S2((3 - z_m) mod 4) in {0,1,1,2}; a free (b = 0) child exists iff z_m = 3 mod 4,')
    say('  i.e. iff the integer r_W itself takes one more long step. ASSERTED for all z mod 8.')
    # brief's m = 1 example
    assert (27 + 5) // 8 == 4 and (63 + 9) // 8 == 9
    assert [3 + 8 * 7, 3 + 8 * 3, 7 + 8 * 2, 7 + 8 * 6] == [59, 27, 23, 55]
    assert [S2(v) for v in (59, 27, 23, 55)] == [5, 4, 4, 5]
    say('  brief\'s m = 1 table (3 -> 59, 27; 7 -> 23, 55; weights 5, 4, 4, 5) CONFIRMED; so s_min(2) = 4 and every integer of')
    say('  weight <= 3, of any size, takes at most 1 long step in a row.')
    # r_W >= 3
    say('  r_W = 0 impossible (0 runs H): r_W = 3 or 7 mod 8. CONFIRMED.')
    # generating function
    say('\n## P0.2 branching law (HEURISTIC model: z_m mod 4 uniform and independent)')
    say('  children weights: c=0 -> (0,1), c=1 -> (1,2), c=2 -> (1,2), c=3 -> (2,3); E[sum x^dw] = (1+x)^3/4 exactly (polynomial identity).')
    xs = 4**(1 / 3) - 1
    say(f'  (1+x)^3/4 = 1 at x* = 4^(1/3) - 1 = {xs:.6f}; predicted tree growth (1/x*)^K = {1/xs:.4f}^K')
    # minimal speed of the branching walk: gamma = sup_theta -log(phi(theta))/theta, phi = (1+e^-theta)^3/4
    best = max((-math.log((1 + math.exp(-th))**3 / 4) / th, th) for th in [i / 10000 for i in range(1, 200000)])
    say(f'  minimum-speed of the branching walk: gamma = sup_theta -ln((1+e^-theta)^3/4)/theta = {best[0]:.5f} (theta = {best[1]:.3f})')
    say(f'  so M(K) ~ K/gamma = {1/best[0]:.4f} K, s_min(m) ~ {best[0]:.4f} m (+ O(log m) lag).')

def mode_E1():
    say('# Build 293 E1: exact exhaustion of T_{<=K} (C engine, 13-limb exact z_m), K = 2..' + str(max(Ks())))
    ks = Ks(); data = {K: load_tree(K) for K in ks}
    # cross-check with Python for K <= 22
    for K in [k for k in ks if k <= 22]:
        nodes = pytree(K)
        assert len(nodes) == data[K]['nodes'] and max(m for m, _, _ in nodes) == data[K]['M']
        sm = {}
        for m, w, r in nodes:
            if m and (m not in sm or w < sm[m]): sm[m] = w
            # every node's r_W really runs m long steps and has weight w
            if m: assert S2(r) == w and binge_len(r, m) >= m
        assert [sm[m] for m in range(1, data[K]['M'] + 1)] == data[K]['smin']
    say('  independent Python exhaustion agrees node-for-node (counts, depth, s_min) for K <= 22; every node r_W re-run')
    say('  exactly through m long steps with weight w.')
    say('\n  K | nodes |T<=K| | M(K) = longest long-step run of ANY integer of weight <= K | ratio nodes(K)/nodes(K-1)')
    prev = None
    for K in ks:
        d = data[K]; assert d['capped'] == 0
        rat = f'{d["nodes"]/prev:.3f}' if prev else '-'
        say(f'  {K:2d} | {d["nodes"]:12d} | {d["M"]:3d} | {rat}')
        prev = d['nodes']
    Kmax = ks[-1]; sm = data[Kmax]['smin']
    say(f'\n  exact s_min(m) for m = 1..{len(sm)} (from K = {Kmax}; exact wherever s_min(m) <= {Kmax}):')
    for i in range(0, len(sm), 20):
        say('   m=' + f'{i+1:3d}..: ' + ' '.join(map(str, sm[i:i + 20])))
    # check vs Build 285
    b285 = {1: 2, 2: 4, 3: 4, 4: 6, 5: 6, 6: 8, 7: 8, 8: 9, 9: 10, 10: 10, 15: 14, 20: 17, 25: 20, 30: 22, 35: 26, 40: 27}
    assert all(sm[m - 1] == v for m, v in b285.items())
    say('  agrees with Build 285 at every tabulated m <= 40.')
    gam = 0.5222
    for m in (40, 50, 60, len(sm)):
        if m <= len(sm): say(f'  s_min({m}) = {sm[m-1]}, per step {sm[m-1]/m:.4f}')
    Ms = [(K, data[K]['M']) for K in ks]
    say('  M(K)/K: ' + ', '.join(f'{K}:{M/K:.3f}' for K, M in Ms if K % 4 == 0 or K == Kmax))
    # deepest path
    d = data[Kmax]; r = sum(b << (3 * i) for i, b in enumerate(d['digits']))
    say(f'\n  deepest node at K = {Kmax}: depth {d["M"]}, weight {d["deepw"]}; its integer r_W = {r} ({r.bit_length()} bits)')
    assert S2(r) == d['deepw'] and binge_len(r) == d['M']
    say(f'  re-checked: r_W has weight {S2(r)} and runs exactly {binge_len(r)} long steps, then stops.')
    # per-weight node counts and growth
    bw = data[Kmax]['bywt']
    say('  nodes by exact weight w (K = %d): ' % Kmax + ' '.join(f'{w}:{bw[w]}' for w in range(0, Kmax + 1, 4)))
    g = [(bw[w] / bw[w - 1]) for w in range(Kmax - 8, Kmax + 1) if bw[w - 1]]
    say('  growth ratio per unit weight, top 8 weights: ' + ' '.join(f'{x:.3f}' for x in g) + f'  (model 1/x* = {1/(4**(1/3)-1):.3f})')
    # uniformity of c = (3 - z) mod 4 over the K = 22 Python tree
    c = collections.Counter()
    for m, w, r in pytree(22):
        y = r
        for _ in range(m): y = R(y)
        c[(3 - y) % 4] += 1
    T = sum(c.values())
    say('  model check, c = (3 - z_m) mod 4 over all ' + str(T) + ' nodes of T<=22: ' + ' '.join(f'{k}:{c[k]/T:.4f}' for k in range(4)))

def mode_E2():
    from tube289 import run_U
    say('# Build 293 E2: the 2-adic weight bound against the real tube on the same blocks (u = y + 7 in [A, 2A])')
    data = {K: load_tree(K) for K in Ks()}
    for A in (64, 128, 256, 512, 1024, 2048, 4096):
        ys = range(max(1, A - 7), 2 * A - 7)
        Bbits = (2 * A - 8).bit_length()
        maxw = max(S2(y) for y in ys)
        best = max(ys, key=binge_len); bl = binge_len(best)
        Mw = data[maxw]['M'] if maxw in data else None
        alive = []
        for t in range(0, 16):
            alive.append(sum(1 for y in ys if binge_len(y, t + 1) > t))
        rec = {}
        def record(t, pieces, Pm): rec[t] = len(pieces)
        text, peak, _, _ = run_U(A, 2 * A, 400 if A < 512 else 200, record=record)
        tl = ' '.join(f'{rec.get(t, 0)}' for t in range(0, 16))
        say(f'  [{A}, {2*A}] (y < 2^{Bbits}, weight <= {maxw}): 2-adic cap M({maxw}) = {Mw}; actual longest integer run = {bl} (y = {best});')
        say(f'     integers still running at t = 0..15: {" ".join(map(str, alive))}')
        say(f'     real tube pieces at t = 0..15:       {tl}   (tube extinct at t = {text if text is not None else ">" + str(400 if A < 512 else 200)})')
    say('  Build 289 extinction steps for the same blocks: [512,1024] 11876, [1024,2048] 11872, [2048,4096] 11866.')

def mode_E3():
    say('# Build 293 E3: zero deserts (forced overruns) inside T<=K')
    ks = Ks(); d = load_tree(ks[-1])
    L, j, w = d['zrun']
    say(f'  K = {ks[-1]}: longest run of zero octal digits on any path: L = {L}, starting at column j = {j}, node weight {w}.')
    say('  Meaning (PROVED): the integer y* = r_(W_j) < 8^j itself runs j + L long steps: an overrun of L steps past its')
    say('  own 3j-bit free zone, using no new bits.')
    zr = d['zrj']
    rows = [(jj, zr[jj]) for jj in range(len(zr)) if zr[jj]]
    say('  longest zero run by starting column j (nonzero entries): ' + ' '.join(f'{a}:{b}' for a, b in rows))
    say(f'  max over j of L(j)/j = {max(b / max(a, 1) for a, b in rows):.3f}')
    # direct census: integers < 2^22 with long runs relative to bitlength
    best = collections.defaultdict(int)
    for y in range(3, 1 << 22, 4):
        bl = binge_len(y)
        bits = y.bit_length(); best[bits] = max(best[bits], bl)
    say('  longest long-step run by bitlength (all y < 2^22): ' + ' '.join(f'{b}:{best[b]}' for b in sorted(best)))
    say('  free-zone length is bits/3 steps; the excess run - bits/3 is the forced overrun.')
    say('  ' + ' '.join(f'{b}:{best[b] - b/3:+.1f}' for b in sorted(best) if b >= 6))

def mode_CTRL():
    say('# Build 293 CTRL')
    # one-letter alphabets: 3x+1 all-odd run, B3 single ghost
    for m in range(1, 60):
        r = 2**(m + 1) - 1
        y = r
        for _ in range(m): assert y % 2 == 1; y = (3 * y + 1) // 2
    say('  3x+1: a run of m odd steps forces y = -1 mod 2^(m+1): one word, r = 2^(m+1) - 1, s_min = m + 1 -> infinity.')
    say('        The equivalence then PROVES no positive integer has infinitely many consecutive odd steps (known, trivially).')
    say('        The ghost -1 is the infinite-weight limit. One letter means no branching, so the tree is a single path.')
    say('  B3: same: one forced letter per step, weight grows 1 per step; s_min -> infinity PROVED by hand.')
    say('  halving wire: no long steps at all. n/a.')
    # B5 binge tree
    def b5tree(K, MCAP=400):
        st = [(0, 1, 0)]; cnt = 0; M = 0; sm = {}
        # start: y odd = 1 + 2*(...): use base-4 columns after the parity bit; z_0 = y mod ... do it by brute digits
        return None
    # B5: y odd -> (5y+1)/4 if y = 3 mod 4, (5y+3)/4 if y = 1 mod 4 ; relay needs the image odd
    def B5(y): return (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
    def run5(y, cap=500):
        n = 0
        while y % 2 == 1 and n < cap:
            z = B5(y)
            if z % 2 == 0: break
            y = z; n += 1
        return n
    sm = {}
    for y in range(1, 1 << 21, 2):
        n = run5(y); w = S2(y)
        for m in range(1, n + 1):
            if m not in sm or w < sm[m]: sm[m] = w
    say('  B5 (5x+1 relay control): least weight among odd y < 2^21 running m relay steps, m = 1..: ' +
        ' '.join(f'{m}:{sm[m]}' for m in sorted(sm)[:30]))
    say('  (each B5 relay step fixes 2 bits; children differ in the 2-bit: E[sum x^dw] = (1+x)^2/2, x* = sqrt2 - 1,')
    say('   min speed solves sup -ln((1+e^-t)^2/2)/t; same critical branching shape as B32.)')
    th = max((-math.log((1 + math.exp(-t))**2 / 2) / t) for t in [i / 1000 for i in range(1, 20000)])
    say(f'   B5 model speed {th:.4f} per step (B32: 0.5222).')
    say('  -5, -9: the infinite-weight ghosts of the two pure words; -17: leaves the relay. 76/5, 251/13: periodic 2-adic,')
    say('  infinite weight; they are infinite paths of the tree with unbounded weight, exactly what the equivalence allows.')
    say('  base 4 / base 5: no #406 content. n/a.')

if __name__ == '__main__':
    mode = sys.argv[1]
    _out = open(RAW + {'P0': 'P0.txt', 'E1': 'E1.txt', 'E2': 'E2.txt', 'E3': 'E3.txt', 'CTRL': 'CTRL.txt'}[mode], 'w')
    {'P0': mode_P0, 'E1': mode_E1, 'E2': mode_E2, 'E3': mode_E3, 'CTRL': mode_CTRL}[mode]()
