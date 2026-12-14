"""Build 306: base-switching evaluations of the #406 polynomial f (f(3) = 2^n), Hasse-at-2, cyclotomic folding, census re-check.
   Modes: P0, E1, E2.  Exact integers."""
import sys, random, math
from math import comb
OUT = '/mnt/project-files/baseswitch306/raw/'
def digits(x, b):
    t = []
    while x: t.append(x % b); x //= b
    return t
def ev(eps, q): return sum(e * q ** j for j, e in enumerate(eps))
def negabinary(N):
    t = []
    while N: r = N % 2; t.append(r); N = (N - r) // -2
    return t

def P0():
    f = open(OUT + 'P0.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
    say('# Build 306 P0')
    say('## P0.1 tautology: for any f in Z[X], (3 - q) | f(3) - f(q); so f(q) = 2^n mod |3 - q| is f(3) = 2^n mod |3 - q| renamed.')
    rnd = random.Random(306); ok = True
    for _ in range(2000):
        eps = [rnd.randint(-5, 5) for _ in range(rnd.randint(1, 40))]
        for q in range(-12, 13):
            if q != 3: ok &= (ev(eps, 3) - ev(eps, q)) % (3 - q) == 0
    say(f'   2000 random integer polynomials x q in [-12, 12]: (3 - q) | f(3) - f(q): {ok}')
    say('   Teeth need a size bound on |f(q)| smaller than |3 - q|.  For {0,1} polynomials |f(q)| <= sum_j |q|^j, which exceeds |3 - q| for every |q| >= 2 once deg >= 2;')
    say('   for q = -1 (|3-q| = 4): f(-1) = e_even - e_odd in [-w, w], 4 | f(-1): a real (weak) constraint; q = 1: 2 | w.  For q = -2 (mod 5): f(-2) is')
    say('   the negabinary value of the trit string (a bijection {0,1}-strings <-> Z), any residue mod 5 is reachable: no teeth.')
    for n in (0, 2, 8):
        eps = digits(2 ** n, 3); N2 = ev(eps, 2); Nm2 = ev(eps, -2)
        say(f'   n = {n}: trits {eps}; N_2 = f(2) = {N2}, N_-2 = f(-2) = {Nm2} (negabinary digits {negabinary(Nm2)}), f(-1) = {ev(eps, -1)}, '
            f'f(-5) = {ev(eps, -5)}; 4 | N_2 - N_-2: {(N2 - Nm2) % 4 == 0}; N_-2 = 2^n mod 5: {(Nm2 - 2 ** n) % 5 == 0}')
    bij = all(negabinary(ev(e, -2)) == e for e in ([1] + [rnd.randint(0, 1) for _ in range(rnd.randint(0, 30))] + [1] for _ in range(2000)))
    say(f'   negabinary bijection: 2000 random {{0,1}} strings with top digit 1 reproduced exactly from f(-2): {bij}')
    say('## P0.1b cyclotomic folding on n = 8 (256 = 100111_3): c_r = sum_{j = r mod m} eps_j; sum c_r 3^r = 2^n mod 3^m - 1')
    eps = digits(256, 3)
    for m in (2, 3, 4, 6, 12):
        c = [sum(eps[j] for j in range(len(eps)) if j % m == r) for r in range(m)]
        z = [complex(math.cos(2 * math.pi * r / m), math.sin(2 * math.pi * r / m)) for r in range(m)]
        fz = sum(e * z[j % m] for j, e in enumerate(eps)); cz = sum(c[r] * z[r] for r in range(m))
        say(f'   m = {m:2d}: c = {c}, sum c_r 3^r mod {3 ** m - 1} = {sum(c[r] * 3 ** r for r in range(m)) % (3 ** m - 1)}, 2^8 mod = {256 % (3 ** m - 1)};'
            f' |f(zeta)|^2 = {abs(fz) ** 2:.6f} = |sum c_r zeta^r|^2 = {abs(cz) ** 2:.6f}')
    say('## P0.2 Hasse at X = 2: 2^n = f(2 + 1) = N_2 + sum_{k>=1} sum_{j>=k} C(j,k) eps_j 2^(j-k)  (Taylor at 2 with step 1)')
    ok = True
    for t in range(503):
        if t < 3: eps = digits(2 ** [0, 2, 8][t], 3)
        else: eps = [1] + [rnd.randint(0, 1) for _ in range(rnd.randint(0, 60))] + [1]
        lhs = ev(eps, 3); N2 = ev(eps, 2)
        rhs = N2 + sum(comb(j, k) * eps[j] * 2 ** (j - k) for k in range(1, len(eps)) for j in range(k, len(eps)))
        ok &= lhs == rhs
        # Hasse at X = 1 (Build 280): f(1 + 2) = sum_k f^(k)(1)/k! 2^k
        rhs1 = sum(sum(comb(j, k) * eps[j] for j in range(k, len(eps))) * 2 ** k for k in range(len(eps)))
        ok &= lhs == rhs1
    say(f'   asserted on n = 0, 2, 8 and 500 random {{0,1}} polynomials (both expansions, at 2 with step 1 and at 1 with step 2): {ok}')
    say('   Comparison: at X = 1 the k-th Hasse coefficient is a plain binomial digit-sum (weight 2^k, positive); at X = 2 it is the')
    say('   k-th binomial transform of the binary integer N_2 (weight 1).  Both are exact rewrites of f(3); neither carries a size')
    say('   constraint that f(3) = 2^n did not already carry.  PROVED (Taylor), no new teeth.')
    f.close()

def recheck(n, K=400):
    x = pow(2, n, 3 ** K); j = 0
    while j < K and x % 3 != 2:
        x //= 3; j += 1
        if x == 0 and pow(2, n) < 3 ** K: return 'exact-2-free'
    return j

def E1(files_surv, files_rec, label):
    f = open(OUT + f'E1_{label}.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
    surv = sorted({int(l.split()[1]) for fn in files_surv for l in open(fn) if l.startswith('S ')})
    say(f'# Build 306 E1 ({label}): {len(surv)} window survivors, each re-checked exactly mod 3^400')
    res = [(n, recheck(n)) for n in surv]
    free = [n for n, r in res if r == 'exact-2-free']
    say(f'   fully 2-free (2^n in C_3): {free}')
    deep = sorted([(r, n) for n, r in res if r != 'exact-2-free'], reverse=True)
    say(f'   deepest first-2 positions j_min among survivors (n > 8): {deep[:12]}')
    say(f'   all survivors: {res}')
    # records: merge running records across shards (each shard file lists its own running records; global records = running max over n)
    recs = sorted((int(l.split()[1]), int(l.split()[2])) for fn in files_rec for l in open(fn) if l.startswith('R '))
    # replace window-capped values by exact j_min
    exact = dict((n, r) for n, r in res if r != 'exact-2-free' and n >= 9)
    recs = sorted(set(recs) | set(exact.items()))      # window-capped records (< 39) plus every survivor with its exact j_min
    best = -1; table = []
    for n, j in recs:
        jj = exact.get(n, j)
        if jj > best: best = jj; table.append((n, jj))
    say('   record table (n where j_min(n) beats every smaller n >= 9):')
    for n, j in table: say(f'      n = {n:>13d}   first 2 at trit {j}')
    f.close()

def E2():
    f = open(OUT + 'E2.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
    say('# Build 306 E2: cyclotomic box folding')
    say('## E2.1 (PROVED) the integer box has no teeth for any m <= d: the box is c_r in [0, B_r], B_r = #{j <= d : j = r mod m} >= 1, and')
    say('   >= 2 for every r once m <= (d + 1)/2.  Digits {0, 1, 2} in base 3 represent every residue mod 3^m - 1 (as 0 .. 3^m - 1), so EVERY')
    say('   residue class, in particular 2^n mod 3^m - 1, is hit by some box vector.  For (d+1)/2 < m <= d some B_r = 1, and the box is the')
    say('   digit set {0,1} on those columns: then it is #406 restricted to a few columns, again no new information beyond the digits.')
    for n, m in [(8, 2), (8, 3), (100, 12), (249968, 12), (249968, 36), (9076914, 36)]:
        d = math.floor(n * math.log(2) / math.log(3)); B = -(-(d + 1) // m)
        logcount = m * math.log10(B + 1) - math.log10(3 ** m - 1)
        say(f'   n = {n:>8d}, m = {m:2d}: d = {d}, box c_r <= {B}; expected box vectors per residue ~ (B+1)^m/(3^m - 1) = 10^{logcount:.1f}')
    say('## E2.2 the root-of-unity version (HEURISTIC count, PROVED congruence)')
    say('   In Z[zeta_m]: (3 - zeta) | f(3) - f(zeta), norm of (3 - zeta) = Phi_m(3); so f(zeta) = 2^n mod (3 - zeta).  The candidates are')
    say('   lattice points of the coset 2^n + (3 - zeta) whose every conjugate has |.| <= w.  Count ~ vol{|sigma(x)| <= w} / covol')
    say('   = (pi w^2)^(phi/2) / (Phi_m(3) * sqrt|disc| / 2^(phi/2)) ~ (c w / 3)^phi(m): enormous once w >= 14 (the standing weight floor).')
    for m in (3, 4, 6, 12):
        phi = {3: 2, 4: 2, 6: 2, 12: 4}[m]; Pm = {3: 13, 4: 10, 6: 7, 12: 73}[m]; disc = {3: 3, 4: 4, 6: 3, 12: 144}[m]
        for w in (4, 14, 100):
            cnt = (math.pi * w * w) ** (phi / 2) / (Pm * math.sqrt(disc) / 2 ** (phi / 2))
            say(f'   m = {m:2d} (Phi_m(3) = {Pm}), w = {w:3d}: ~{cnt:.3g} candidates for f(zeta)')
    say('   So the cyclotomic norm bound bites only for w below ~3, where #406 is already settled by hand.  No teeth.')
    # correlation test on near-misses: bottom-trit depth vs folded feasibility (feasibility is always 1)
    say('## E2.3 near-misses: folded feasibility is identically 1 (E2.1), so it cannot correlate with the {0,1}-prefix depth j_min.')
    f.close()

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'P0': P0()
    elif mode == 'E1': E1(sys.argv[3].split(','), sys.argv[3].split(','), sys.argv[2])
    elif mode == 'E2': E2()
