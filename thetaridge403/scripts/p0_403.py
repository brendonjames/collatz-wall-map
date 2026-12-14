"""Build 403 P0: denominator audit, single-ridge-base counting, frozen depth classes, quadratic window, spray identity."""
import sys, os, random, math, json
sys.path.insert(0, os.path.dirname(__file__))
from lib403 import *
R = '/mnt/project-files/thetaridge403/raw/'
out = open(R + 'P0.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
random.seed(403)
# classes mod 3^8
units8 = [b for b in range(1, 3**8) if b % 3]
cls = [b for b in units8 if inC(rho(b, 8), 8)]
say(f'P0.0 classes: units mod 3^8 = {len(units8)}; ridge-root classes (rho_8 in C_8, i.e. ell >= 8) = {len(cls)}  ({len(cls)/len(units8)*100:.2f}%)')
# share by ell among lifts mod 3^9..3^12 (exact, every lift)
for R_ in (9, 10, 11):
    tot = 0; deep = 0
    for b in cls:
        for k in range(3**(R_ - 8)):
            B = b + k * 3**8
            tot += 1; deep += inC(rho(B, R_), R_)
    say(f'  lifts of the 256 classes to mod 3^{R_}: {tot}; with rho_{R_} in C_{R_} (ell >= {R_}): {deep} = {deep/tot:.6f} of the lifts = (2/3)^{R_-8} = {(2/3)**(R_-8):.6f}')
# P0.2 counting lemma, exhaustive over all 256 classes, j = 8..13 (one random lift of beta per class per j)
bad = 0; checks = 0
for j in range(8, 14):
    Cj = [int(x) for x in Cset(j)]
    for b in cls:
        B = b + random.randrange(3**(j - 8)) * 3**8
        ds = [depth(B, a, j) for a in Cj]
        for r in range(1, j + 1):
            cnt = sum(d >= r for d in ds); pred = 2**(j - r) if inC(rho(B, r), r) else 0
            checks += 1; bad += (cnt != pred)
say(f'P0.2 counting lemma #{{a in C_j : d(a) >= r}} = 2^(j-r) [rho_r in C_r]: {checks} checks (all 256 classes, j = 8..13, r = 1..j), {bad} failures')
say('  so in every ridge-root class exactly 2^(j-8) of the 2^(j-1) bases (1/128) have d >= 8, and exactly one (a = rho_j) has d >= j when rho_j in C_j')
# frozen depth: children of a with d(a) < j keep d exactly; children of d(a) >= j have d >= j
bad = 0; checks = 0
for _ in range(3000):
    j = random.randint(8, 12); n = random.randint(1, j); b = random.choice(cls)
    B = b + random.randrange(3**(j + n - 8)) * 3**8
    a = int(random.choice(Cset(j))); Ap = int(random.choice(Dset(n))); A = a + 3**j * Ap
    da = depth(B, a, j); dA = depth(B, A, j + n); checks += 1
    if da < j and dA != da: bad += 1
    if da >= j and dA < j: bad += 1
say(f'P0.2b depth classes are frozen under A = a + 3^j A\' (exact depth d < j inherited; d >= j stays >= j): {checks} random checks, {bad} failures')
say('  => the (ridge cylinder, off-ridge) 2x2 transfer is DIAGONAL: no mass ever flows between d >= 8 and d <= 7 bases.')
# P0.1 denominator audit
say('P0.1 phase audit. 339 Lemma 2: theta_a = (beta a^-1 mod 3^m)/3^j, a REAL number in [0, 3^n), m = j + n.')
say('  integer part = top n trits of beta a^-1 mod 3^m; fractional part = (beta a^-1 mod 3^j)/3^j = bottom j trits.')
stats = {}
bad = 0; checks = 0
for _ in range(4000):
    j = random.randint(8, 13); n = 8; m = j + n; Mm = 3**m; b = random.choice(cls)
    B = b + random.randrange(3**(m - 8)) * 3**8
    # bias toward deep bases half the time
    if random.random() < 0.5:
        rr = random.randint(8, m); r0 = rho(B, rr)
        if not inC(r0, min(rr, j)): continue
        a = r0 % 3**j
        if not inC(a, j): continue
    else:
        a = int(random.choice(Cset(j)))
    d = depth(B, a, m)
    if d < 8: continue
    x = B * pow(a, -1, Mm) % Mm; mu = B * pow(a, -2, Mm) % Mm
    sgn = 1 if (mu - 2) % 3**8 == 0 else -1
    assert (mu - 2 * sgn) % 3**8 == 0
    pin = (2 * sgn * a) % Mm
    # trits of x equal to trits of pin: exactly the bottom min(d, m) trits
    agree = v3((x - pin) % Mm) if x != pin else m
    checks += 1; bad += (agree != min(d, m))
    frac_pinned = (x % 3**j) == (pin % 3**j); int_pinned = (x == pin)
    key = 'd>=m' if d >= m else ('j<=d<m' if d >= j else '8<=d<j')
    s = stats.setdefault(key, [0, 0, 0]); s[0] += 1; s[1] += frac_pinned; s[2] += int_pinned
say(f'  x = beta a^-1 agrees with the pin +-2a in EXACTLY the bottom min(d, m) trits: {checks} checks, {bad} failures')
for k, (c, f, i) in sorted(stats.items()):
    say(f'  bases with {k:7s}: {c:5d}; fractional part of theta pinned to +-2a/3^j: {f}; whole theta pinned: {i}')
say('  => fraction pinned  <=>  d >= j  (the bottom d trits are the LEAST significant trits of the fraction; the free trits d..j-1 are its LEADING ones)')
say('     whole theta pinned <=> d >= m = j + n; then theta = +2a/3^j in [0,1) (mu = +2) or 3^n - 2a/3^j (mu = -2).')
say('  Brief case "r >= j + n": correct, and it happens for at most ONE base (a = rho_m mod 3^j). Case "8 <= r < j": theta mod 1 is free in its top j - r trits.')
# measured spread of theta frac on bases with 8 <= d < j
# P0.3 quadratic window
bad = 0; checks = 0
for _ in range(3000):
    j = random.randint(2, 12); n = random.randint(1, 12); a = int(random.choice(Cset(j))); Ap = int(random.choice(Dset(n)))
    A = a + 3**j * Ap; M = 3**(j + 2 * n); ai = pow(a, -1, M)
    lin = (ai - 3**j * ai * ai * Ap) % M; quad = (lin + 3**(2 * j) * ai**3 * Ap * Ap) % M
    exact = pow(A, -1, M); checks += 1
    lin_ok = exact == lin; pred = (j + 2 * v3(Ap) >= 2 * n) if Ap else True
    if lin_ok != pred: bad += 1
    if Ap % 3 and lin_ok != (j >= 2 * n): bad += 1
say(f'P0.3 two-step modulus 3^(j+2n): the linear formula A^-1 = a^-1 - 3^j a^-2 A\' is exact  <=>  j + 2 v3(A\') >= 2n  (so for every A\' with A\' != 0 mod 3: <=> j >= 2n): {checks} checks, {bad} failures')
say('  So the brief\'s nu (A\')^2 / 3^(2n-j) term is an integer (vanishes) exactly in the regime j >= 2n it uses; curvature lives only at j < 2n (369: j in [k,2k)).')
# P0.4 spray identity: sum over A' of |G_(j+n)(beta A^-1)| = |G_j(c)| * sum_A' f_n(theta - mu A')
bad = 0; mx = 0
for _ in range(400):
    j = random.randint(8, 11); n = random.randint(1, min(j, 6)); m = j + n; M = 3**m; b = random.choice(cls)
    B = b + random.randrange(3**(m - 8)) * 3**8; a = int(random.choice(Cset(j)))
    lhs = sum(Gabs(np.array([B * pow(a + 3**j * int(Ap), -1, M) % M]), m)[0] for Ap in Dset(n))
    x = B * pow(a, -1, M) % M; mu = B * pow(a, -2, M) % M
    rhs = Gabs(np.array([x % 3**j]), j)[0] * fiber(x, j, mu, n)
    mx = max(mx, abs(lhs - rhs) / max(lhs, 1e-300))
say(f'P0.4 spray identity sum_A\' |G_m(beta A^-1)| = |G_j| * F_n(theta_a; mu_a), F_n = sum_A\' f_n(theta_a - mu_a A\'): 400 random cases, max rel err {mx:.1e}')
say('  The child phases theta_a - mu_a A\' ARE the summation variable of F_n: the "linear spray" is already priced into every fiber sup.')
say('  The child\'s own next-level fraction is (theta_a - mu_a A\' mod 3^n)/3^n, so pricing the spray over two generations is exactly the 2n-trit fiber T_2n(mu) (j >= 2n), whose ridge rate T_2n(2)^(1/2n) decreases to 3.18809 (339: n <= 20).')
