"""E1.2 / E2.3: the pigeonhole-to-sieve pipeline.
For order r over Q, a digit string (alphabet {0..q-1}) whose minimal recurrence has order L <= r is:
prefix of length a <= L-1 (arbitrary) + purely periodic tail whose own minimal polynomial is a product of
distinct cyclotomic factors Phi_e of total degree <= L - a.  We generate every such tail exactly
(run the product recurrence from every initial state, keep the ones that stay in the alphabet),
then close every resulting two-power equation (3^p-1) 2^n - E 3^m = F with the sieve.
mode c3: alphabet {0,1}  (any #406 counterexample)        -> floor for counterexamples
mode all: alphabet {0,1,2} (every 2^n, unconditional)     -> floor for all large n, small n by direct exact check."""
import sys, os, time, json, itertools, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common284 import *

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')

def phi(e):
    r = e; x = e; q = 2
    while q * q <= x:
        if x % q == 0:
            while x % q == 0: x //= q
            r -= r // q
        q += 1
    if x > 1: r -= r // x
    return r

def cyclo(e):
    """Phi_e(X) low->high integer coefficients, by exact division of X^e - 1 by Phi_d, d | e, d < e."""
    num = [-1] + [0] * (e - 1) + [1]
    for d in range(1, e):
        if e % d == 0:
            den = cyclo(d)
            # exact division num / den (den monic)
            num = num[:]
            q = [0] * (len(num) - len(den) + 1)
            for i in range(len(q) - 1, -1, -1):
                c = num[i + len(den) - 1]; q[i] = c
                for j, dj in enumerate(den): num[i + j] -= c * dj
            assert not any(num)
            num = q
    return num
_cyc = {}
def C(e):
    if e not in _cyc: _cyc[e] = cyclo(e)
    return _cyc[e]
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

def families(r, emax=400):
    es = [e for e in range(1, emax) if phi(e) <= r]
    out = []
    def rec(i, S, deg):
        if S: out.append((tuple(S), deg))
        for j in range(i, len(es)):
            ph = phi(es[j])
            if deg + ph <= r: rec(j + 1, S + [es[j]], deg + ph)
    rec(0, [], 0); return out

def tails(r, q):
    """all purely periodic nonzero sequences over {0..q-1} with Q-linear complexity <= r,
    as minimal-period patterns (every rotation listed separately)."""
    seen = set()
    for S, deg in families(r):
        Q = [1]
        for e in S: Q = pmul(Q, C(e))
        Per = 1
        for e in S: Per = Per * e // math.gcd(Per, e)
        for init in itertools.product(range(q), repeat=deg):
            s = list(init); ok = True
            while len(s) < Per + deg:
                x = -sum(Q[i] * s[len(s) - deg + i] for i in range(deg))
                if not 0 <= x < q: ok = False; break
                s.append(x)
            if ok and any(s):
                pat = tuple(s[:Per])
                assert all(s[j] == pat[j % Per] for j in range(len(s)))
                for pp in range(1, Per + 1):
                    if Per % pp == 0 and all(pat[j] == pat[j % pp] for j in range(Per)):
                        pat = pat[:pp]; break
                seen.add(pat)
    return seen

def lin_complexity_periodic(pat):
    """exact Q-linear complexity of the infinite periodic sequence (check by BM on 3 periods + 20)."""
    s = [pat[j % len(pat)] for j in range(3 * len(pat) + 20)]
    return bm_Q(s)[0]

def equations(R, q, top=True):
    """all shapes: free bottom block (b digits), purely periodic middle of Q-complexity c (c = 0: all-zero middle),
    free top block (t digits), with b + t + c <= R (t = 0 only, if top is False: forward/BM convention).
    Value: N = A + 3^b Mid + 3^(m+s) Top, m = b + k p;  (3^p - 1) N = F + E 3^m with
    E = B + (3^p - 1)(C_s + 3^s Top), F = (3^p - 1) A - 3^b B.  Zero middle: 2^n - Top 3^m' = A."""
    eqs = []
    T = {k: tails(k, q) for k in range(1, R + 1)}
    def blocks(L):
        return [val(bits, 3) for bits in itertools.product(range(q), repeat=L)] if L else [0]
    for c in range(0, R + 1):
        for t in range(0, (R - c if top else 0) + 1):
            for b in range(0, R - c - t + 1):
                if c == 0:
                    if t == 0: continue
                    for A in blocks(b):
                        for Top in blocks(t):
                            if Top == 0: continue
                            eqs.append((b, t, (), 0, A, Top, 1, Top, A))
                    continue
                pats = sorted(T[c] - (T[c - 1] if c > 1 else set()))
                for pat in pats:
                    p = len(pat); B = val(pat, 3); c1 = 3 ** p - 1
                    for s in range(p):
                        Cs = val(pat[:s], 3)
                        for A in blocks(b):
                            for Top in blocks(t):
                                eqs.append((b, t, pat, s, A, Top, c1, B + c1 * (Cs + 3 ** s * Top), c1 * A - 3 ** b * B))
    return eqs, T

