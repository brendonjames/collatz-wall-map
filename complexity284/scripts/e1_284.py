"""E1: close every eventually-periodic {0,1} trit expansion of 2^n (prefix a, period p).
String eps_0..eps_d (LSB first), eps_j = prefix for j < a, eps_{a+j} = pi_{j mod p} for the tail.
Tail length T = d+1-a = k*p + s (0 <= s < p).  With m = a + k*p:
   (3^p - 1) 2^n - E 3^m = F,   E = B + (3^p - 1) C,   F = (3^p - 1) A - 3^a B,
B = sum pi_j 3^j (j<p), C = sum_{j<s} pi_j 3^j, A = prefix value.
We close the equation itself (all patterns, all phases, all {0,1} prefixes), with n >= J, m >= K by sieve;
every 2^n in C3 with 8 < n <= 5000 does not exist (exhaustive), so any counterexample has n > 5000, m > 2000."""
import sys, os, time, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common284 import *

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')

def cases(a, p):
    out = []
    prefixes = [val(bits, 3) for bits in itertools.product((0, 1), repeat=a)] if a else [0]
    for pat in itertools.product((0, 1), repeat=p):
        B = val(pat, 3)
        if B == 0: continue
        for s in range(p):
            C = val(pat[:s], 3)
            for A in prefixes:
                c1 = 3 ** p - 1; E = B + c1 * C; F = c1 * A - 3 ** a * B
                out.append((pat, s, A, c1, E, F))
    return out

def main(plan):
    t0 = time.time()
    pool = harvest(3_000_000)
    P(f'prime pool: {len(pool)} primes l <= 3e6 with ord_l(2), ord_l(3) both {{2,3}}-smooth')
    # exhaustive base: 2^n in C3 for n <= 5000
    t = time.time()
    C3 = [n for n in range(5001) if in_C3(1 << n)]
    assert C3 == [0, 2, 8]
    P(f'E1.0 exhaustive: 2^n has only trits 0/1 for n <= 5000 exactly at n = 0, 2, 8 ({time.time()-t:.1f}s).')
    P('     so a counterexample has n > 5000, d + 1 >= 3155 trits, and every exponent m = a + kp in E1 is > 3000.')
    total = 0; distinct = {}; worstJ = 0; worstK = 0; stats = []
    for (a, p) in plan:
        cs = cases(a, p); closed = 0; fails = []
        kinds = {'2-adic': 0, '3-adic': 0, 'sieve': 0}
        for (pat, s, A, c1, E, F) in cs:
            key = (c1, E, F)
            if key in distinct:
                cert = distinct[key]
            else:
                cert = sieve_two_power(c1, E, F, pool)
                if cert is not None:
                    assert verify_cert(c1, E, F, cert, pool), key
                distinct[key] = cert
            if cert is None:
                fails.append((pat, s, A, c1, E, F)); continue
            closed += 1; kinds[cert['kind']] += 1
            assert cert['J'] <= 5000 and cert['K'] <= 3000
            worstJ = max(worstJ, cert['J']); worstK = max(worstK, cert['K'])
        total += len(cs)
        sm = []
        for (pat, s, A, c1, E, F) in cs:
            for (n, m) in small_solutions(c1, E, F, 40, 25):
                # does this small solution correspond to an actual string of this shape?
                if m >= a and (m - a) % p == 0:
                    x = 1 << n; tr = trits(x)
                    T = len(tr) - a
                    if T == (m - a) + s and T > 0:
                        want = list(trits(A)) + [0] * (a - len(trits(A))) if a else []
                        want += [pat[j % p] for j in range(T)]
                        if tr == want: sm.append((n, ''.join(map(str, pat)), s, A))
        P(f'(a={a}, p={p}): {len(cs)} equations, closed {closed} '
          f'[2-adic {kinds["2-adic"]}, 3-adic {kinds["3-adic"]}, sieve {kinds["sieve"]}], open {len(fails)}; '
          f'genuine small strings by n: {dict(sorted(__import__("collections").Counter(x[0] for x in set(sm)).items()))}'
          + (f'; n = 8 fits: {sorted(set((x[1], x[2], x[3]) for x in sm if x[0] == 8))}' if any(x[0] == 8 for x in sm) else ''))
        for f_ in fails[:10]: P('   OPEN:', f_)
        stats.append(dict(a=a, p=p, eqs=len(cs), closed=closed, open=len(fails), kinds=kinds))
    P(f'total equations {total}, distinct (c1,E,F) {len(distinct)}, closed {sum(1 for c in distinct.values() if c)}; '
      f'max J = {worstJ}, max K = {worstK}; time {time.time()-t0:.0f}s')
    return stats, distinct

if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'main'
    if which == 'main':
        plan = [(0, p) for p in range(1, 9)] + [(a, p) for a in (1, 2, 3) for p in range(1, 5)]
        P('=== E1: periodic {0,1} expansions of 2^n, (a=0, p<=8) and (a<=3, p<=4) ===')
        stats, distinct = main(plan)
        # sample certificates
        P('--- sample certificates (c1, E, F) -> J, K, N, M, primes ---')
        for i, (k, c) in enumerate(sorted(distinct.items(), key=lambda kv: kv[0][0])[:12]):
            P(f'  {k}: {c}')
        P('--- certificate shape histogram ---')
        from collections import Counter
        P('  kinds:', Counter(c['kind'] for c in distinct.values() if c))
        P('  (J,K):', Counter((c['J'], c['K']) for c in distinct.values() if c).most_common(10))
        P('  primes used (top):', Counter(l for c in distinct.values() if c for l in c['primes']).most_common(15))
        json.dump(stats, open(os.path.join(RAW, 'E1_stats.json'), 'w'), indent=1)
        dump(os.path.join(RAW, 'E1.txt'))
    elif which == 'r3':
        # exactly the (a, p) list forced by the pigeonhole lemma for r <= 3, plus a = 3 tail (r=4 not needed)
        plan = [(0, p) for p in range(9, 13)] + [(a, p) for a in (4, 5, 6) for p in range(1, 5)]
        P('=== E1 extension: a = 0 with p = 9..12, and a = 4..6 with p <= 4 (every pattern) ===')
        main(plan)
        dump(os.path.join(RAW, 'E1_ext.txt'))
