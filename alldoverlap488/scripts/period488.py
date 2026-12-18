#!/usr/bin/env python3
"""period488.py -- Piece 2 evidence: where does the sup over a whole period live?
For d = 2..8, sample R_d and the defect fiber F_(d+1)(.; u) (u = 1, 2) over a full period at step 1/64, and compare the sup
outside the window [-1,0] (mod the period, with its mirror [0,1] via theta -> -1-theta... reported separately) to the window sup.
Also checks the two symmetries used in the md: R_d(-1-theta) = R_d(theta) and 3^d-periodicity.  MEASURED.
usage: period488.py OUT"""
import sys, json
sys.dont_write_bytecode = True
import numpy as np
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def R(th, n):
    if n == 0: return np.ones_like(th)
    return np.abs(2 * np.cos(np.pi * th / 3)) * R(th / 3, n - 1) + np.abs(2 * np.cos(np.pi * (th - 2) / 3)) * R((th - 2) / 3, n - 1)
def Fd(th, d, u):
    return np.abs(2 * np.cos(np.pi * th / 3)) * R(th / 3, d) + np.abs(2 * np.cos(np.pi * (th - 2) / 3)) * R((th - 2) / 3 - u * 3 ** (d - 1), d)
rng = np.random.default_rng(488); res = {}
for d in range(2, 9):
    t = rng.uniform(-3 ** d, 3 ** d, 2000)
    sym = np.abs(R(-1 - t, d) - R(t, d)).max() / R(t, d).max(); per = np.abs(R(t + 3 ** d, d) - R(t, d)).max() / R(t, d).max()
    P = 3 ** (d + 1); th = np.arange(-P / 2, P / 2, 1 / 64)
    win = (th >= -1) & (th <= 0)
    Rv = R(th, d); RW = Rv[win].max(); one = (th >= -3 ** d / 2) & (th < 3 ** d / 2); RO = Rv[one & ((th < -1.25) | (th > 0.25))].max()
    out = {}
    for u in (1, 2):
        Fv = Fd(th, d, u); FW = Fv[win].max()
        tw = -1 - th + u * 3 ** d; tw = (tw + P / 2) % P - P / 2                 # twin point, reduced to the sampled period
        twin_err = float(np.abs(Fd(tw[::97], d, u) - Fv[::97]).max() / FW)
        c0 = (th >= -1.25) & (th <= 0.25); ctw = np.abs(th - (((-0.5 + u * 3 ** d) + P / 2) % P - P / 2)) <= 0.75
        away = ~c0 & ~ctw
        out[u] = (float(FW), float(Fv[~win].max()), float(Fv[away].max()), float(th[away][np.argmax(Fv[away])]), twin_err)
    res[d] = dict(sym=float(sym), per=float(per), RW=float(RW), RO=float(RO), F=out)
    w(f'd = {d}: symmetry err {sym:.1e}, period err {per:.1e} | R_d: window sup {RW:.5g}, sup away from window (>1/4 off) / window = {RO / RW:.4f}'
      + ''.join(f' | defect u={u}: window {v[0]:.6g}, twin err {v[4]:.1e}, sup off window+twin (0.25/0.75 margins) / window = {v[2] / v[0]:.4f} at {v[3]:+.3f}' for u, v in out.items()))
json.dump(res, open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
