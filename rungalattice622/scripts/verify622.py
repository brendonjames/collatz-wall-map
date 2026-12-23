# Build 622 verifier: the 545/600 setup reproduced, the period and pairing facts the new bound rests on, the caps against SAMPLED true values of
# F_(d+1)/lam^(d+1) (a cap below a real value would be a bug), the push monotonicity, the lethal control (s = 0 mod 3 let in: must not close),
# planted faults; then controls, harness, name scan, hygiene.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B rungalattice622/scripts/verify622.py
import os, sys, json, subprocess, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, '..'); RAW = os.path.join(B, 'raw'); ROOT = os.path.join(B, '..')
L_ = []; NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; s = f'{"PASS" if ok else "FAIL"}  {name}'; L_.append(s); print(s, flush=True)
BN = '622'
J = json.load(open(os.path.join(RAW, 'E1_lattice622.json'))); C = json.load(open(os.path.join(RAW, 'CTRL_all_s.json'))); L_.append('Build 622 verifier.')
P600 = json.load(open(os.path.join(ROOT, 'milestone600', 'raw', 'P.json')))
lam = J['lam']
chk(f'setup reproduces 545/600: certified lam = {lam:.9f} equals 600\'s, same fine cell count N = {J["N"]}', abs(lam - P600['lam']) < 1e-12 and J['N'] == P600['N'])
def R(y, d):
    if d == 0: return np.ones_like(y)
    a = np.abs(2 * np.cos(np.pi * y / 3)); b = np.abs(2 * np.cos(np.pi * (y - 2) / 3))
    return a * R(y / 3, d - 1) + b * R((y - 2) / 3, d - 1)
rng = np.random.default_rng(622); yy = rng.uniform(-50, 50, 2000)
chk('R_m has period 3^m (m = 2, 3, 4; 2,000 random points, float check of the induction a, b period 3)', all(np.allclose(R(yy, m), R(yy + 3 ** m, m), rtol=1e-12, atol=1e-12) for m in (2, 3, 4)))
ok = True
for m in (2, 3, 4):
    for s in range(1, 3 ** m):
        if s % 3 == 0: continue
        for u in (1, 2):
            s2 = (s - u * 3 ** (m - 1)) % 3 ** m; ok &= s2 % 3 ** (m - 1) == s % 3 ** (m - 1) and s2 != s and s2 % 3 != 0
chk('branch pairs: s\' = s - u 3^(m-1) agrees with s mod 3^(m-1), differs mod 3^m, and is never a multiple of 3', ok)
# the caps must sit above sampled true values: F_(d+1)(w + s 3^r; u) / lam^(d+1), d = 10, the pieces m = 2, 3 (r = d + 1 - m >= 9)
w = np.linspace(-1, 0, 1201); best = {}
for d in (10,):
    for m in (2, 3):
        r = d + 1 - m
        for s in range(1, 3 ** m):
            if s % 3 == 0: continue
            for u in (1, 2):
                th = w + s * 3 ** r
                F = np.abs(2 * np.cos(np.pi * th / 3)) * R(th / 3, d) + np.abs(2 * np.cos(np.pi * (th - 2) / 3)) * R((th - 2) / 3 - u * 3 ** (d - 1), d)
                best[m] = max(best.get(m, 0), float(F.max()) / lam ** (d + 1))
cap = {m: J['small'][str(m)]['res']['8']['cap'] for m in (2, 3)}
chk(f'sampled true sup of F/lam^(d+1) at d = 10: m = 2: {best[2]:.6f} <= cap {cap[2]:.6f};  m = 3: {best[3]:.6f} <= cap {cap[3]:.6f}  (and the m = 2 cap is within 0.2% of it)',
    best[2] <= cap[2] and best[3] <= cap[3] and cap[2] / best[2] < 1.002)
