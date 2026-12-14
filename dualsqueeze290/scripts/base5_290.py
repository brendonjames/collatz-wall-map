"""Build 290 E1 (1C): the base-5 {0,1} annihilator control.  Same pipeline as Build 284 with base 3 -> 5:
prefix block A (b digits) + purely periodic middle (Q-complexity c, period p) + top block (t digits), b + t + c <= R.
(5^p - 1) 2^n - E 5^m = F, closed by a 2-adic / 5-adic / prime sieve.  Canonical triples as in dedup290.
usage: python3 -I base5_290.py R"""
import sys, os, math, time, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, '/mnt/project-files/complexity284/scripts')
import e1b_284 as E1B
import common284 as C
B = 5
def val(ds): return sum(d * B ** j for j, d in enumerate(ds))
def smooth25(x):
    s = 1
    for q in (2, 5):
        while x % q == 0: x //= q; s *= q
    return s if x == 1 else 0
def order(g, l):
    o = l - 1
    for q in (2, 5):
        while o % q == 0 and pow(g, o // q, l) == 1: o //= q
    return o
def harvest5(N):
    out = {}
    for l in C.primes_upto(N):
        if l in (2, 5): continue
        s = 1; x = l - 1
        for q in (2, 5):
            while x % q == 0: x //= q; s *= q
        if pow(2, s, l) == 1 and pow(5, s, l) == 1:
            out[l] = (order(2, l), order(5, l))
    return out
def two_adic(E, F, J):
    mod = 1 << J; per = 1 << (J - 2)          # ord of 5 mod 2^J is 2^(J-2)
    return [m for m in range(per) if (E * pow(5, m, mod) + F) % mod == 0]
def five_adic(c1, F, K):
    mod = 5 ** K; per = 4 * 5 ** (K - 1)      # 2 is a primitive root mod 5^K
    return [n for n in range(per) if (c1 * pow(2, n, mod) - F) % mod == 0]
def sieve(c1, E, F, pool, J=8, K=3, x=4, y=1, Jmax=16, Kmax=6, xmax=6, ymax=3, maxit=30):
    for it in range(maxit):
        R2 = two_adic(E, F, J)
        if not R2: return dict(kind='2-adic', J=J, K=K)
        R5 = five_adic(c1, F, K)
        if not R5: return dict(kind='5-adic', J=J, K=K)
        N = math.lcm(4 * 5 ** (K - 1), 1 << x); M = math.lcm(1 << (J - 2), 5 ** y)
        per5 = 4 * 5 ** (K - 1); per2 = 1 << (J - 2)
        ns = [r + per5 * t for r in R5 for t in range(N // per5)]
        ms = [r + per2 * t for r in R2 for t in range(M // per2)]
        alive = [(a, b) for a in ns for b in ms]
        for l, (o2, o5) in sorted(pool.items()):
            if N % o2 or M % o5 or (c1 * E) % l == 0: continue
            alive = [(a, b) for (a, b) in alive if (c1 * pow(2, a % o2, l) - E * pow(5, b % o5, l) - F) % l == 0]
            if not alive: break
        if not alive: return dict(kind='sieve', J=J, K=K, N=N, M=M)
        if it % 4 == 0 and J < Jmax: J += 2
        elif it % 4 == 1 and K < Kmax: K += 1
        elif it % 4 == 2 and x < xmax: x += 1
        elif y < ymax: y += 1
        elif J < Jmax: J += 2
        elif K < Kmax: K += 1
        else: return None
    return None
def equations(R):
    q = 2; eqs = []
    T = {k: E1B.tails(k, q) for k in range(1, R + 1)}
    def blocks(L): return [val(bits) for bits in itertools.product(range(q), repeat=L)] if L else [0]
    for c in range(0, R + 1):
        for t in range(0, R - c + 1):
            for b in range(0, R - c - t + 1):
                if c == 0:
                    if t == 0: continue
                    for A in blocks(b):
                        for Top in blocks(t):
                            if Top: eqs.append((1, Top, A))
                    continue
                for pat in sorted(T[c] - (T[c - 1] if c > 1 else set())):
                    p = len(pat); Bv = val(pat); c1 = B ** p - 1
                    for s in range(p):
                        Cs = val(pat[:s])
                        for A in blocks(b):
                            for Top in blocks(t):
                                eqs.append((c1, Bv + c1 * (Cs + B ** s * Top), c1 * A - B ** b * Bv))
    return eqs
def canon(c1, E, F):
    g = math.gcd(math.gcd(c1, abs(E)), abs(F)); c, e, f = c1 // g, E // g, F // g
    while c % 2 == 0: c //= 2
    while e and e % 5 == 0: e //= 5
    return (c, e, f)
if __name__ == '__main__':
    R = int(sys.argv[1]); t0 = time.time()
    pool = harvest5(2_000_000)
    eqs = equations(R); can = sorted(set(canon(*e) for e in eqs))
    lines = [f'base 5, alphabet {{0,1}}, Q-complexity <= {R}: shapes {len(eqs)}, canonical triples {len(can)}; pool {len(pool)} primes']
    opened = []; kinds = {}
    for k in can:
        c = sieve(*k, pool)
        if c is None: opened.append(k)
        else: kinds[c['kind']] = kinds.get(c['kind'], 0) + 1
    lines.append(f'  closed {len(can) - len(opened)}/{len(can)}; kinds {kinds}; open {len(opened)}; {time.time()-t0:.0f}s')
    for k in opened[:20]: lines.append(f'   OPEN {k}')
    # direct: 2^n in base 5 with digits {0,1}, n <= 3000
    direct = [n for n in range(3001) if all(d < 2 for d in C.digits(1 << n, 5))]
    lines.append(f'  direct: 2^n with base-5 digits in {{0,1}}, n <= 3000: {direct}')
    # base 4 sanity: 2^n in base 4 for even n is 10...0, annihilated by X (order 1)
    lines.append('  base 4: 2^(2j) = 100..0 in base 4; the string satisfies s_(i+1) = 0 * s_i above the leading digit, i.e. Q(X) = X kills it: A_Q = 1, as briefed')
    print('\n'.join(lines))
    open(os.path.join(RAW, f'E1_base5_R{R}.txt'), 'w').write('\n'.join(lines) + '\n')
