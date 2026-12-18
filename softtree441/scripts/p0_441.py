# Build 441 P0: smooth seeds x0 = 2^a 3^b on 3x+1, landing triples 3^n + B = 2^K (n = U + b), certified q lower bounds without factoring B.
# rad(3^n * B * 2^K) <= 6B, so q = K log 2 / log rad >= K log 2 / log(6B) = q_free. q_free > 1 <=> 6B < 2^K <=> 6(1 - rho) < 1.
# usage: p0_441.py BMAX OUT
import sys
sys.dont_write_bytecode = True
import gmpy2
from gmpy2 import mpz
import mpmath as mp
mp.mp.dps = 50
L23 = mp.log(3, 2)

def landing(b, exact=True):
    """orbit of 3^b: returns U (odd steps), K (halvings), last odd value before the final power of 2, product of (3x+1)/(3x) as (num, den) (exact only if asked)"""
    x = mpz(3) ** b; U = 0; K = 0; last = None; num = mpz(1); den = mpz(1)
    while x != 1:
        y = 3 * x + 1
        if exact: num *= y; den *= 3 * x
        U += 1; last = x
        v = gmpy2.bit_scan1(y); y >>= v; K += v; x = y
    return U, K, last, num, den

def upper_semis(nmax):
    """pairs (n, K) with 2^K > 3^n and K/n the best upper approximations to log2 3 (upper convergents + semiconvergents), n <= nmax"""
    out = []; best = None
    for n in range(1, nmax + 1):
        K = int(mp.ceil(n * L23))
        e = K - n * L23
        if best is None or e < best: best = e; out.append((n, K, e))
    return out

