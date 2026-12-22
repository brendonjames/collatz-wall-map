"""Build 590: the 2p-th character moments of the rung-3a product, exactly (p = 2 regresses 530; p = 3 is the target; p = 4 is a bonus).
G(x) = prod_(s=2..k) (1 + e(x/3^s)), e(y) = exp(2 pi i y), so |G(x)|^2 = prod |1 + e(x/3^s)|^2 (530's F without its phase factor).
Sums over x mod 3^k:  full  S(k) = sum_x |G|^(2p);  class  C(k) = sum_(x = c mod 3) |G|^(2p) (c = 1 or 2; 530's rows run over one such class);
zero class Z(k) = sum_(x = 0 mod 3).
Method A (carry machine, PROVED in build590.md): |1 + e(y)|^(2p) = sum_(|eps| <= p) C(2p, p + eps) e(eps y).  Summing e(x m / 3^k) over a class keeps only
  m = sum_s eps_s 3^(k-s) with 3^(k-1) | m; for p <= 4, |m| < 2 3^(k-1), so m in {0, +-3^(k-1)}.  Reading the digits eps from the bottom,
  eps_j + c_j = 3 c_(j+1) with carries c in {-1, 0, 1}: a_k = weight of strings ending at carry 0 (m = 0), b_k = ending at +1 (m = 3^(k-1)).
  Then S = 3^k a_k, C = 3^(k-1)(a_k - b_k) (e(1/3) + e(-1/3) = -1), Z = 3^(k-1)(a_k + 2 b_k).
Method B (independent, exact integers): P(z) = prod_s (z^-d + 2 + z^d)^p, d = 3^(k-s), folded mod z^(3^k) - 1 by shifted adds (int64 while the
  coefficient total (4^p)^(k-1) < 2^62, Python integers beyond), class sums read off the coefficients at 0 and +-3^(k-1).
Method C (sanity, floating): direct evaluation at every x for k <= 9.
usage: sextic590.py KMAX OUT.txt OUT.json"""
import sys, json, math
import numpy as np
def machine(p, kmax):
    w = {e: math.comb(2 * p, p + e) for e in range(-p, p + 1)}
    st = {-1: 0, 0: 1, 1: 0}; out = {1: (1, 0)}
    for k in range(2, kmax + 1):
        nx = {-1: 0, 0: 0, 1: 0}
        for c, v in st.items():
            if not v: continue
            for co in (-1, 0, 1):
                e = 3 * co - c
                if -p <= e <= p: nx[co] += v * w[e]
        st = nx; out[k] = (st[0], st[1]); assert st[1] == st[-1]
    return out
def poly(p, k):
    n = 3 ** k; big = (4 ** p) ** (k - 1) >= 2 ** 62
    P = np.zeros(n, dtype=object if big else np.int64); P[0] = 1
    for s in range(2, k + 1):
        d = 3 ** (k - s); Q = np.zeros(n, dtype=P.dtype)
        for e in range(-p, p + 1): Q = Q + math.comb(2 * p, p + e) * np.roll(P, e * d)
        P = Q
    return P
def direct(p, k):
    n = 3 ** k; x = np.arange(n, dtype=np.float64); g2 = np.ones(n)
    for s in range(2, k + 1): g2 *= np.abs(1 + np.exp(2j * np.pi * x / 3 ** s)) ** 2
    g = g2 ** p
    return g.sum(), g[1::3].sum(), g[2::3].sum(), g[0::3].sum()
def main(kmax, out_txt, out_json):
    L = []; J = {}
    for p, kB in ((2, kmax), (3, kmax), (4, 9)):
        ab = machine(p, kmax); J[p] = {}
        L.append(f'== p = {p} (moment {2 * p}) ==')
        L.append('k | a_k | b_k | S = 3^k a | C = 3^(k-1)(a - b) | Z = 3^(k-1)(a + 2b) | B: exact polynomial agrees | C: float rel. err')
        for k in range(1, kmax + 1):
            a, b = ab[k]; S = 3 ** k * a; C = 3 ** (k - 1) * (a - b); Z = 3 ** (k - 1) * (a + 2 * b)
            okB = ''
            if k <= kB:
                P = poly(p, k); n = 3 ** k; h = 3 ** (k - 1)
                okB = str(int(P[0]) == a and (k == 1 or (int(P[h % n]) == b and int(P[(-h) % n]) == b)) and int(P.sum()) == (4 ** p) ** (k - 1)
                          and sum(int(P[i]) for i in range(0, n, h)) == a + 2 * b)
            errC = ''
            if k <= 9:
                f = direct(p, k); errC = f'{max(abs(f[0] - S) / S, abs(f[1] - C) / C, abs(f[2] - C) / C, abs(f[3] - Z) / Z):.1e}'
            L.append(f'{k} | {a} | {b} | {S} | {C} | {Z} | {okB} | {errC}')
            J[p][k] = {'a': a, 'b': b, 'S': S, 'C': C, 'Z': Z, 'polyB': okB, 'floatC': errC}
    L.append('p = 2: C = 3^(k-1) 6^(k-1) and b = 0 for every k (530\'s identity, regressed)')
    L.append('p = 3: (a, b) -> (20 a + 30 b, a + 6 b); a_(k+1) = 26 a_k - 90 a_(k-1); roots 13 +- sqrt 79; a_k = ((7 + sqrt 79) r+^(k-1) - (7 - sqrt 79) r-^(k-1)) / (2 sqrt 79)')
    L.append(f'      growth 13 + sqrt 79 = {13 + math.sqrt(79):.12f} per trit; per-trit RMS of |G| from the 6th moment: (13 + sqrt 79)^(1/6) = {(13 + math.sqrt(79)) ** (1 / 6):.10f}')
    open(out_txt, 'w').write('\n'.join(L) + '\n'); json.dump(J, open(out_json, 'w'), indent=1); print('\n'.join(L))
if __name__ == '__main__': main(int(sys.argv[1]), sys.argv[2], sys.argv[3])
