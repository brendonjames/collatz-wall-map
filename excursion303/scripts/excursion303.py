"""Build 303: excursion tree on B_{3,2}.  Modes: P0, XCHECK, BRUTE, CTRL.  Exact integer arithmetic throughout."""
import sys, random, math
from fractions import Fraction
OUT = '/mnt/project-files/excursion303/raw/'
CONST = {3: (1, 5, 9), 5: (3, 5, 1)}
BITS = {'H': 1, 'S': 2, 'L': 3, 'l': 3}
DU = {'H': 0, 'S': 1, 'L': 2, 'l': 2}
def letter(y):
    if y % 2 == 0: return 'H'
    if y % 4 == 1: return 'S'
    return 'L' if y % 8 == 3 else 'l'
def step(y, p=3):
    cS, cL, cl = CONST[p]; c = letter(y)
    if c == 'H': return y // 2
    if c == 'S': return (p * y + cS) // 4
    return (p * p * y + (cL if c == 'L' else cl)) // 8
def ratio(c, p=3):
    cS, cL, cl = CONST[p]
    return {'H': Fraction(1, 2), 'S': Fraction(64 * p + cS, 256), 'L': Fraction(64 * p * p + cL, 512), 'l': Fraction(64 * p * p + cl, 512)}[c]
def realize(W, p=3):
    """canonical residue r_W, K, U, z = R^m(r_W), built child by child with the unique bit block."""
    r = K = U = 0; z = 0
    for c in W:
        d = BITS[c]; q = 1 << d; pu = p ** U
        if c == 'H': b = z % 2
        else:
            tgt = {'S': 1, 'L': 3, 'l': 7}[c]
            b = ((tgt - z) * pow(pu, -1, q)) % q
        r += b << K; z = z + pu * b
        assert letter(z) == c
        z = step(z, p); K += d; U += DU[c]
    return r, K, U, z
def word_of(y, m, p=3):
    W = ''
    for _ in range(m): W += letter(y); y = step(y, p)
    return W

def P0():
    out = open(OUT + 'P0.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')
    say('# Build 303 P0')
    say('## P0.1 four-child variable-radix extension law (asserted on 5000 random words, m <= 25)')
    rnd = random.Random(303); n_ok = 0
    for _ in range(5000):
        m = rnd.randint(1, 25); W = ''.join(rnd.choice('HSLl') for _ in range(m))
        r, K, U, z = realize(W)
        assert 0 <= r < (1 << K) and word_of(r, m) == W
        # every y = r mod 2^K runs W, with R^m(r + 2^K t) = z + 3^U t
        for t in range(4):
            y = r + (t << K); yy = y
            for _ in range(m): yy = step(yy)
            assert word_of(y, m) == W and yy == z + 3 ** U * t
        # and y not = r mod 2^K does not run W (sample)
        for _ in range(4):
            y = rnd.randrange(1 << K)
            if y != r: assert word_of(y, m) != W
        # children: blocks partition, r_{Wc} = r_W + 2^K b, weight adds popcount(b), b_l = b_L xor 4
        rL = realize(W + 'L')[0]; rl = realize(W + 'l')[0]
        assert (rl >> K) == ((rL >> K) ^ 4)
        for c in 'HSLl':
            rc = realize(W + c)[0]; b = rc >> K
            assert rc % (1 << K) == r and bin(rc).count('1') == bin(r).count('1') + bin(b).count('1')
        n_ok += 1
    say(f'   {n_ok} words: realised exactly by y = r_W mod 2^K; R^m(r_W + 2^K t) = z + 3^U t; child blocks unique; b(L\') = b(L) xor 4; weight additive: True')
    say('   Partition: mod 8 the residue classes {0,2,4,6} (H), {1,5} (S), {3} (L), {7} (L\') cover each class once; the H/S/L/L\' blocks')
    say('   are the 1/2 + 1/4 + 1/8 + 1/8 = 1 of all extensions.  PROVED (z + 3^U b with 3^U odd is a bijection on b mod 2^d).')
    say('## P0.2 perturbed slopes at y >= 64 (exact): R_c(y)/y <= rho_c')
    for c in 'HSLl':
        rc = ratio(c); worst = max(Fraction(step(y), y) for y in range(64, 4096) if letter(y) == c)
        say(f'   {c}: rho = {rc} = 2^{math.log2(rc):+.6f};  max R(y)/y over 64 <= y < 4096 = {worst} <= rho: {worst <= rc}')
    say('   proof: S: (3y+1)/(4y) = 3/4 + 1/(4y) <= 3/4 + 1/256 = 193/256 for y >= 64; L: 9/8 + 5/(8y) <= 581/512; L\': 9/8 + 9/(8y) <= 585/512.')
    say('## P0.2b all 1 <= y < 64 reach {1} or the cycle {7, 9} (positive cycles of R: exactly these)')
    att = {}
    for y0 in range(1, 64):
        y, seen = y0, []
        while y not in seen: seen.append(y); y = step(y)
        cyc = seen[seen.index(y):]; att[y0] = tuple(sorted(cyc))
    say('   attractors hit:', sorted(set(att.values())))
    say('## P0.2c the equivalence (both directions PROVED, written out in build303.md); word of 1 = S^inf (cone sum -0.4075/step),')
    say('   word of the cycle {7,9} = (L\' S)^inf (cone sum 0.1923 - 0.4075 < 0 per period): both leave the cone, as the converse needs.')
    out.close()

