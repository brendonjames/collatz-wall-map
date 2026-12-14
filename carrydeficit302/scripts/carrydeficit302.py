#!/usr/bin/env python3
"""Build 302 P0 / E2 checks.  Modes: P0 | E2."""
import sys, random, math
from fractions import Fraction
sys.path.insert(0, '/mnt/project-files/complexity284/scripts')
RAW = '/mnt/project-files/carrydeficit302/raw/'
_out = None
def say(s=''):
    print(s); _out.write(s + '\n'); _out.flush()
def trits(x):
    t = []
    while x: t.append(x % 3); x //= 3
    return t
def S3(x): return sum(trits(x))
def from_trits(t): return sum(d * 3**i for i, d in enumerate(t))
def runs1(t):
    return sum(1 for i in range(len(t)) if t[i] == 1 and (i == 0 or t[i - 1] != 1))
def rank_mod(M, p):
    M = [[x % p for x in r] for r in M]; rk = 0; cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((r for r in range(rk, len(M)) if M[r][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], -1, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c]:
                f = M[r][c]; M[r] = [(a - f * b) % p for a, b in zip(M[r], M[rk])]
        rk += 1
    return rk
def rank_Q(M):
    """exact rank over Q by fraction-free elimination"""
    M = [[Fraction(x) for x in r] for r in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(rk + 1, len(M)):
            if M[r][c] != 0:
                f = M[r][c] / M[rk][c]; M[r] = [a - f * b for a, b in zip(M[r], M[rk])]
        rk += 1
    return rk
def A_Q(f):
    """least r such that some nonzero Q of degree <= r kills coefficients r..d of Q*f (Build 284 definition).
    Kernel test: matrix rows j = r..d, cols i = 0..r, entry f[j-i]; nonzero kernel iff rank < r+1.
    Rank mod a large prime <= rank over Q, so 'full rank mod p' certifies no annihilator; candidates confirmed over Q."""
    d = len(f) - 1; P = (1 << 61) - 1
    for r in range(0, d + 1):
        M = [[f[j - i] for i in range(r + 1)] for j in range(r, d + 1)]
        if len(M) < r + 1: return r
        if rank_mod(M, P) == r + 1: continue
        if rank_Q(M) < r + 1: return r
    return d + 1

def mode_P0():
    say('# Build 302 P0'); say()
    say('## P0.1 the alternating run identity  2^(n+1) + 1 = sum_r 3^(b_r) - sum_(r>=2) 3^(a_r)')
    say('  2^n = sum_r (3^(b_r) - 3^(a_r))/2 over runs [a_r, b_r) of 1-trits, a_1 = 0 (2^n = 1 mod 3).  Multiply by 2, move 3^(a_1) = 1.  PROVED.')
    for n in (0, 2, 8):
        t = trits(1 << n); bd = []
        for j in range(1, len(t) + 1):
            prev = t[j - 1]; cur = t[j] if j < len(t) else 0
            if prev == 1 and cur == 0: bd.append((j, +1))
            if prev == 0 and cur == 1: bd.append((j, -1))
        val = sum(s * 3**e for e, s in bd)
        say(f'   n = {n}: trits (low->high) {t}, R = {runs1(t)}, boundaries {bd}: sum = {val} = 2^{n+1} + 1: {val == 2**(n + 1) + 1}')
    random.seed(302); ok = True
    for _ in range(2000):
        L = random.randint(2, 60); t = [1] + [random.randint(0, 1) for _ in range(L - 2)] + [1]
        X = from_trits(t); bd = []
        for j in range(1, len(t) + 1):
            prev = t[j - 1]; cur = t[j] if j < len(t) else 0
            if prev == 1 and cur == 0: bd.append((j, +1))
            if prev == 0 and cur == 1: bd.append((j, -1))
        ok &= sum(s * 3**e for e, s in bd) == 2 * X + 1 and len(bd) == 2 * runs1(t) - 1
    say(f'   same identity 2X + 1 = sum(+-3^e) with 2R - 1 boundaries for 2000 random X in C_3 (trit 0 = 1): {ok}')
    say()
    say('## P0.1b R = 1 (PROVED by hand): 2^(n+1) + 1 = 3^b.  n = 0: 3 = 3; n = 1: 5 no.  n >= 2: 3^b = 1 mod 8 so b = 2c, and')
    say('  (3^c - 1)(3^c + 1) = 2^(n+1): two powers of 2 differing by 2 are 2 and 4, so 3^c = 3, b = 2, n = 2.  Only n = 0, 2.')
    say()
    say('## P0.1c the zero-gap wake-up lemma for A_Q (Build 284 definition: free blocks at both ends allowed)')
    say('  Claim (PROVED): for 1^B 0^G 1^T,  min(G + 1, B + T) <= A_Q <= B + T.')
    say('  Upper: Q = X^T kills coefficients B+T..d of X^T f, which read f on [B, B+G-1] = the gap.  Lower: let Q have order r <= G with lowest')
    say('  nonzero coefficient i0 and highest i1.  Solving for the newest digit, r\' = i1 - i0 <= G consecutive gap zeros force f(B+G) = 0')
    say('  unless the window j = B+G+i0 lies above d, i.e. i0 >= T; solving for the oldest digit forces f(B-1) = 0 unless r - i1 >= B.')
    say('  So r >= i1 + B >= i0 + B >= T + B.  (The brief\'s "B + T + 1" is off by one: the monomial X^T is a legal annihilator of order B + T.)')
    for (B, G, T) in ((3, 3, 3), (5, 2, 4), (4, 6, 3), (2, 8, 2), (6, 4, 6), (10, 10, 10), (30, 30, 30)):
        f = [1] * B + [0] * G + [1] * T
        a = A_Q(f)
        say(f'   1^{B} 0^{G} 1^{T}: w = {B + T}, s = {G}, A_Q = {a}   bounds [{min(G + 1, B + T)}, {B + T}]  ok: {min(G + 1, B + T) <= a <= B + T}')
    f = [1] * 30 + [0] * 30 + [1] * 30 + [0] * 30 + [1] * 30
    say(f'   1^30 0^30 1^30 0^30 1^30: R = 3, w = 90, s = 60, A_Q = {A_Q(f)}')
    say()
    say('## P0.2 forward doubling from X in C_3')
    say('  2X: digits 2 eps_j, no carries, S3 = 2w.  4X = 3X + X: digit j = eps_j + eps_(j-1) in {0,1,2}, no carries, S3 = 2w,')
    say('  and digit 2 occurs exactly where eps_j = eps_(j-1) = 1: (w - R) times.  PROVED.  8X = 2*(4X) carries exactly at the 2s.')
    ok = True
    xs = [1, 4, 256] + [from_trits([1] + [random.randint(0, 1) for _ in range(random.randint(0, 80))]) for _ in range(1000)]
    for X in xs:
        t = trits(X); w = sum(t); R = runs1(t)
        ok &= S3(2 * X) == 2 * w and S3(4 * X) == 2 * w and trits(4 * X).count(2) == w - R
    say(f'   asserted on n = 0, 2, 8 (X = 1, 4, 256) and 1000 random X in C_3: {ok}')
    for n in (8,):
        say(f'   n = 8: S3(2^8, 2^9, 2^10, 2^11, 2^12) = {[S3(2**(n + i)) for i in range(5)]}')
    say()
    say('## P0.2b census, 1 <= n <= 5000')
    eq = [n for n in range(1, 5001) if S3(2**(n + 1)) == S3(2**(n + 2))]
    both = [n for n in range(0, 5001) if S3(2**(n + 1)) == S3(2**(n + 2)) == 2 * S3(2**n)]
    dbl = [n for n in range(0, 5001) if S3(2**(n + 1)) == 2 * S3(2**n)]
    say(f'   S3(2^(n+1)) = S3(2^(n+2)): {len(eq)} of 5000 n (first: {eq[:15]})')
    say(f'   S3(2^(n+1)) = 2 S3(2^n) (<=> 2^n in C_3): n = {dbl}')
    say(f'   the full rigidity S3(2^(n+1)) = S3(2^(n+2)) = 2 S3(2^n): n = {both}')
    import collections
    diffs = collections.Counter(S3(2**(n + 2)) - S3(2**(n + 1)) for n in range(1, 5001))
    say(f'   S3(2^(n+2)) - S3(2^(n+1)): mean {sum(k * v for k, v in diffs.items()) / 5000:.3f}, P(=0) = {diffs[0] / 5000:.4f}, spread {min(diffs)}..{max(diffs)}')
    say('   Equal consecutive digit sums are COMMON (a small-integer coincidence); only the doubling rigidity is an iff for C_3, so the')
    say('   forward lens adds nothing beyond "2^n in C_3" itself.  The usable new content is the run identity.')

def mode_E2():
    say('# Build 302 E2: the four axes (w, s, R, A_Q)'); say()
    say('  For 2^n in C_3 with D trits: w + s = D; trit 0 = top trit = 1, so R runs of 1s and R - 1 runs of 0s: 1 <= R <= min(w, s + 1).')
    t = trits(256); f = t
    say(f'   2^8 = {t}: D = {len(t)}, w = {sum(t)}, s = {len(t) - sum(t)}, R = {runs1(t)}, A_Q = {A_Q(f)}')
    fams = {'1^30 0^30 1^30 (R=2)': [1]*30+[0]*30+[1]*30,
            '1^30 0^30 1^30 0^30 1^30 (R=3)': [1]*30+[0]*30+[1]*30+[0]*30+[1]*30,
            '1^20 0^20 1^20 0^20 1^20 0^20 1^20 (R=4)': ([1]*20+[0]*20)*3+[1]*20,
            '(10)^40 1 (periodic)': [1,0]*40+[1],
            '1^13 0 1^13 (s = 1)': [1]*13+[0]+[1]*13}
    for name, f in fams.items():
        say(f'   {name}: w = {sum(f)}, s = {len(f) - sum(f)}, R = {runs1(f)}, A_Q = {A_Q(f)}')
    say('  The periodic string has R = 41 but A_Q = 2; the block strings have R = 2..4 but w, s and A_Q all past the standing floors')
    say('  (w >= 14, s >= 7, A_Q >= 13).  So R is logically independent of the other three axes (PROVED by these examples).')

if __name__ == '__main__':
    mode = sys.argv[1]; _out = open(RAW + mode + '.txt', 'w')
    {'P0': mode_P0, 'E2': mode_E2}[mode]()
