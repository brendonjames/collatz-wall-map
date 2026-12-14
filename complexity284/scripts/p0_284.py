"""P0: annihilator identity, the Q(3)=0 trap and the (X-3) deflation lemma, the pigeonhole collapse lemma,
the base-4 control, and sieve controls (planted solutions must survive)."""
import sys, os, random, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common284 import *

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
random.seed(284)

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def peval(a, x): return sum(c * x ** i for i, c in enumerate(a))

def split(Q, f):
    """Q f = P_low + X^(d+1) P_high + interior; returns (interior coeffs j=r..d, P_low, P_high)."""
    r = len(Q) - 1; d = len(f) - 1
    prod = pmul(Q, f)
    return prod[r:d + 1], prod[:r], prod[d + 1:]

P('=== P0.1 the annihilator identity ===')
P('Convention (the brief\'s P0.1): Q(X) = sum q_i X^i, f(X) = sum eps_j X^j, coefficient of X^j in Q f is sum_i q_i eps_(j-i).')
cnt = 0
for trial in range(2000):
    r = random.randint(1, 6); d = random.randint(r, 60)
    Q = [random.randint(-4, 4) for _ in range(r + 1)]
    if Q[0] == 0: Q[0] = 1
    if random.random() < 0.5 and Q[r] == 0: Q[r] = random.choice([-1, 1])
    # build eps satisfying sum q_i eps_(j-i) = 0 for j >= r, i.e. eps_j = -(1/q0) sum_{i>=1} q_i eps_(j-i);
    # keep integrality by scaling: generate rationally then clear denominators
    from fractions import Fraction as Fr
    e = [Fr(random.randint(-3, 3)) for _ in range(r)]
    for j in range(r, d + 1):
        e.append(-sum(Q[i] * e[j - i] for i in range(1, r + 1)) / Q[0])
    den = 1
    for x in e: den = den * x.denominator // math.gcd(den, x.denominator)
    f = [int(x * den) for x in e]
    inter, Pl, Ph = split(Q, f)
    assert not any(inter)
    assert len(Pl) == r and len(Ph) == r  # deg <= r-1 each (deg(Qf) <= d + r = (d+1) + (r-1))
    assert pmul(Q, f) == Pl + [0] * (d + 1 - r) + Ph
    assert peval(Q, 3) * peval(f, 3) == peval(Pl, 3) + 3 ** (d + 1) * peval(Ph, 3)
    # converse: perturb one interior coefficient -> some interior coefficient nonzero
    g = [random.randint(-2, 2) for _ in range(d + 1)]
    inter2, _, _ = split(Q, g)
    assert inter2 == [sum(Q[i] * g[j - i] for i in range(r + 1)) for j in range(r, d + 1)]
    cnt += 1
P(f'P0.1a {cnt} random low-rank sequences (r = 1..6, d up to 60, Q integer, q0 != 0): interior coefficients j = r..d vanish,')
P('      P_low and P_high have exactly r coefficients each (degree <= r-1), Q f = P_low + X^(d+1) P_high exactly,')
P('      and Q(3) f(3) = P_low(3) + 3^(d+1) P_high(3). Converse (iff): on random sequences the interior coefficients equal the recurrence residuals entry by entry. OK')
P('      Proof (from scratch): coefficient j of Q f is sum_i q_i eps_(j-i) with 0 <= j-i <= d; for r <= j <= d every i = 0..r')
P('      is in range, so the coefficient IS the recurrence at j. The other coefficients sit at j < r (P_low) and d < j <= d + r')
P('      (P_high, shifted by X^(d+1)), r of each. Evaluate at X = 3. QED')

