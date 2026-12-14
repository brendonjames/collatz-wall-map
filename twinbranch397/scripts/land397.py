# Build 397 P0.1 + E1: landing identities of converging 3x+1 orbits, 3^U x0 + B = 2^K (x_T = 1).
# Exact criterion: q > 1  <=>  2^K > 6 rad(x0') rad(B)  (x0' = odd part data folded in), for x0 = 3^m: <=> Sq(B) > 6(1 - rho), rho = 3^(U+m)/2^K.
import sys, json, math
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/radheight364/scripts')
from radlib364 import factor, rad_of
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 40
def landing(x0):
    """returns (U, K, C, odd values) with 3^U x0 + C = 2^K, the 3x+1 map with halvings counted in K"""
    x, K, C, U = x0, 0, 0, 0
    odd = []
    while x % 2 == 0: x //= 2; K += 1
    while x != 1:
        odd.append(x)
        y = 3 * x + 1; C = 3 * C + 2 ** K; U += 1
        while y % 2 == 0: y //= 2; K += 1
        x = y
    assert 3 ** U * x0 + C == 2 ** K
    return U, K, C, odd
def sigma_red(A, B, C, r):
    L = mp.log(A) + mp.log(B) + mp.log(C)
    return (2 * L - 8 * mp.log(2)) / mp.log(r)
def small_square_part(n, P):
    """product of p^(e-1) over primes p < P with p^2 | n (exact, by trial division)"""
    s = 1; found = []
    from sympy import primerange
    for p in primerange(3, P):
        if n % (p * p) == 0:
            e = 0; m = n
            while m % p == 0: m //= p; e += 1
            s *= p ** (e - 1); found.append((p, e))
    return s, found
