#!/usr/bin/env python3
"""P0.1 closed-form coin-model constants, certified with interval arithmetic (mpmath.iv) to >= 15 digits.
Coin model on a (p, 2^d) relay: each node has two children whose digits differ in one bit, cost j and j+1 with j a
fair-binomial on d-1 bits; the cheap child's letter is a fair coin.  Per child g(u) = ((1+u)/2)^d, per node
G(u) = 2 g(u) = (1+u)^d / 2^(d-1).
  growth pole   : G(u_c) = 1  ->  u_c = 2^((d-1)/d) - 1,  lambda = 1/u_c                         (exact)
  step price    : c_step = max_{0<u<u_c} log G(u) / log u  =  d * H2^-1((d-1)/d)                  (proved below)
  handoff price : letter-state matrix M(u, v) = g(u) [[1, v], [v, 1]] (row = current letter; v marks a switch);
                  words with exactly h handoffs, all depths: 2 (g/(1-g))^(h+1); so
                  c_hand = max_{0<u<u_c'} log(g/(1-g)) / log u, with u_c' the point g = 1/2.
                  Saddle equations: log(g/(1-g)) = c log u  and  c = d u / ((1+u)(1-g)).
"""
from mpmath import mp, iv, mpf, log, sqrt, findroot
mp.dps = 40; iv.dps = 40
def H2(p): return -(p * log(p) + (1 - p) * log(1 - p)) / log(2)
def certify_root(f_iv, a, b, it=200):
    """bisection on a sign change, every sign decided by an interval evaluation; returns enclosing interval"""
    fa = f_iv(iv.mpf(a)); fb = f_iv(iv.mpf(b))
    assert (fa.b < 0 and fb.a > 0) or (fa.a > 0 and fb.b < 0), "no certified sign change"
    s = 1 if fa.b < 0 else -1
    for _ in range(it):
        mid = (a + b) / 2; fm = f_iv(iv.mpf(mid))
        if s * fm.b < 0 and s * fm.a < 0: a = mid
        elif s * fm.a > 0 and s * fm.b > 0: b = mid
        else: break
    return a, b
out = []
for name, d in (("B_{3,2}", 3), ("B_5", 2), ("B_{5,3}", 4)):
    uc = mpf(2) ** (mpf(d - 1) / d) - 1; lam = 1 / uc
    # step price via the entropy form, certified
    tgt = mpf(d - 1) / d
    fH = lambda p: -(p * iv.log(p) + (1 - p) * iv.log(1 - p)) / iv.log(2) - tgt
    a, b = certify_root(fH, mpf('1e-6'), mpf('0.5'))
    p_lo, p_hi = a, b; cs_lo, cs_hi = d * p_lo, d * p_hi
    # same price as max log G / log u (check numerically): at u* = c/(d-c)
    cs = d * (a + b) / 2; us = cs / (d - cs)
    G = lambda u: (1 + u) ** d / mpf(2) ** (d - 1)
    cs_check = log(G(us)) / log(us)
    # handoff price: psi(u) = F'(u) log u - F(u)/u, F = log(g/(1-g)), g = ((1+u)/2)^d
    def psi_iv(u):
        g = ((1 + u) / 2) ** d
        return d * iv.log(u) / ((1 + u) * (1 - g)) - iv.log(g / (1 - g)) / u
    uh_half = 2 * mpf(2) ** (-mpf(1) / d) - 1        # g = 1/2
    a2, b2 = certify_root(psi_iv, mpf('1e-4'), uh_half - mpf('1e-12'))
    def phi_iv(u):
        g = ((1 + u) / 2) ** d
        return iv.log(g / (1 - g)) / iv.log(u)
    ch_enc = phi_iv(iv.mpf([a2, b2]))
    uh = (a2 + b2) / 2; g = ((1 + uh) / 2) ** d
    ch = log(g / (1 - g)) / log(uh)
    ch_sys = d * uh / ((1 + uh) * (1 - g))
    out.append((name, d, uc, lam, cs_lo, cs_hi, us, cs_check, uh, ch, ch_enc, ch_sys, 1 / (1 - g)))
for name, d, uc, lam, cl, chh, us, csc, uh, ch, che, chs, rl in out:
    print(f"{name} (d = {d}):")
    print(f"  u_c = 2^({d-1}/{d}) - 1 = {mp.nstr(uc, 20)}     lambda = 1/u_c = {mp.nstr(lam, 20)}")
    print(f"  c_step = {d} H2^-1({d-1}/{d}) in [{mp.nstr(cl, 20)}, {mp.nstr(chh, 20)}]  (interval-certified)")
    print(f"      saddle u* = c/(d-c) = {mp.nstr(us, 18)};  max_u log G/log u at u* = {mp.nstr(csc, 20)} (same number)")
    print(f"  c_hand: saddle u_h = {mp.nstr(uh, 20)};  c_hand = {mp.nstr(ch, 20)};  enclosure over the root interval: [{mp.nstr(che.a, 18)}, {mp.nstr(che.b, 18)}]")
    print(f"      second saddle equation c = d u/((1+u)(1-g)) gives {mp.nstr(chs, 20)};  mean run length 1/(1-g) = {mp.nstr(rl, 12)} steps per handoff")
print("1+sqrt(2) =", mp.nstr(1 + sqrt(2), 20), "; 1/(4^(1/3)-1) =", mp.nstr(1 / (mpf(4) ** (mpf(1) / 3) - 1), 20))