P('')
P('--- P0.1b the Q(3) = 0 trap ---')
P('Orientation check: with this convention, eps_j = lam^j satisfies the recurrence iff lam^j Q(1/lam) = 0, i.e. lam = 1/root.')
P('  so a factor (X - 3) in Q is the DECAYING mode 3^(-j), not the growing 3^j. (The brief computes Q = X - 3 as')
P('  eps_j = 3 eps_(j-1); in this convention it is -3 eps_j + eps_(j-1) = 0, eps_j = eps_(j-1)/3. Both force eps = 0 on {0,1}.)')
for Q, name in (([-3, 1], 'X - 3'), ([3, -4, 1], '(X-1)(X-3)'), ([-6, -1, 1], '(X-3)(X+2)')):
    sols = []
    for N in range(2, 13):
        for e in itertools.product((0, 1), repeat=N):
            inter, _, _ = split(Q, list(e))
            if not any(inter) and any(e): sols.append(e)
    kinds = sorted({(len(e), e) for e in sols if len(e) >= 6})[:3]
    P(f'  Q = {name}: nonzero {{0,1}} strings of length 2..12 annihilated: {len(sols)}; '
      f'all-ones only? {all(set(e) == {1} for e in sols if len(e) >= 4)}')
P('  So Q = (X-1)(X-3) kills 111...1 only because (X-1) already does: the brief\'s catch is right.')
# minimal annihilators: exhaustive {0,1} strings, unique minimal (2L <= N)
tot = 0; root3 = 0; tot3 = 0; root3_3 = 0
for N in range(4, 17):
    for e in itertools.product((0, 1), repeat=N):
        if not any(e): continue
        L, Cq = bm_Q(list(e))
        if 2 * L > N: continue
        tot += 1
        if peval(Cq, 3) == 0: root3 += 1
P(f'P0.1c exhaustive: every nonzero {{0,1}} string of length 4..16 whose minimal recurrence is unique (2L <= N): {tot} strings;')
P(f'      minimal polynomial with Q(3) = 0: {root3}.')
for N in range(4, 11):
    for e in itertools.product((0, 1, 2), repeat=N):
        if not any(e): continue
        L, Cq = bm_Q(list(e))
        if 2 * L > N: continue
        tot3 += 1
        if peval(Cq, 3) == 0: root3_3 += 1
P(f'      same over {{0,1,2}}, length 4..10: {tot3} strings, Q(3) = 0 in {root3_3}.')
assert root3 == 0 and root3_3 == 0

P('')
P('--- P0.1d the (X - 3) deflation lemma (PROVED) ---')
P('Lemma. Let eps in {0..q-1}^(d+1), Q in Z[X] of degree <= r annihilate the interior (Q f = P_low + X^(d+1) P_high),')
P('  and Q(3) = 0. If ||Q||_1 (q-1)(3^r - 1)/2 < 3^(d+1), then (X-3) divides Q, P_low and P_high in Z[X], and')
P('  Q/(X-3) annihilates the same interior with P_low/(X-3), P_high/(X-3). So a minimal annihilator never has the root 3')
P('  under that size condition.')
P('Proof. 0 = Q(3) f(3) = P_low(3) + 3^(d+1) P_high(3). Each coefficient of P_low is sum_(i<=j) q_i eps_(j-i), at most')
P('  ||Q||_1 (q-1) in size, so |P_low(3)| <= ||Q||_1 (q-1) sum_(j<r) 3^j = ||Q||_1 (q-1)(3^r - 1)/2 < 3^(d+1).')
P('  If P_high(3) != 0 the right side would be at least 3^(d+1) in size against |P_low(3)| < 3^(d+1). So P_high(3) = 0,')
P('  hence P_low(3) = 0. Dividing by the monic X - 3 is exact long division in Z[X] (no denominators), and a polynomial')
P('  vanishing at 3 has zero remainder. Now (X-3) [Q\' f - P_low\' - X^(d+1) P_high\'] = 0 in Z[X], which has no zero')
P('  divisors, so Q\' f = P_low\' + X^(d+1) P_high\' with deg P\' <= r - 2: Q\' annihilates the interior from r-1 on, which')
P('  contains the interior from r on. QED')
ok = 0
for trial in range(2000):
    q = random.choice((2, 3)); r0 = random.randint(1, 4)
    # take a string with a known low annihilator Qt, multiply by (X-3)
    pat = [random.randint(0, q - 1) for _ in range(random.randint(1, 4))]
    if not any(pat): pat[0] = 1
    p = len(pat); d = random.randint(3 * p + 5, 60)
    f = [pat[j % p] for j in range(d + 1)]
    Qt = [1] + [0] * (p - 1) + [-1]                     # 1 - X^p
    Q = pmul(Qt, [-3, 1])
    inter, Pl, Ph = split(Q, f)
    assert not any(inter) and peval(Q, 3) == 0
    norm = sum(abs(c) for c in Q)
    if norm * (q - 1) * (3 ** (len(Q) - 1) - 1) // 2 < 3 ** (d + 1):
        assert peval(Pl, 3) == 0 and peval(Ph, 3) == 0
        def div3(a):
            a = a[:]; out = [0] * (len(a) - 1)
            for i in range(len(a) - 1, 0, -1):
                out[i - 1] = a[i]; a[i - 1] += 3 * a[i]
            assert a[0] == 0; return out
        Q2, Pl2, Ph2 = div3(Q), div3(Pl), div3(Ph)
        assert Q2 == Qt
        inter2, Pl3, Ph3 = split(Q2, f)
        assert not any(inter2) and Pl3 == Pl2 and Ph3 == Ph2
        ok += 1