def run(R, q, tag, top=True):
    t0 = time.time()
    pool = harvest(3_000_000)
    P(f'=== E1.2 pipeline, alphabet {{0..{q-1}}}, orders r <= {R} ===')
    for k in range(1, R + 1):
        Tk = tails(k, q)
        bypl = {}
        for t in Tk: bypl.setdefault(len(t), 0); bypl[len(t)] += 1
        # cross-check complexities by exact BM
        assert all(lin_complexity_periodic(t) <= k for t in Tk)
        P(f'  tails with Q-complexity <= {k}: {len(Tk)} patterns (all rotations), periods {dict(sorted(bypl.items()))}; '
          f'pigeonhole cap {q}^{k}-1 = {q**k-1}')
    eqs, T = equations(R, q, top)
    P(f'  equations to close: {len(eqs)} (top-free blocks {"included" if top else "excluded"})')
    distinct = {}; nopen = 0; maxJ = maxK = 0; kinds = {}
    for i, (a, t_, pat, s, A, Top, c1, E, F) in enumerate(eqs):
        key = (c1, E, F)
        if key not in distinct:
            cert = sieve_two_power(c1, E, F, pool)
            if cert is not None: assert verify_cert(c1, E, F, cert, pool), key
            distinct[key] = cert
        cert = distinct[key]
        if cert is None:
            nopen += 1
            if nopen <= 20: P('   OPEN:', (a, t_, ''.join(map(str, pat)), s, A, Top, c1, E, F))
            continue
        maxJ = max(maxJ, cert['J']); maxK = max(maxK, cert['K']); kinds[cert['kind']] = kinds.get(cert['kind'], 0) + 1
    P(f'  closed {len(eqs)-nopen}/{len(eqs)} (distinct {len(distinct)}); kinds {kinds}; max J {maxJ}, max K {maxK}; {time.time()-t0:.0f}s')
    return nopen, maxJ, maxK, eqs, T

def direct_floor(R, nmax, pr=2147483647):
    """For every n <= nmax: certify L_Q(W_3(2^n)) >= R+1 (or report its exact value if smaller)
    by full column rank over F_pr of the (N-r) x (r+1) shift matrix for every r <= R (rank_Fp <= rank_Q)."""
    import numpy as np
    low = []
    for n in range(1, nmax + 1):
        s = trits(1 << n); N = len(s)
        ok = True
        for r in range(0, R + 1):
            if N - r < r + 1: ok = False; break
            arr = np.array(s, dtype=np.int64)
            Mx = np.stack([arr[r - i:N - i] for i in range(r + 1)], axis=1) % pr
            if rank_Fp(Mx.tolist() if N < 300 else Mx.tolist(), pr) < r + 1: ok = False; break
        if not ok:
            L, Cf = bm_Q(s); low.append((n, N, L))
            if L > R: pass
    return low

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'c3':
        R = int(sys.argv[2])
        nopen, J, K, eqs, T = run(R, 2, 'c3')
        P(f'RESULT (c3): every {{0,1}} shape with Q-complexity <= {R} closed for n >= {J}, m >= {K}: open {nopen}')
        dump(os.path.join(RAW, f'E1_2_c3_r{R}.txt'))
    elif mode == 'all':
        R = int(sys.argv[2]); nmax = int(sys.argv[3])
        nopen, J, K, eqs, T = run(R, 3, 'all')
        P(f'RESULT (all digits): every {{0,1,2}} shape with Q-complexity <= {R} closed for n >= {J}, m >= {K}: open {nopen}')
        dump(os.path.join(RAW, f'E1_2_all_r{R}.txt'))