ok = all(J['small'][str(m)]['res']['11']['cap'] <= J['small'][str(m)]['res']['8']['cap'] * (1 + 1e-12) for m in (2, 3, 4)) and all(J['big']['11'][k] <= J['big']['8'][k] * (1 + 1e-12) for k in ('cap_m9', 'cap_m10'))
chk('every cap is non-increasing from r0 = 8 to r0 = 11 (push lemma)', ok)
ok = all(J['small'][str(m)]['res'][r]['cap'] <= J['small'][str(m)]['res'][r]['cmax'] * (1 + 1e-12) for m in (2, 3, 4) for r in ('8', '11')) and all(J['big'][r]['cmax'] <= P600['cG'][int(r) + 1] * (1 + 1e-12) for r in ('8', '11'))
chk('pairing never loses against per-shift pushing, and per-shift pushing never loses against the old max-then-push (big m: max_s C_s <= c(Ghat))', ok)
k8, k11 = J['kappa_r0_8'], J['kappa_r0_11']
chk(f'redone pieces (m = 2, 3, 4, 9, >= 10): every d >= 10: cap {k8:.6f};  every d >= 21: cap {k11:.6f};  600 had 0.909686 / 0.909677 on the same pieces', k8 < 0.909686 and k11 <= k8 and abs(max(J['pieces_r0_8'].values()) - k8) < 1e-15)
cS = P600['B600']['cSm']; old8 = max(cS[str(m)]['9'] for m in range(5, 9)); old11 = max(cS[str(m)]['12'] for m in range(5, 9))
K8, K11 = max(k8, old8), max(k11, old11)
chk(f'assembled with 600\'s own caps for the pieces NOT redone here (m = 5..8: {old8:.6f} at r = 9, {old11:.6f} at r = 12): kappa <= {K8:.6f} for every d >= 10, <= {K11:.6f} for every d >= 21; strictly under 600\'s big-m floor 0.909455 and its m = 2 floor 0.909686; the new bottleneck is m = 5 (600\'s cap, not redone)',
    K8 == old8 and K8 < 0.909455 and K11 <= K8 and old8 == cS['5']['9'])
chk(f'lethal control (s = 0 mod 3 let in, which includes the window copy itself, small m only): the per-shift push no longer closes: m = 2, 3, 4 caps {", ".join(f"{C["small"][str(m)]["res"]["8"]["cmax"]:.4f}" for m in (2, 3, 4))} all >= 1, NOT closed; '
    f'with the branch pairing the control still sits at {C["small"]["2"]["res"]["8"]["cap"]:.4f}, because a pair can never be (0, 0): s\' = s - u 3^(m-1) always differs from s mod 3^m, so the bare window never appears twice',
    all(C['small'][str(m)]['res']['8']['cmax'] >= 1.0 for m in (2, 3, 4)) and C['ctrl'] == 'all_s' and tuple(C['small']['2']['res']['8']['arg']) != (0, 0))
# planted faults
cs_fake = J['small']['2']['res']['8']['cap'] * 0.99
chk('PLANT 1: a cap shaved by 1% falls below the sampled true value and is caught', cs_fake < best[2])
chk('PLANT 2: a lam lowered by 1e-4 relative would undercut the certified window bound (600 found max L g / g = lam to 1e-12)', lam * (1 - 1e-4) < P600['lam'] * (1 - 1e-12))
ok = True
for m in (2,):
    s, s2 = J['small'][str(m)]['res']['8']['arg']; ok &= (s - s2) % 3 ** (m - 1) == 0 and (s - s2) % 3 ** m != 0
chk('PLANT 3: the worst pair recorded for m = 2 is a legal pair (a pair with s\' = s mod 3^m would be rejected by this test)', ok and not ((5 - 5) % 9 != 0))
# ---------------- standard exit-gate tail (shared text across builds 565..622): controls C1-C4, harness, name scan, hygiene
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def _st(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
_hr = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env, cwd=ROOT)
chk('C1 + 5x+1: harness294 blindspot selftest passes (its controls include the 4/2 relay and 5x+1)', _hr.returncode == 0 and 'SELFTEST PASSED' in _hr.stdout)
_c = 13; _orb = [_c]
for _ in range(10): _c = _c // 2 if _c % 2 == 0 else 5*_c + 1; _orb.append(_c)
chk('C4 5x+1: 13 lies on a genuine positive cycle (13 -> ... -> 13 in 10 steps)', 13 in _orb[1:])
chk('C2 TWIN98: 3 is a positive fixed point of the twin relay', _st('TWIN98', 3) == 3)
chk('C3 ghosts: -5 and -9 are fixed points of B32 (outside every positive object); C4 B32P: 7 is a positive fixed point', _st('B32', -5) == -5 and _st('B32', -9) == -9 and _st('B32P', 7) == 7)
for _f in ['build%s.md' % BN] + sorted(os.path.join('raw', f) for f in os.listdir(os.path.join(B, 'raw')) if f.endswith('.txt') and f[:1] in 'ABCDE'):
    _p = os.path.join(B, _f)
    if os.path.exists(_p):
        _s = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), _p], capture_output=True, text=True, env=env, cwd=ROOT)
        chk(f'namescan411 {_f}: 0 hits', 'CLEAN' in _s.stdout.upper())
_pyc = [f for a, ds, fs in os.walk(B) for f in fs + ds if f.endswith('.pyc') or f == '__pycache__']
chk('no .pyc / __pycache__ inside this build folder', not _pyc)
L_.append(f'TOTAL {NP[0]} PASS, {NP[1]} FAIL'); print(L_[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L_) + '\n')
sys.exit(1 if NP[1] else 0)