P(f'      checked on {ok} planted cases (q = 2, 3; Q = (1 - X^p)(X - 3)): P_low(3) = P_high(3) = 0, exact division in Z[X],')
P('      deflated identity reproduced coefficient for coefficient. OK')

P('')
P('=== E2.3 / P0.1e the pigeonhole collapse lemma (PROVED) ===')
P('Lemma. Let eps in {0..q-1}^N satisfy c_0 eps_j + c_1 eps_(j-1) + ... + c_L eps_(j-L) = 0 for L <= j <= N-1, c_0 != 0')
P('  (forward-deterministic: the newest digit is a function of the previous L). Let a = number of vanishing oldest')
P('  coefficients (c_L = ... = c_(L-a+1) = 0, c_(L-a) != 0), r\' = L - a. If the tail eps_a..eps_(N-1) is nonzero and has')
P('  length >= (q^r\' - 1) + r\', then the tail is purely periodic with period p <= q^r\' - 1, and a <= L - 1.')
P('Proof. On the tail the relation has order r\' with both end coefficients nonzero, valid for all windows inside the tail.')
P('  States s_i = (eps_(a+i), ..., eps_(a+i+r\'-1)) lie in {0..q-1}^r\'. Forward: s_(i+1) is determined by s_i (divide by c_0).')
P('  Backward: the oldest digit of s_i is determined by s_(i+1) (divide by c_(L-a)). So the step is injective on the')
P('  states that occur. The zero state maps to the zero state both ways, so a nonzero tail never visits it. With at least')
P('  q^r\' states s_0..s_(q^r\'-1) among q^r\' - 1 nonzero values, two coincide; take the first repeat s_i = s_k (i < k).')
P('  If i > 0, injectivity gives s_(i-1) = s_(k-1), an earlier repeat. So i = 0 and s_k = s_0 with k <= q^r\' - 1,')
P('  and then forward determinism repeats everything: eps_(a+j+k) = eps_(a+j). If a = L the relation says eps_j = 0 for')
P('  j >= L, a zero tail. QED')
P('  The brief\'s statement is right, with two fixes: (1) the length condition is on the TAIL (length >= q^r\' + r\' - 1),')
P('  (2) the brief swaps index conventions between P0.1 (q_0 = newest) and E2.3 (q_r = newest); both are fine separately.')
P('  Over {0,1,2} (the real alphabet of 2^n in base 3) the same proof gives period <= 3^r\' - 1.')
viol = 0; checked = 0; maxper = {}
for N in (14, 16):
    for e in itertools.product((0, 1), repeat=N):
        e = list(e)
        if not any(e): continue
        L, Cq = bm_Q(e)
        if L > 3: continue
        a = 0
        while Cq[L - a] == 0: a += 1
        rp = L - a
        tail = e[a:]
        if not any(tail): continue
        if len(tail) < 2 ** rp - 1 + rp: continue
        per = next(k for k in range(1, len(tail) + 1) if all(tail[j] == tail[j + k] for j in range(len(tail) - k)))
        checked += 1
        maxper[rp] = max(maxper.get(rp, 0), per)
        if per > 2 ** rp - 1 or a > L - 1: viol += 1
P(f'  exhaustive {{0,1}} strings of length 14 and 16 with L_Q <= 3: {checked} strings, violations {viol}; '
  f'largest tail period seen per r\': {maxper} (caps 1, 3, 7)')
