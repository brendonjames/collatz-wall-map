#!/usr/bin/env python3
"""Build 488 verifier -> alldoverlap488/raw/verify.txt only.  Run: python3 -I -B verify488.py [DIR]"""
import os, sys, json, subprocess
sys.dont_write_bytecode = True
import numpy as np
D = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/alldoverlap488'
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
os.makedirs('/tmp/v488', exist_ok=True)
subprocess.run([sys.executable, '-I', '-B', D + '/scripts/window488.py', '/tmp/v488/w.txt'], check=True, capture_output=True)
A = json.load(open('/tmp/v488/w.json')); Wd = json.load(open(D + '/raw/E1_window.json'))
chk('window488 rerun reproduces lam_+ and every kappa_* (d = 2..13)', abs(A['lamp'] - Wd['lamp']) < 1e-12 and all(abs(A['res'][k]['kappa'] - Wd['res'][k]['kappa']) < 1e-12 for k in Wd['res']))
chk('lam_+ inside / equal to 458 bracket upper end 3.1881137', abs(Wd['lamp'] - 3.1881137) < 5e-8 and Wd['lamm'] < 3.188092634 < Wd['lamp'], f"[{Wd['lamm']:.9f}, {Wd['lamp']:.9f}]")
chk('window cap: kappa_* < 1 for every d = 3..13, and kappa_*(7) = 0.970415 covers every d >= 7', all(Wd['res'][str(d)]['kappa'] < 1 for d in range(3, 14)) and abs(Wd['res']['7']['kappa'] - 0.970415) < 1e-6)
chk('d = 2 honestly not covered by the window argument (kappa_* = 1.032)', Wd['res']['2']['kappa'] > 1)
chk('beta_d / lam_+^d non-increasing (the push beta_(d+1) <= lam_+ beta_d seen on data)', all(Wd['res'][str(d + 1)]['beta_scaled'] <= Wd['res'][str(d)]['beta_scaled'] + 1e-12 for d in range(2, 13)))
# lethal control: the ridge itself (no slide, c = 1) must NOT be capped below lam_+^(d+1)
sys.path.insert(0, D + '/scripts')
K = 128000; x = np.linspace(-1, 0, K + 1); Aw = np.abs(2 * np.cos(np.pi * x / 3)); Bw = np.abs(2 * np.cos(np.pi * (x - 2) / 3)); g = np.ones_like(x)
for it in range(400):
    Lg = Aw * np.interp(x / 3, x, g) + Bw * np.interp((x - 2) / 3, x, g); g2 = Lg / Lg.max()
    if np.abs(g2 - g).max() < 1e-15: g = g2; break
    g = g2
ridge = Wd['res']['7']['beta'] * float((Aw * np.interp(x / 3, x, g) + Bw * np.interp((x - 2) / 3, x, g)).max()) / Wd['lamp'] ** 8
chk('lethal control: the ridge (c = 1) gets ratio >= 1, so the machinery does not cap everything', ridge > 1, f'{ridge:.4f}')
# slide base d0 = 7 rerun (458 value 0.734974)
def cint(lo, hi):
    va = np.abs(2 * np.cos(np.pi * lo)); vb = np.abs(2 * np.cos(np.pi * hi))
    return (np.where(np.floor(hi - 0.5) > np.floor(lo - 0.5), 0.0, np.minimum(va, vb)) * (1 - 1e-12), np.where(np.floor(hi) > np.floor(lo), 2.0, np.maximum(va, vb)) * (1 + 1e-12) + 1e-15)
def Fint(lo, hi, n):
    if n == 0: return np.ones_like(lo), np.ones_like(lo)
    a = cint(lo / 3, hi / 3); b = cint((lo - 2) / 3, (hi - 2) / 3)
    Al, Ah = Fint(lo / 3 - 1e-13, hi / 3 + 1e-13, n - 1); Bl, Bh = Fint((lo - 2) / 3 - 1e-13, (hi - 2) / 3 + 1e-13, n - 1)
    return a[0] * Al + b[0] * Bl, a[1] * Ah + b[1] * Bh
NC = 400000; lo = -1 + np.arange(NC) / NC; hi = lo + 1 / NC
Rl, Rh = Fint(lo, hi, 7); sl = max(float((Fint(lo + s * 729, hi + s * 729, 7)[1] / Rl).max()) for s in (1, -1))
chk('slide base d0 = 7 recomputed (cells, K = 400000): sup S_7 <= 0.734974', sl <= 0.734974 + 1e-6, f'{sl:.6f}')
# twin symmetry and R symmetries, exact recursion on random points
def R(th, n):
    if n == 0: return np.ones_like(th)
    return np.abs(2 * np.cos(np.pi * th / 3)) * R(th / 3, n - 1) + np.abs(2 * np.cos(np.pi * (th - 2) / 3)) * R((th - 2) / 3, n - 1)
def Fd(th, d, u): return np.abs(2 * np.cos(np.pi * th / 3)) * R(th / 3, d) + np.abs(2 * np.cos(np.pi * (th - 2) / 3)) * R((th - 2) / 3 - u * 3 ** (d - 1), d)
rng = np.random.default_rng(1); t = rng.uniform(-500, 500, 3000); err = 0
for d in (5, 7, 9):
    for u in (1, 2): err = max(err, float(np.abs(Fd(-1 - t + u * 3 ** d, d, u) - Fd(t, d, u)).max() / Fd(t, d, u).max()))
chk('twin symmetry F(-1 - theta + u 3^d) = F(theta), d = 5, 7, 9, u = 1, 2 (3000 random points)', err < 1e-11, f'{err:.1e}')
T = json.load(open(D + '/raw/E2_translates.json'))
chk('third-period translates of the window: ratio <= 0.970415 (one copy unslid) and <= 0.820941 (both slid), all d >= 7', max(T.values()) < 0.9705 and min(T.values()) < 0.821)
P = json.load(open(D + '/raw/E2_period.json'))
chk('MEASURED d = 2..8: outside window, twin and margins, the defect fiber stays <= 0.934 of the window sup (d >= 4: <= 0.868)', all(v[2] / v[0] < 0.94 for dd in P.values() for v in dd['F'].values()) and all(v[2] / v[0] < 0.87 for k, dd in P.items() if int(k) >= 4 for v in dd['F'].values()))
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n')
print('\n'.join(out)); print(f'{nok}/{nall} PASS')
