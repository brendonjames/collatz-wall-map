# Build 469 verifier. Reads raw/ outputs, recomputes the key facts independently, runs lethal controls.
# Writes ONLY beta5proof469/raw/verify.txt. Run from /mnt/project-files with python3 -I -B.
import sys, re, math, random
from fractions import Fraction
sys.dont_write_bytecode = True
R = 'beta5proof469/raw/'
res = []
def chk(name, ok, info=''):
    res.append(f'{"PASS" if ok else "FAIL"}  {name}  {info}')
def rd(f): return open(R + f).read()

# 1. control: 443's E2 numbers reproduced at depth 20
a = rd('CTRL_A20.txt')
ok = ('actual merges 29742; cell birthday 49370 (ratio 0.6024); inside classes mod p 39750 (0.7482)' in a and
      'actual merges 11829; cell birthday 37579 (ratio 0.3148); inside classes mod p 19044 (0.6212)' in a)
chk('C1 depth-20 control reproduces 443 (p = 3, 5)', ok)
# 2. depth-22 mod p^3 lens and cousins
a = rd('E1_A22.txt')
r3 = [float(x) for x in re.findall(r'all levels:.*mod p\^3 \d+ \((\d\.\d+)\)', a)]
cz = re.findall(r'merges among them (\d+)', a)
chk('C2 depth-22 lens: three primes reported, mod p^3 ratios in (0.75, 1)', len(r3) == 3 and all(0.75 < x < 1 for x in r3), str(r3))
chk('C3 cousin pairs never merge (all p, all levels)', len(cz) == 3 and all(x == '0' for x in cz), str(cz))
# 3. cousin algebra, independent: E(O(g)) - O(E(g)) == -1/4 mod p^(j+1)
rng = random.Random(4690); bad = 0
for _ in range(3000):
    p = rng.choice((3, 5, 7, 11)); j = rng.randint(1, 15); pk = p ** (j + 1); g = rng.randrange(p ** j)
    inv2 = pow(2, -1, pk)
    O = lambda c: inv2 * (p * c + 1) % pk
    E = lambda c: inv2 * c % pk                      # halving inside slot j+1
    Ej = lambda c: pow(2, -1, p ** j) * c % p ** j    # halving inside slot j
    if (E(O(g)) - O(Ej(g))) % pk != (-pow(4, -1, pk)) % pk: bad += 1
chk('C4 cousin algebra recomputed (3000 random cases)', bad == 0, f'bad {bad}')
# 4. kin wall: identity c - p c' - 1 == 2^-j (I_s - p I_s' - 2^j) mod p^k and |D| < 2 p^(a-1) 2^j
bad = 0; badb = 0
for _ in range(3000):
    p = rng.choice((3, 5, 7)); i = rng.randint(0, 4); j = rng.randint(2, 12)
    a_ = rng.randint(1, j)
    s = [1] * a_ + [0] * (j - a_); rng.shuffle(s)
    if a_ - 1 > j: continue
    s2 = [1] * (a_ - 1) + [0] * (j - a_ + 1); rng.shuffle(s2)
    k = i + a_; pk = p ** k; x = rng.randrange(p ** i) if i > 0 else 0
    inv2 = pow(2, -1, pk)
    def run(word, x0):
        v = x0; I = 0; L = 0
        for b in word:
            v = inv2 * (p * v + 1) % pk if b else inv2 * v % pk
            I = p * I + 2 ** L if b else I; L += 1
        return v, I
    # I_s here: A_s(x) = 2^-j (p^a x + I_s) with I_s built as sum over odd steps of p^(later odds) 2^(position-1)
    c, _ = run(s, x); c1, _ = run(s2, x)
    def Iw(word):
        I = 0; acc = 0
        for pos, b in enumerate(word):
            if b: I = p * I + 2 ** pos
        return I
    D = Iw(s) - p * Iw(s2) - 2 ** j
    if (c - p * c1 - 1) % pk != (pow(2, -j, pk) * D) % pk: bad += 1
    if not abs(D) < 2 * p ** max(a_ - 1, 0) * 2 ** j: badb += 1
chk('C5 kin-wall identity recomputed (3000 random word pairs)', bad == 0 and badb == 0, f'bad {bad}, bound bad {badb}')
a = rd('E1_B21.txt')
beh = re.findall(r'behind \| (\d+) \| (\d+)', a)
chk('C6 no merge behind the kin wall at depth 21 (p = 3, 5, 7)', len(beh) == 3 and all(m == '0' for m, n in beh) and all(int(n) > 0 for m, n in beh), str(beh))
a = rd('E1_B18.txt')
beh = re.findall(r'behind \| (\d+) \| (\d+)', a)
chk('C7 no merge behind the kin wall at depth 18', len(beh) == 3 and all(m == '0' for m, n in beh), str(beh))
# 5. load bound
a = rd('P0_load.txt')
U = {}
for line in open('beta5merge443/raw/E1_U5_t32.txt'):
    w = line.split()
    if w and w[0] == 't': U[int(w[1])] = int(w[3])
chk('C8 U(32)/2^32 recomputed from 443', abs(U[32] / 2 ** 32 - 0.784796) < 5e-7 and 'U(32)/2^32 = 0.784796' in a)
def Nk(p, k): return 1 if k == 0 else {5: 4, 7: 3}[p] * p ** (k - 1)
def Bexact(p, t):
    s = Fraction(0)
    for k in range(1, t + 2):
        mk = min(math.comb(t, k), Nk(p, k)) if k <= t else 0
        mk1 = min(math.comb(t, k - 1), Nk(p, k - 1))
        s += min(Fraction(mk), Fraction(mk1), Fraction(mk * mk1, Nk(p, k)))
    return s