viol3 = 0; checked3 = 0; maxper3 = {}
for e in itertools.product((0, 1, 2), repeat=11):
    e = list(e)
    if not any(e): continue
    L, Cq = bm_Q(e)
    if L > 2: continue
    a = 0
    while Cq[L - a] == 0: a += 1
    rp = L - a; tail = e[a:]
    if not any(tail) or len(tail) < 3 ** rp - 1 + rp: continue
    per = next(k for k in range(1, len(tail) + 1) if all(tail[j] == tail[j + k] for j in range(len(tail) - k)))
    checked3 += 1; maxper3[rp] = max(maxper3.get(rp, 0), per)
    if per > 3 ** rp - 1: viol3 += 1
P(f'  exhaustive {{0,1,2}} strings of length 11 with L_Q <= 2: {checked3} strings, violations {viol3}; largest period per r\': {maxper3} (caps 2, 8)')
assert viol == 0 and viol3 == 0
P('  Over Q the cap 2^r - 1 is never reached for r >= 3: the period-7 cycle needs the 7th-root-of-unity factor (degree 6),')
P('  so its Q-complexity is 7, not 3. Over F_2 the cap IS reached (period-7 string 1110100 has F_2 complexity 3):')
s7 = [1, 1, 1, 0, 1, 0, 0] * 4
P(f'    1110100 repeated: L_F2 = {bm_Fp(s7, 2)[0]}, L_F3 = {bm_Fp(s7, 3)[0]}, L_Q = {bm_Q(s7)[0]}')

P('')
P('=== P0.2 base-4 control ===')
for n in (10, 20, 40, 41):
    w = digits(1 << n, 4)
    LQ = bm_Q(w)[0]; LQr = bm_Q(w[::-1])[0]
    P(f'  W_4(2^{n}) = {"".join(map(str, w[::-1]))}_4 : L_Q LSB-first = {LQ} (= length: 0...01 is the worst case for a forward recurrence),'
      f' MSB-first = {LQr}')
P('  In the annihilator form, f = X^d (n even) is killed by Q = X (order 1, q_0 = 0): Q f = X^(d+1) * 1, so')
P('  Q(4) 2^n = 4^(d+1) P_high(4) reads 4 * 2^n = 4^(d+1): TRUE for n = 2d. Base 4 passes because 2^n = 4^d has solutions.')
P('  The same shape in base 3 reads 3 * 2^n = 3^(d+1) * P_high(3): impossible for n >= 1. This is why E1 must include')
P('  annihilators with q_0 = 0 (free top block): the forward (BM) convention alone would call 100...0 maximally complex.')
P('  Odd n in base 4 (2 * 4^d = 20...0_4): Q = X again, P_high = 2: 4 * 2^n = 4^(d+1) * 2, true.')
assert 4 * 2 ** 20 == 4 ** 11 and 4 * 2 ** 21 == 4 ** 11 * 2

P('')
P('=== P0.3 sieve controls (the E1 engine must not close equations that have large solutions) ===')
pool = harvest(3_000_000)
for (n0, m0, c1, E) in ((60, 37, 1, 1), (100, 61, 8, 5), (200, 120, 26, 7), (45, 28, 80, 41)):
    F = c1 * 2 ** n0 - E * 3 ** m0
    cert = sieve_two_power(c1, E, F, pool, Jmax=26, Kmax=14)
    P(f'  planted c1={c1}, E={E}, F = c1 2^{n0} - E 3^{m0}: sieve result {"CLOSED (BUG)" if cert else "stalls (correct)"}')
    assert cert is None or cert['J'] > n0 or cert['K'] > m0
for (n0, m0, c1, E) in ((5, 3, 1, 1), (8, 5, 1, 1), (3, 1, 1, 1)):
    F = c1 * 2 ** n0 - E * 3 ** m0
    cert = sieve_two_power(c1, E, F, pool)
    sm = small_solutions(c1, E, F, 60, 40)
    P(f'  small anchor 2^n - 3^m = {F}: small solutions {sm}; sieve closes n >= {cert["J"]}, m >= {cert["K"]} with primes {cert["primes"]}')
    assert verify_cert(c1, E, F, cert, pool)
dump(os.path.join(RAW, 'P0.txt'))
