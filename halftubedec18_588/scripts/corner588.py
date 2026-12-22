"""Build 588 P1/E2: the staircase density h(y) = sum_t (2/3)^t [y < r_t] (greedy remainders from r_0 = 3/2), with finite-horizon
certificates, all in exact rationals.
  P1  the transfer defect identity  P h_T - h_T = (2/3)^(T+1) ([y < r_(T+1)] - (2/3) r_(T+1))  checked at many exact rational y
  P2  exact enclosures of the corner mass  mu(C) = int_C h / int_[1,3/2) h,  C = [1, 9/8), from the truncation tail
  E2  return frequencies into C of exact rational orbits of the induced map T_1 (MEASURED), against the enclosure
usage: corner588.py OUT.txt OUT.json"""
import sys, json, random
from fractions import Fraction as F
TH = F(2, 3)
def greedy(T):
    r = F(3, 2); rs = []; gs = []
    for _ in range(T + 2):
        g = 1 if r >= 1 else 0; rs.append(r); gs.append(g); r = F(3, 2) * (r - g)
    return rs, gs
def s(c, y): return 1 if y < c else 0
def hT(rs, T, y): return sum(TH ** t * s(rs[t], y) for t in range(T + 1))
def P(f, y):
    v = f(F(2, 3) * y)
    if y < F(3, 4): v += f(1 + F(2, 3) * y)
    return TH * v
def mass(rs, T, a, b):   # int_a^b h_T exactly, plus the tail bound (b - a) * sum_{t > T} (2/3)^t = (b - a) * 3 (2/3)^(T+1)
    m = sum(TH ** t * (min(max(rs[t], a), b) - a) for t in range(T + 1))
    return m, (b - a) * 3 * TH ** (T + 1)
def main(out_txt, out_json):
    L = []; J = {}
    rs, gs = greedy(80)
    # P1
    rnd = random.Random(588); bad = 0; n = 0
    for T in (0, 1, 2, 5, 10, 20, 40):
        for _ in range(60):
            y = F(rnd.randrange(1, 3 * 10 ** 6), 2 * 10 ** 6)
            ys = [y] + [x for x in (rs[T + 1], rs[T + 1] - F(1, 10 ** 9), F(3, 4), F(3, 4) - F(1, 10 ** 9)) if 0 <= x < F(3, 2)]
            for yy in ys:
                lhs = P(lambda z: hT(rs, T, z), yy) - hT(rs, T, yy)
                rhs = TH ** (T + 1) * (s(rs[T + 1], yy) - TH * rs[T + 1]); n += 1; bad += lhs != rhs
    L.append(f'P1 transfer defect identity  P h_T - h_T = (2/3)^(T+1) ([y < r_(T+1)] - (2/3) r_(T+1)):  {n} exact checks, {bad} failures')
    J['P1'] = {'checks': n, 'failures': bad}
    # P2
    for T in (20, 40, 80):
        mc, ec = mass(rs, T, F(1), F(9, 8)); mw, ew = mass(rs, T, F(1), F(3, 2))
        lo = mc / (mw + ew); hi = (mc + ec) / mw
        L.append(f'P2 T = {T}: mu(C) in [{float(lo):.15f}, {float(hi):.15f}]  width {float(hi - lo):.2e}   (int_C h in [{float(mc):.15f}, {float(mc + ec):.15f}], int_[1,3/2) h in [{float(mw):.15f}, {float(mw + ew):.15f}])')
        J[f'P2_T{T}'] = {'lo': [lo.numerator, lo.denominator], 'hi': [hi.numerator, hi.denominator], 'lo_f': float(lo), 'hi_f': float(hi)}
    lo80, hi80 = F(*J['P2_T80']['lo']), F(*J['P2_T80']['hi'])
    mw, ew = mass(rs, 80, F(1), F(3, 2)); ma, ea = mass(rs, 80, F(0), F(3, 2)); rlo = mw / (ma + ea); rhi = (mw + ew) / ma
    L.append(f'P2 return rate (share of the h-mass on [1, 3/2)) in [{float(rlo):.15f}, {float(rhi):.15f}]')
    J['P2_rate'] = {'lo_f': float(rlo), 'hi_f': float(rhi)}
    # E2: orbits of the full map F(r) = (3/2)(r - [r >= 1]) on [0, 3/2), exact dyadic-free rationals; count returns (r >= 1) and corner hits
    rows = []
    for seed in range(8):
        rr = random.Random(5880 + seed); q = rr.choice([3 ** 40, 5 ** 30, 7 ** 25, 10 ** 30 + 7]); r = F(rr.randrange(q, 3 * q // 2), q)
        ret = hit = 0; disc = []
        for t in range(1, 20001):
            if r >= 1:
                ret += 1; hit += (r < F(9, 8)); r = F(3, 2) * (r - 1)
            else: r = F(3, 2) * r
            if t in (1000, 5000, 20000): disc.append((t, ret, hit))
        rows.append((seed, q, disc))
        f = disc[-1][2] / disc[-1][1]
        L.append(f'E2 orbit {seed} (denominator {q}): after 20000 steps {disc[-1][1]} returns, {disc[-1][2]} in C, frequency {f:.5f}, return rate {disc[-1][1] / 20000:.5f}; offsets from mu(C) at t = 1000/5000/20000: ' +
                 ' '.join(f'{(h / rt - float(lo80)):+.4f}' for _, rt, h in disc))
    J['E2'] = rows
    # the greedy orbit itself (the staircase's own orbit, which is periodic-free but special)
    ret = sum(gs[:81]); hit = sum(1 for t in range(81) if gs[t] and rs[t] < F(9, 8))
    L.append(f'E2 greedy orbit r_0 = 3/2, first 81 steps: {ret} returns, {hit} in C')
    open(out_txt, 'w').write('\n'.join(L) + '\n'); json.dump(J, open(out_json, 'w'), indent=1); print('\n'.join(L))
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
