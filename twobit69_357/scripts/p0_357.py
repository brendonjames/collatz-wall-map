#!/usr/bin/env python3
"""p0_357.py -- P0 premise checks for Build 357 (exact integers).
  P0.1a  for a1 >= 6, m = 3^(a1-1) u: (1 + 2^m) mod p for p in {5,7,13,19,37,73} depends only on m mod 36,
         and m mod 36 depends only on (a1 mod 2, u mod 4); Q mod 3^5 depends only on u mod 243 (= u * c5).
  P0.1b  the engine's class arithmetic (Q mod p, Q mod 3^5, Q mod 2^N, m mod 2-clock) equals the exact integer
         computation on random main and tail representatives, at every level used.
  P0.2   shadow census: all 0 <= i < j <= J with ternary digit sum S3(2^i + 2^j) <= 9; {0,1}-digit ones by weight."""
import sys, random
sys.path.insert(0, '/mnt/project-files/twobit69_357/scripts')
import tb357 as E

def p01a(n=5000, seed=357):
    rng = random.Random(seed); P36 = [5, 7, 13, 19, 37, 73]; bad = 0; seen = {}
    for _ in range(n):
        a1 = rng.randrange(6, 40); u = rng.randrange(1, 10 ** 6)
        while u % 2 == 0 or u % 3 == 0: u = rng.randrange(1, 10 ** 6)
        m = 3 ** (a1 - 1) * u
        key = (a1 % 2, u % 4)
        if m % 36 != seen.setdefault(key, m % 36): bad += 1
        for p in P36:
            if (1 + pow(2, m, p)) % p != (1 + pow(2, m % 36, p)) % p: bad += 1
        x = (1 + pow(2, m, 3 ** (a1 + 5))) % 3 ** (a1 + 5)
        assert x % 3 ** a1 == 0
        if x // 3 ** a1 % 243 != u * E.C5 % 243: bad += 1
    only_u = len({k[1] for k in seen}) == len(seen)
    return bad, seen, only_u

def p01b(n=400, seed=7):
    rng = random.Random(seed); bad = 0; checks = 0
    for w in (6, 9):
        P = E.Problem(w, smax=6)
        for lev in range(len(P.levels)):
            L, C2 = P.levels[lev]; ps = E.primes_at(L, C2); N = E.N_at(L)
            for _ in range(n // 10):
                # main representative
                a1 = rng.randrange(0, 6)
                while True:
                    m = rng.randrange(1, 10 ** 7)
                    if (a1 == 0 and m % 2 == 0) or (a1 > 0 and m % 2 and E.v3(m) == a1 - 1): break
                Mm = P.Mm(lev, a1); cls = ('M', a1, m % Mm, Mm)
                Q = (1 + 2 ** m) // 3 ** a1; assert (1 + 2 ** m) % 3 ** a1 == 0 and Q % 3
                for p in ps:
                    o2, o3 = E.CL[p]; checks += 1
                    if P.Q_mod_p(cls, p, o2, o3) != Q % p: bad += 1
                checks += 1
                if P.Q_mod_243(cls) != Q % 243: bad += 1
                if w == 9 and m >= N:
                    checks += 1
                    if P.Q_mod_2N(cls, N) != Q % 2 ** N: bad += 1
                # tail representative
                a1 = rng.randrange(6, 14); u = rng.randrange(1, 3 * 10 ** 4)
                while u % 2 == 0 or u % 3 == 0: u = rng.randrange(1, 3 * 10 ** 4)
                m = 3 ** (a1 - 1) * u
                Ma, Mu = P.Ma(lev), P.Mu(lev); cls = ('T', a1 % Ma, Ma, u % Mu, Mu)
                for p in ps:
                    o2, o3 = E.CL[p]; checks += 1
                    Qp = (1 + pow(2, m, p)) * pow(3, -a1, p) % p
                    if P.Q_mod_p(cls, p, o2, o3) != Qp: bad += 1
                x = (1 + pow(2, m, 3 ** (a1 + 5))) % 3 ** (a1 + 5); checks += 1
                if P.Q_mod_243(cls) != x // 3 ** a1 % 243: bad += 1
                if w == 9:
                    checks += 1
                    Q2 = (1 + pow(2, m, 2 ** (N + a1 * 2))) * pow(3, -a1, 2 ** N) % 2 ** N
                    if P.Q_mod_2N(cls, N) != Q2: bad += 1
    return bad, checks

def census(J=600):
    out = []
    for j in range(1, J + 1):
        for i in range(j):
            x = 2 ** i + 2 ** j; s = 0; ones = 0; ok01 = True
            while x:
                x, d = divmod(x, 3); s += d; ones += d == 1; ok01 &= d < 2
            if s <= 9: out.append((i, j, s, ok01))
    return out

if __name__ == '__main__':
    bad, seen, only_u = p01a()
    print('P0.1a  5000 random (a1 >= 6, u): mismatches', bad)
    print('       m mod 36 by (a1 mod 2, u mod 4):', dict(sorted(seen.items())), '| depends on u mod 4 alone:', only_u)
    print('       lemma constant c5 =', E.C5)
    bad, checks = p01b()
    print(f'P0.1b  engine class arithmetic vs exact integers, w = 6 and 9, every level: {bad} mismatches in {checks} checks')
    c = census(600)
    print(f'P0.2   shadow census j <= 600: {len(c)} pairs with S3(2^i + 2^j) <= 9')
    for i, j, s, ok in c:
        print(f'       i={i:3d} j={j:3d} S3={s}' + ('  {0,1}-digits (true two-bit #406 value, weight %d)' % s if ok else ''))