def dfs_py(Kmax, p=3):
    """independent Python implementation of the weight-capped cone tree with exact Fraction cone products."""
    cntw = [0] * (Kmax + 1); maxd = [-1] * (Kmax + 1)
    stack = [('', Fraction(1), 0, 0, 0, 0)]   # word, cone product, r, K, U, z
    while stack:
        W, pr, r, K, U, z = stack.pop(); w = bin(r).count('1')
        cntw[w] += 1; maxd[w] = max(maxd[w], len(W))
        for c in 'HSLl':
            npr = pr * ratio(c, p)
            if npr < 1: continue
            d = BITS[c]; q = 1 << d; pu = p ** U
            b = z % 2 if c == 'H' else (({'S': 1, 'L': 3, 'l': 7}[c] - z) * pow(pu, -1, q)) % q
            if w + bin(b).count('1') > Kmax: continue
            zz = z + pu * b; assert letter(zz) == c
            stack.append((W + c, npr, r + (b << K), K + d, U + DU[c], step(zz, p)))
    return cntw, maxd

def XCHECK():
    out = open(OUT + 'XCHECK.txt', 'w')
    cntw, maxd = dfs_py(14)
    c_tab = {}
    for line in open('/tmp/ex3_14.txt'):
        if line.startswith('W '): _, w, n, cum, e = line.split(); c_tab[int(w)] = (int(n), int(e))
    cum = 0; emx = -1; ok = True
    for w in range(15):
        cum += cntw[w]; emx = max(emx, maxd[w])
        line = f'   K = {w}: python nodes {cntw[w]}, Emax {emx};  C nodes {c_tab[w][0]}, Emax {c_tab[w][1]}'
        ok &= (cntw[w], emx) == c_tab[w]; print(line); out.write(line + '\n')
    print('C and Python (exact Fraction cone) agree for K <= 14:', ok); out.write(f'agree: {ok}\n'); out.close()

def BRUTE(N, emax_file):
    """every y0 in [64, 2^N): run until y < y0; check that the drop comes within Emax(S2(y0)) + 1 returns."""
    E = {}
    for line in open(emax_file):
        if line.startswith('W '): _, w, n, cum, e = line.split(); E[int(w)] = int(e)
    worst = {}; bad = 0
    for y0 in range(64, 1 << N):
        y, t = y0, 0
        while True:
            y = step(y); t += 1
            if y < y0: break
        w = bin(y0).count('1')
        if w in E and t > E[w] + 1: bad += 1
        if w not in worst or t > worst[w][0]: worst[w] = (t, y0)
    out = open(OUT + f'BRUTE_{N}.txt', 'w')
    s = f'# every y0 in [64, 2^{N}): first-drop time vs Emax(S2(y0)) + 1;  violations: {bad}\n'
    for w in sorted(worst): s += f'   weight {w}: slowest drop {worst[w][0]} returns (y0 = {worst[w][1]}), bound Emax + 1 = {E.get(w, "-") if w not in E else E[w] + 1}\n'
    print(s); out.write(s); out.close()

def CTRL():
    out = open(OUT + 'CTRL.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')
    say('# Build 303 controls')
    W = 'SlHLLHlHHLlHLHHSllHLHHHLLHHSlHHlLHSSSSlL'
    r, K, U, z = realize(W, 5)
    say(f'B_(5,2) (H; (5y+3)/4; (25y+5)/8; (25y+1)/8): weight-2 node at depth 40 in the C tree: word {W}, r_W = {r} (weight {bin(r).count("1")})')
    y = r; mx = y; traj = []
    for t in range(400):
        y = step(y, 5); mx = max(mx, y); traj.append(y)
    say(f'   orbit of r_W under B_(5,2): after 400 returns y has {y.bit_length()} bits (start {r.bit_length()}); min over orbit {min(traj)}')
    # slope check B_(5,2)
    say('   perturbed slopes B_(5,2):', {c: round(math.log2(ratio(c, 5)), 4) for c in 'HSLl'}, ' mean drift', round(0.5 * -1 + 0.25 * math.log2(5 / 4) + 0.25 * math.log2(25 / 8), 4))
    # 5x+1 style one-letter-up control in the same language: cone with slope log2(5/2+) > 0 for every odd step
    say('## 3x+1 / B_3 sanity: the same tree for the plain map (odd -> (3y+1)/2, H) is the Build 293 single path; skipped here (no new content).')
    # B_{3,2} negative side: ghosts -5, -9
    say('## negative cycles of B_(3,2): -5 -> L: (9(-5)+5)/8 = -5 (fixed), -9 -> L\': -9 (fixed); their words L^inf, L\'^inf have cone sums')
    say('   +0.1824, +0.1923 per step: infinite cone paths, but r_W -> -5, -9 in the 2-adics have infinitely many 1-bits (weight -> infinity),')
    say('   so they never live in a weight-capped tree.  This is exactly why the weight cap is the right meter.')
    for g in (-5, -9):
        rr = g % (1 << 60); say(f'   {g} mod 2^60 has weight {bin(rr).count("1")}, word {word_of(rr, 12)}')
    out.close()

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'P0': P0()
    elif mode == 'XCHECK': XCHECK()
    elif mode == 'BRUTE': BRUTE(int(sys.argv[2]), sys.argv[3])
    elif mode == 'CTRL': CTRL()