ok = True
for t in (20, 25, 31):
    M = 2 * U[t] - U[t + 1]
    row = re.search(rf'^\s+{t} \| (\d+) \| (\d+) \| (\d+) \| ', a, re.M)
    ok &= row is not None and int(row.group(1)) == M and abs(int(row.group(3)) - float(Bexact(5, t))) <= 1
chk('C9 M_t and birthday bound B(t) recomputed exactly (p = 5, t = 20, 25, 31)', ok)
ratios = [float(x) for x in re.findall(r'^\s+\d+ \| \d+ \| \d+ \| \d+ \| (\d\.\d+)$', a, re.M)]
Astar = [float(x) for x in re.findall(r'A\* = ([\d.]+)', a)]
chk('C10 measured M/B below the closing constant A* at every t >= 16 (p = 5, 7)', len(Astar) == 2 and max(ratios[:15]) < Astar[0] and max(ratios[15:]) < Astar[1], f'max {max(ratios):.4f}, A* {Astar}')
chk('C11 trivial min-load bound does not close (lethal: the unconditional bound is too weak)', a.count('with trivial') == 2 and a.count('trivial = ') == 2 and 'with trivial = 2925  vs' in a and 'does not close' in a)
# 6. E2
a = rd('E2_carry.txt')
v = re.findall(r'law violations on every splitter: (\d+)', a); nc = re.findall(r'non-constant pattern: (\d+)', a)
chk('C12 two-generation law: 0 non-constant states, 0 violations, m = 3, 7, 15, 31', v == ['0'] * 4 and nc == ['0'] * 4, f'{v} {nc}')
cores = re.findall(r"odd cores: (\[.*\])", a)
want = []
for j in (2, 3, 4, 5):
    c = Fraction(-1, 2 ** (j - 1) - 1); d = Fraction(2 ** (j - 1) - 1, 2 ** j - 1)
    want.append({'0', str(c), str(d)})
chk('C13 line hunt (|v|+|w| <= 32) finds exactly the two known families + 0 for each m', len(cores) == 4 and all(set(eval(cc)) == w for cc, w in zip(cores, want)), str(cores))
# lethal controls
def selfenc(Q, m, n):
    num, den = Q.numerator, Q.denominator; q = Q
    for i in range(n):
        dig = (num * pow(den, -1, 2 ** (i + 1)) % 2 ** (i + 1)) >> i
        par = q.numerator & 1
        if dig != par: return False
        q = (m * q + 1) / 2 if par else q / 2
    return True
chk('L1 lethal: planted fake line 1/5 (m = 3) and 1/7 (m = 15) are rejected; true 7/15 (m = 15) accepted',
    not selfenc(Fraction(1, 5), 3, 200) and not selfenc(Fraction(1, 7), 15, 200) and selfenc(Fraction(7, 15), 15, 200))
# corrupt one law entry -> the tree check must see violations
def T(m, y): return (m * y + 1) >> 1 if y & 1 else y >> 1
m = 15; lvl = [(0, 0, 0), (1, T(m, 1), 1)]; hit = 0
fake = lambda Y8, M8: ('S.', 'S.') if (Y8, M8) == (0, 1) else None
for n in range(1, 40):
    nxt = []
    for x, Y, U_ in lvl:
        if Y & 1: continue
        mu = m ** U_
        kids = [(x + (b << n), T(m, Y + b * mu), U_ + b) for b in (0, 1)]
        pat = tuple('xx' if Yc & 1 else ''.join('S' if T(m, Yc + b2 * m ** Uc) % 2 == 0 else '.' for b2 in (0, 1)) for (_, Yc, Uc) in kids)
        if fake(Y % 8, mu % 8) is not None and pat != fake(Y % 8, mu % 8): hit += 1
        nxt.extend(kids)
    lvl = nxt
chk('L2 lethal: a corrupted law entry is caught on the real tree', hit > 0, f'violations {hit}')
# kin wall lethal: drop the 2^j term from D and the identity must break
bad = 0
for _ in range(500):
    p = 5; i = 2; j = 6; a_ = 3; k = i + a_; pk = p ** k; inv2 = pow(2, -1, pk)
    s1 = [1] * a_ + [0] * (j - a_); rng.shuffle(s1); s2 = [1] * (a_ - 1) + [0] * (j - a_ + 1); rng.shuffle(s2)
    x = rng.randrange(p ** i)
    def run2(word):
        v = x
        for b in word: v = inv2 * (p * v + 1) % pk if b else inv2 * v % pk
        return v
    def Iw2(word):
        I = 0
        for pos, b in enumerate(word):
            if b: I = p * I + 2 ** pos
        return I
    Dw = Iw2(s1) - p * Iw2(s2)
    if (run2(s1) - p * run2(s2) - 1) % pk != (pow(2, -j, pk) * Dw) % pk: bad += 1
chk('L3 lethal: the kin-wall identity without its 2^j term fails', bad == 500, f'fails {bad}/500')
nf = sum(1 for r in res if r.startswith('FAIL'))
res.append(f'TOTAL {len(res) - nf}/{len(res)} PASS')
open(R + 'verify.txt', 'w').write('\n'.join(res) + '\n')
print('\n'.join(res))
