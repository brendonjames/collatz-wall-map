"""Build 282 P0: premise checks for the (b-1) telescoping borrow law."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common282 import *
random.seed(282)
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

log('# P0.1 the (b-1) telescoping borrow law')
tot = 0; bases = [2, 3, 4, 5, 6, 9]
for b in bases:
    for i in range(50000 // len(bases) + 1):
        v = random.choice([random.randint(1, 10**3), random.randint(1, 10**12), random.randint(1, 10**40)]) if i > 400 else i + 1
        e, bor = borrow_chain(v, b)
        assert bor[-1] == 0                                   # top borrow out of D+1 vanishes
        assert all(0 <= x < b for x in e)
        assert sum(x * b**j for j, x in enumerate(e)) == (b - 1) * v   # the chain really computes bv - v
        Bv = sum(bor)
        assert S((b - 1) * v, b) == (b - 1) * Bv
        assert 1 <= Bv <= len(digits(v, b))                    # B in {1..D+1}
        tot += 1
log(f'  S_b((b-1)v) = (b-1) B_b(v), b_(D+2) = 0, chain digits = digits of (b-1)v: all {tot} cases, b in {bases}. HOLDS')

log('# P0.1 windowed law on infinite b-adic strings (negatives, rational ghosts)')
log('  window of N columns: sum_{j<N} e_j = (b-1)*sum_{j=1..N} b_j + (b_N - d_{N-1})   [the boundary term is the cold feed]')
def badic_digits(x, b, N):
    """first N b-adic digits of a rational x with denominator prime to b"""
    x = Fraction(x); p, q = x.numerator, x.denominator
    M = b**N; r = p * pow(q, -1, M) % M
    return [(r // b**j) % b for j in range(N)]
def window(x, b, N):
    d = badic_digits(x, b, N + 1); bor = [0]; e = []
    for j in range(N):
        t = (d[j-1] if j else 0) - d[j] - bor[j]; nb = 1 if t < 0 else 0
        e.append(t + b*nb); bor.append(nb)
    # e must equal the digits of (b-1)x mod b^N
    assert e == badic_digits((b - 1) * Fraction(x), b, N)
    lhs = sum(e); Bw = sum(bor[1:N+1]); defect = bor[N] - d[N-1]
    assert lhs == (b - 1) * Bw + defect
    return Bw, defect
for b in [3, 9]:
    for x in [5, 1234, -1, -5, -9, -17, -2, Fraction(76, 5), Fraction(251, 13), Fraction(-5, 7)]:
        row = []
        for N in [10, 11, 12, 40, 41]:
            Bw, df = window(x, b, N); row.append(df)
        log(f'  b={b} x={str(x):>7}: boundary defect (b_N - d_(N-1)) at N=10,11,12,40,41: {row}')
log('  positive integers: defect 0 once N > D+1 (the cold zeros close the sum).')
log('  negative integers: digits end in (b-1)(b-1)..., borrow stuck ON, defect = 1-(b-1) = 2-b forever; both full sums are infinite.')
log('  rationals with denominator prime to b: periodic digit tail, defect cycles with the period, never settles to 0.')
log('  R0+: c + h*t with t = 0 mod every b^N has the digits of c in every window and NO top: the law has nothing to close on.')

log('# P0.1 the channel signs in the midpoint frame u = y + 7')
for y, nm in [(-5, 'ghost -5'), (-9, 'ghost -9')]:
    y2, L = R32(y); log(f'  {nm}: y={y} ({y%8} mod 8, letter {L}) -> {y2};  u = {y+7} -> {y2+7};  u mod 8 = {(y+7)%8}')
cnt = {'L': 0, "L'": 0}; cntc = 0
for y in range(1, 400000):
    y2, L = R32(y)
    if L == 'L':
        u, u2 = y + 7, y2 + 7
        assert y % 8 == 3 and u % 8 == 2 and 8 * u2 == 9 * u - 2
        assert S(y, 9) + 5 == 8 * B(y2, 9)
        assert S(u, 9) + 8 * (1 + v_p(u, 9)) - 2 == 8 * B(u2, 9)
        # the header's original labelling (ghost -5 <-> u = 6 mod 8, 8u' = 9u+2) is false here:
        assert 8 * u2 != 9 * u + 2
        cnt['L'] += 1
    elif L == "L'":
        u, u2 = y + 7, y2 + 7
        assert y % 8 == 7 and u % 8 == 6 and 8 * u2 == 9 * u + 2
        assert S(y + 1, 9) == 8 * B(y2, 9)
        assert S(y + 1, 9) == S(y, 9) + 1 - 8 * v_p(y + 1, 9)
        assert S(u, 9) + 2 == 8 * B(u2, 9)
        cnt["L'"] += 1
    if cnt['L'] >= 10000 and cnt["L'"] >= 10000: break
log(f'  checked {cnt["L"]} L steps and {cnt["L\'"]} L\' steps (y >= 1):')
log('    L  (y = 3 mod 8, ghost -5, u = 2 mod 8): u\' = (9u-2)/8,  S9(u) + 8(1+v9(u)) - 2 = 8 B9(u\'),  S9(y) + 5 = 8 B9(y\')  HOLD')
log('    L\' (y = 7 mod 8, ghost -9, u = 6 mod 8): u\' = (9u+2)/8,  S9(u) + 2 = 8 B9(u\'),  S9(y+1) = 8 B9(y\')  HOLD')
log('    the header\'s labels (ghost -5 on u = 6, 9u+2) are swapped; the in-line correction is the right one.')
log(f'  u = 2 (ghost -5) is a fixed point: (9*2-2)/8 = {(18-2)//8};  S9(2)+8-2 = {S(2,9)+6} = 8*B9(2) = {8*B(2,9)}')

log('# P0.1 Collatz and #406 specializations')
c = 0
for x0 in random.sample(range(1, 10**9), 200):
    x = x0
    for _ in range(60):
        if x == 1: break
        if x % 2: x2 = (3 * x + 1) // 2; assert S(x, 3) + 1 == 2 * B(x2, 3)
        else: x2 = x // 2; assert S(x, 3) == 2 * B(x2, 3)
        x = x2; c += 1
log(f'  S3(x) + [x odd] = 2 B3(Tx): {c} Collatz steps. HOLDS')
for n in range(1, 2001): assert S(2**n, 3) == 2 * B(2**(n-1), 3)
log('  S3(2^n) = 2 B3(2^(n-1)), n = 1..2000. HOLDS')

log('# P0.2 what B_b(v) counts')
bad_runs = None; agree = 0
def weak_runs(v, b):
    d = [0] + digits(v, b) + [0]; tot = 0; run = 1
    # user's guess: sum of lengths of maximal weakly-increasing runs (LSB->MSB) over digits d_0..d_D
    dd = digits(v, b); runs = []; cur = [dd[0]]
    for x in dd[1:]:
        if x >= cur[-1]: cur.append(x)
        else: runs.append(cur); cur = [x]
    runs.append(cur); return sum(len(r) for r in runs)
for b in [2, 3, 4, 5, 9, 10]:
    for i in range(5000):
        v = random.randint(1, 10**random.randint(1, 30))
        Bv = B(v, b)
        assert Bv == B_compare(v, b) == B_plateau(v, b) == B_carries(v, b)
        if weak_runs(v, b) != Bv and bad_runs is None: bad_runs = (v, b, digits(v, b), Bv, weak_runs(v, b))
log('  three closed forms agree with the chain on 30,000 integers (b = 2,3,4,5,9,10):')
log('   (i)  column j borrows  <=>  b*(v mod b^j) < v mod b^(j+1)   [compare the string with itself shifted up one]')
log('   (ii) B = number of columns 0..D+1 of the padded string 0,d_0,...,d_D,0 whose plateau was ENTERED FROM BELOW BY A STEP UP')
log('   (iii) B = S_b(v) - (total carry mass when multiplying v by b-1 column by column)')
log(f'  the guess "sum of lengths of maximal weakly-increasing runs" counts every digit (= D+1) and FAILS, e.g. v={bad_runs[0]} b={bad_runs[1]} digits LSB-first {bad_runs[2]}: B={bad_runs[3]}, guess={bad_runs[4]}')
v = 0*1 + 2*3 + 1*9 + 1*27 + 2*81   # LSB-first 0? example 2,1,1,2
v = 2 + 1*3 + 1*9 + 2*27
log(f'  hand example: LSB-first trits 2,1,1,2 (v={v}): plateaus 2^,1v,1v,2^,0v -> B = {B(v,3)} (the run 1,1,2 is weakly increasing but only its top column borrows)')
log('  B/S has no fixed value: S - (b-1)B = (sum of digits on down-entered plateaus) - (sum of (b-1-d) on up-entered plateaus)')
ex = []
for b in [3, 9]:
    for D in [1, 2, 3, 4, 5, 6]:
        vals = [S(v, b) - (b-1)*B(v, b) for v in range(b**(D-1), b**D)]
        ex.append((b, D, min(vals), max(vals)))
        assert min(vals) == -(b-2)*D and max(vals) == (b-2)*(D-1)
log('  exact range of S_b(v) - (b-1)B_b(v) over D-digit v (exhaustive, b=3 and 9, D<=6): [-(b-2)D, (b-2)(D-1)]:')
for r in ex: log(f'    b={r[0]} D={r[1]}: min {r[2]}, max {r[3]}')

log('# P0.3 5x+1 control')
c4 = 0; c2 = 0; fail = 0
for x in range(1, 200000, 2):
    x2 = (5*x + 1) // 2
    if S(5*x+1, 5) != S(x, 5) + 1: fail += 1
    if (5*x + 1) % 4 == 0:
        x4 = (5*x + 1) // 4; assert S(x, 5) + 1 == 4 * B(x4, 5); c4 += 1
    # (5x+1)/2 in base 5 is not (b-1)*anything:
    if S(2*x2, 5) % 4 != 0: c2 += 1
assert fail == 0
log(f'  base 5: S5(5x+1) = S5(x)+1 always (no carries). When 4 | 5x+1: S5(x)+1 = 4 B5((5x+1)/4) on all {c4} cases. HOLDS')
log(f'  but the plain 5x+1 halving step 2x\' = 5x+1 has S5(2x\') not divisible by 4 in {c2} of 100,000 odd x: no telescoping law for /2 in base 5')
fam = 0
for q in [3, 4, 5, 7, 10]:
    for cc in range(q):
        for x in range(1, 3000):
            if (q*x + cc) % (q-1) == 0:
                assert S(x, q) + cc == (q-1) * B((q*x + cc)//(q-1), q); fam += 1
log(f'  general family: in base q, every step x -> (qx + c)/(q-1) with 0 <= c < q obeys S_q(x) + c = (q-1) B_q(x\'): {fam} checks, q in 3,4,5,7,10')
log('  3x+1 is the member of that family whose divisor (q-1 = 2) is ALSO the divisor of its other step x -> x/2,')
log('  so every letter (U and D) of a 3x+1 orbit obeys the law in one base. 5x+1 has U (base 5, /4 only) and D (/2) in different bases.')
open(os.path.join(os.path.dirname(__file__), '..', 'raw', 'P0.txt'), 'w').write('\n'.join(out) + '\n')