if __name__ == '__main__':
    mode = sys.argv[1]; out = []
    def say(s): out.append(s); print(s, flush=True)
    if mode == 'p0':
        U, K, C, odd = landing(27)
        say(f'27: U = {U} odd steps, K = {K} halvings; identity 3^{U}*27 + C = 2^{K}, C = 2^{K} - 3^{U + 3} = {C}  [{C == 2 ** K - 3 ** (U + 3)}]')
        f = factor(C, 600); r = 6 * rad_of(f); sq = C // rad_of(f)
        rho = F(3 ** (U + 3), 2 ** K)
        q = mp.log(2 ** K) / mp.log(r)
        say(f'   C = {f}; rad(ABC) = 6 rad(C) = {r}; square part Sq(C) = C/rad(C) = {sq}')
        say(f'   q = {mp.nstr(q, 12)};  rho = 3^(U+3)/2^K = {mp.nstr(mp.mpf(rho.numerator) / rho.denominator, 12)};  6(1 - rho) = {mp.nstr(6 * (1 - mp.mpf(rho.numerator) / rho.denominator), 12)}')
        say(f'   exact criterion q > 1 <=> Sq(C) > 6(1 - rho): {sq} > {mp.nstr(6 * (1 - mp.mpf(rho.numerator) / rho.denominator), 8)} -> {sq * 2 ** K > 6 * (2 ** K - 3 ** (U + 3))}')
        say(f'   if C were squarefree: q would be log 2^K / log(6 C) = {mp.nstr(mp.log(2 ** K) / mp.log(6 * C), 12)}')
        say(f'   brief criterion "q > 1 <=> Sq > 6": Sq = {sq} -> {"> 6" if sq > 6 else "<= 6"}, while q {"> 1" if q > 1 else "< 1"}')
        prod = F(1)
        for x in odd: prod *= F(3 * x + 1, 3 * x)
        say(f'   1/rho = prod over the {len(odd)} odd values of (1 + 1/(3x)) = {mp.nstr(mp.mpf(prod.numerator) / prod.denominator, 12)}  [exact: {prod == 1 / rho}]; last odd value {odd[-1]}; the five smallest odd values visited {sorted(odd)[:5]}')
        sm = sorted(odd)[:8]; part = F(1)
        for x in sm: part *= F(3 * x + 1, 3 * x)
        say(f'   share of log(1/rho) carried by the 8 smallest odd values: {mp.nstr(mp.log(mp.mpf(part.numerator) / part.denominator) / mp.log(mp.mpf(prod.numerator) / prod.denominator), 6)}')
        A_, B_, C_ = 3 ** (U + 3), C, 2 ** K
        say(f'   sigma (2-adically reduced curve ratio) = {mp.nstr(sigma_red(A_, B_, C_, r), 10)}')
    if mode == 'pow3':
        M = int(sys.argv[2]); SECS = int(sys.argv[3]); PS = int(sys.argv[4]); rows = []
        for m in range(1, M + 1):
            U, K, C, odd = landing(3 ** m)
            B = C; rhoc = 1 - mp.mpf(B) / mp.mpf(2) ** K           # rho = 3^(U+m)/2^K
            thr = float(6 * (1 - rhoc))                           # q > 1 <=> Sq(B) > thr
            f = factor(B, SECS) if m <= 80 else None
            row = dict(m=m, U=U, K=K, Bbits=B.bit_length(), thr=float(thr))
            if f is not None:
                rB = rad_of(f); sq = B // rB; r = 6 * rB
                row.update(full=True, q=float(mp.log(2) * K / mp.log(r)), sq_log2=float(mp.log(sq, 2)), sigma=float(sigma_red(3 ** (U + m), B, 2 ** K, r)),
                           sqprimes=[(p, e) for p, e in f.items() if e > 1], verdict='q>1' if sq > thr else 'q<1')
            else:
                s, found = small_square_part(B, PS)
                row.update(full=False, small_sq=s, sqprimes=found,
                           verdict='q>1 (certified by small squares)' if s > thr else ('q>1 (threshold < 1, certified)' if thr < 1 else 'q<1 unless a square of a prime >= %d divides B' % PS))
            rows.append(row)
            say(f'm={m}: U={U} K={K} Bbits={row["Bbits"]} 6(1-rho)={thr:.4f} ' + (f'q={row["q"]:.6f} log2Sq={row["sq_log2"]:.3f} sigma={row["sigma"]:.4f} squares={row["sqprimes"]} {row["verdict"]}' if row['full'] else f'[screen p<{PS}] small square part {row["small_sq"]} {row["sqprimes"]} -> {row["verdict"]}'))
        json.dump(rows, open(sys.argv[5] + '.json', 'w'))
    if mode == 'gen':
        N = int(sys.argv[2]); SECS = int(sys.argv[3]); PS = int(sys.argv[4]); rows = []; tally = {}
        for x0 in range(2, N + 1):
            U, K, C, odd = landing(x0)
            if C == 0:                                        # x0 a power of 2 (C1, base-4 type): U = 0, B = 0, no triple
                tally['degenerate B = 0 (x0 = 2^a)'] = tally.get('degenerate B = 0 (x0 = 2^a)', 0) + 1; continue
            g = math.gcd(3 ** U * x0, 2 ** K)                 # = 2^v2(x0)
            A_, B_, C_ = 3 ** U * x0 // g, C // g, 2 ** K // g
            assert A_ + B_ == C_ and math.gcd(A_, B_) == 1
            r0 = 1; y = A_
            for pr in (2, 3):
                while y % pr == 0: y //= pr
            fx = factor(y, 30); r0 = rad_of(fx)               # rad of the seed's part prime to 6
            thr = mp.mpf(6) * r0 * B_ / C_                     # q > 1 <=> Sq(B) > thr
            if thr < 1: v = 'q>1 free (threshold < 1)'
            else:
                fB = factor(B_, SECS)
                if fB is not None:
                    sq = B_ // rad_of(fB); v = 'q>1 by squares' if sq > thr else 'q<1 (full factorization)'
                else:
                    sm, found = small_square_part(B_, PS)
                    v = 'q>1 by small squares' if sm > thr else 'q<1 unless a big prime square divides B'
            tally[v] = tally.get(v, 0) + 1
            if v.startswith('q>1'): rows.append((x0, U, K, float(thr), v))
        say(f'general seeds 2..{N}: {tally}')
        for r in rows: say(f'   x0 = {r[0]}: U = {r[1]}, K = {r[2]}, threshold 6 rad(x0)(1 - rho) = {r[3]:.4f}: {r[4]}')
    open(sys.argv[-1] + '.txt' if mode == 'pow3' else (sys.argv[5] if mode == 'gen' else sys.argv[2]), 'w').write('\n'.join(out) + '\n')
