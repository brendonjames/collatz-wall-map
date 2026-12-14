#!/usr/bin/env python3
"""lib393.py -- Build 393 shared tools (exact).
  * triadic / pentadic relays on Fractions (denominators 3^m or 5^m are units mod q, so residues mod q are well defined)
  * exact orbit of a real point with exact cell numbers n_t and sides, certified against a digit error
  * the kick k_t = (p z'_t + kick s_t)/q - z'_(t+1), z'_t = q n_t + c(s_t)
Built on Build 361's engine (lib361: SYSD, relay, Tube)."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts')
from fractions import Fraction as F
from lib361 import SYSD, relay, Tube

def vp(x, p):
    """p-adic valuation of a nonzero Fraction"""
    x = F(x); v = 0; a, b = x.numerator, x.denominator
    while a % p == 0: a //= p; v += 1
    while b % p == 0: b //= p; v -= 1
    return v

def resid(x, q):
    """x mod q for a Fraction whose denominator is a unit mod q"""
    x = F(x); return (x.numerator * pow(x.denominator, -1, q)) % q

def frac_relay(name, z, cap=10 ** 5):
    """relay of a Fraction z (denominator prime to q): list of (z_t, s_t) and the stopping z"""
    S = SYSD[name]; p, q, kick = S['p'], S['q'], S['kick']; out = []
    z = F(z)
    while len(out) < cap:
        r = resid(z, q)
        if r not in S['inv']: break
        s = S['inv'][r]; out.append((z, s)); z = (p * z + kick * s) / q
    return out, z

def exact_orbit(name, P, Q, T, err=F(0)):
    """xi = P/Q (+- err), x_0 = xi/q.  Returns lists n_t (exact int), s_t, frac_t (float) while the side is certified."""
    S = SYSD[name]; p, q = S['p'], S['q']; ga = S['ga']
    num, den = P, Q * q; e = F(err) / q
    ns, ss, fr = [], [], []
    lo_cut, hi_cut = F(ga, p), F(ga + 1, p)
    for t in range(T):
        n, rem = divmod(num, den); f = F(rem, den)
        if e > 0 and min(f, 1 - f, abs(f - lo_cut), abs(f - hi_cut)) <= e: break
        if lo_cut < f < hi_cut: break
        ns.append(n); ss.append(-1 if f <= lo_cut else 1); fr.append(float(f))
        num *= p; den *= q; e = e * p / q
    return ns, ss, fr

def kicks(name, ns, ss):
    S = SYSD[name]; p, q, kick, c = S['p'], S['q'], S['kick'], S['c']
    zp = [q * n + c[s] for n, s in zip(ns, ss)]
    ks = []
    for t in range(len(ns) - 1):
        a = p * zp[t] + kick * ss[t]; assert a % q == 0
        ks.append(a // q - zp[t + 1])
    return zp, ks

def defects_f(name, ss, fr, margin):
    """float D_t (Build 361 definition) for t < len - margin"""
    S = SYSD[name]; r, h, q = float(S['r']), float(S['h']), S['q']
    T = len(ss); tau = [0.0] * (T + 1)
    for t in range(T - 1, -1, -1): tau[t] = r * (ss[t] * h + tau[t + 1])
    return [q * fr[t] - S['c'][ss[t]] - tau[t] for t in range(max(0, T - margin))]