if __name__ == '__main__':
    BMAX = int(sys.argv[1]); OUT = sys.argv[2]
    lines = []
    def say(s): lines.append(s); print(s, flush=True)
    # the 2^a factor is inert: x0 = 2^a 3^b halves a times first, so the reduced triple is the 3^b one (PROVED); exact check on a grid
    ok = True
    for b in range(1, 41):
        U, K, _, _, _ = landing(b)
        for a in range(0, 6):
            x = mpz(2) ** a * mpz(3) ** b; KK = 0; UU = 0
            while x != 1:
                if x % 2 == 0: x //= 2; KK += 1
                else: x = 3 * x + 1; UU += 1
            ok &= (UU == U and KK == K + a)
    say(f'P0.0 2^a inert: x0 = 2^a 3^b gives U equal and K + a halvings, triple 3^(U+b) 2^a + C 2^a = 2^(K+a) reduces by 2^a to the 3^b triple; checked a <= 5, b <= 40: {ok}')
    semis = upper_semis(6000)
    say('P0.1 best upper approximations K/n -> log2 3 (2^K > 3^n), n <= 6000, with excess eps = K - n log2 3:')
    say('   ' + ', '.join(f'({n},{K}) eps={mp.nstr(e, 4)}' for n, K, e in semis))
    rows = []; tally = {'free q>1': 0, 'not free': 0}; lasts = {}
    best_q = None; records = []
    for b in range(1, BMAX + 1):
        U, K, last, num, den = landing(b, b <= 200)
        n = U + b; B = mpz(2) ** K - mpz(3) ** n
        assert B > 0 and B % 2 == 1 and B % 3 != 0
        # 1/rho = product exactly (the drift identity)
        if b <= 200: assert num * mpz(3) ** n == den * mpz(2) ** K
        thr = mp.mpf(6) * mp.mpf(int(B)) / mp.mpf(2) ** K       # 6(1 - rho)
        qf = K * mp.log(2) / mp.log(6 * mp.mpf(int(B)))
        eps = K - n * L23                                      # = log2(1/rho) = log2(drift product)
        free = 6 * B < mpz(2) ** K
        tally['free q>1' if free else 'not free'] += 1
        lasts[int(last)] = lasts.get(int(last), 0) + 1
        rows.append((b, U, n, K, int(last), thr, qf, eps, free))
        if best_q is None or qf > best_q: best_q = qf; records.append((b, n, K, int(last), qf, thr, eps))
    say(f'P0.2 seeds 3^b, b = 1..{BMAX}: verdicts {tally}; share free {tally["free q>1"] / BMAX:.4f}')
    say(f'   drift identity 2^K / 3^n = prod over odd orbit values (1 + 1/(3x)) checked exactly (big-integer product) on every seed b <= 200: True; it is an algebraic identity of the orbit (telescoping 3x+1 = 2^v y), so it holds for all b')
    say(f'   last odd value before the final power of 2: {dict(sorted(lasts.items()))}')
    trip = {}
    for r in rows: trip.setdefault((r[2], r[3]), []).append(r[0])
    say(f'   distinct landing pairs (n, K): {len(trip)}; free among distinct pairs: {sum(1 for (n, K) in trip if 6 * (mpz(2) ** K - mpz(3) ** n) < mpz(2) ** K)}/{len(trip)}')
    for lo in range(0, BMAX, 300):
        blk = rows[lo:lo + 300]
        say(f'   b in ({lo}, {lo + 300}]: free {sum(1 for r in blk if r[8])}/{len(blk)}, distinct pairs {len({(r[2], r[3]) for r in blk})}, largest class {max(len([r for r in blk if (r[2], r[3]) == k]) for k in {(r[2], r[3]) for r in blk})}')
    say('P0.3 record certified lower bounds q >= q_free = K log2 / log(6B) (no factoring):')
    for b, n, K, last, qf, thr, eps in records:
        say(f'   b = {b}: (n, K) = ({n}, {K}), last odd {last}, 6(1 - rho) = {mp.nstr(thr, 6)}, eps = {mp.nstr(eps, 6)}, q >= {mp.nstr(qf, 10)}')
    semiset = {(n, K) for n, K, e in semis}
    hits = sorted({(r[2], r[3]) for r in rows if (r[2], r[3]) in semiset})
    say(f'P0.4 landing pairs that ARE best upper approximations: {[(p, trip[p][:6]) for p in hits]}')
    # nearest misses in eps (smallest drift excess achieved), versus the eps the higher mediants demand
    ep = sorted(rows, key=lambda r: r[7])[:12]
    say('   smallest drift excess eps achieved (b, n, K, last, eps, q_free): ' + '; '.join(f'({r[0]}, {r[2]}, {r[3]}, {r[4]}, {mp.nstr(r[7], 5)}, {mp.nstr(r[6], 7)})' for r in ep))
    for n, K, e in semis:
        if n >= 306:
            P = mp.mpf(2) ** e
            say(f'   mediant ({n}, {K}) demands drift product exactly 2^eps = 1 + {mp.nstr(P - 1, 6)}; the bare final step through (4^k - 1)/3 costs 1 + 1/(4^k - 1): needs 4^k - 1 > {mp.nstr(1 / (P - 1), 6)}')
    mx = max(r[6] for r in rows)
    say(f'P0.5 max q_free over b <= {BMAX}: {mp.nstr(mx, 10)}; q_free - 1 ~ -log2(6(1 - rho)) / K: a landing earns a big certified q only by a tiny 1 - rho, i.e. a tiny drift product')
    eps_free = mp.log(mp.mpf(6) / 5, 2)
    say(f'   free <=> 1/rho < 6/5 <=> eps < log2(6/5) = {mp.nstr(eps_free, 8)}; share of seeds with eps < log2(6/5): {sum(1 for r in rows if r[7] < eps_free) / BMAX:.4f} (must equal the free share)')
    say('P0.6 every non-5 tail: b, n, K, last odd, eps, rest = drift product / (1 + 1/(3 last)) - 1 (what the rest of the orbit cost):')
    for r in rows:
        if r[4] != 5:
            P = mp.mpf(2) ** r[7]; rest = P / (1 + mp.mpf(1) / (3 * r[4])) - 1
            say(f'   b = {r[0]}: ({r[2]}, {r[3]}), last {r[4]}, eps = {mp.nstr(r[7], 6)}, rest = {mp.nstr(rest, 5)}')
    win = [(n, int(mp.ceil(n * L23)), mp.nstr(mp.ceil(n * L23) - n * L23, 5)) for n in range(1, 8001) if mp.ceil(n * L23) - n * L23 < mp.mpf('0.0015')]
    say(f'   all n <= 8000 with eps(n) < 0.0015 (the only pairs a drift product below 1.0015 can land on): {win}')
    open(OUT, 'w').write('\n'.join(lines) + '\n')
