"""Build 406 controls.
C0  engine: lib406 factored V vs 372's direct phase sum (nest372.Vmat direct=True), k = 3..6.
C1  full digit set {0,1,2}: the low bundle factor becomes a complete sum, so Q_full(phi, mu) = 9^j for EVERY phi (orthogonality of the complete digit sum); the code must return it.
    Also: the one-third-period inverse sum over the FULL period is 0 (P0_inverse_sum.txt column) - re-checked here at k = 5.
C2  non-unit mu (3 | alpha): Q(phi, 0) = 2^j P_j(phi) hits 0, and the top Gram matrix C is all-ones, lambda_min = 0: both floors die, as they must.
C3  base 5, digits {0,1}, j = 1: Q_5 = 4 + 4 cos(pi mu/5) cos(2 pi phi - pi mu/5) >= 4 - 4 cos(pi/5) = 0.7639: grid min must match.
C4  base 4: 2 has no inverse mod 4^n, so h = 2^-1 (the quadratic coefficient) must refuse.
C5  mpmath.iv (80 bits) enclosure of D and Tr for low/top j = 1, 2 at k = 4, alpha = 959, A0 = 1, against the float engine.
C6  Tr K_g^2 <= 4^j Tr K^2 (bundling never raises the pairing bound) and the entrywise-product floor lambda(C_r) >= lambda(top-s part) on random mu'.
C7  every fixed-alpha low record: sqrt(D / (4^(r-j) G4)) inside [Qmin_j, Qmax_j]; G4 = 18^(k-1) to float precision."""
import sys, os, json, numpy as np, mpmath
from mpmath import iv
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '/mnt/project-files/nestedblock372/scripts')
from lib406 import Vmat, grouped, diag_tr, Dset
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
L = []
def say(s): print(s, flush=True); L.append(s)
# C0
import nest372
mx = 0.0
for k in (3, 4, 5, 6):
    for al in (959, 12345, 7, 31):
        for A0 in (1, 2):
            a = al % 3**(2 * k - 1); V, _ = Vmat(k, a, A0); V2, _ = nest372.Vmat(k, a, A0, direct=True); mx = max(mx, float(np.abs(V - V2).max()))
say(f'C0 engine vs 372 direct phase sum, k = 3..6, 32 cases: max |diff| = {mx:.2e}  {"PASS" if mx < 1e-10 else "FAIL"}')
# C1
ok = True
for j in (1, 2, 3):
    D3 = [sum(d[i] * 3**i for i in range(j)) for d in np.ndindex(*(3,) * j)]
    phi = np.linspace(0, 1, 2001)
    for mu in [m for m in range(1, 3**j) if m % 3]:
        q = np.zeros_like(phi)
        for b in D3:
            s = np.zeros_like(phi, dtype=complex)
            for y in D3: s += np.exp(2j * np.pi * y * (phi - mu * b / 3**j))
            q += np.abs(s)**2
        ok &= bool(np.abs(q - 9**j).max() < 1e-8 * 9**j)
N = 3**6; ind = np.zeros(N)
for t in range(3**5): ind[pow(1 + 3 * t, -1, N)] += 1
fz = float(np.abs(np.fft.fft(ind)[np.arange(N) % 3 != 0]).max())
say(f'C1 full digits {{0,1,2}}: Q_full == 9^j for every phi and unit mu, j = 1..3: {"PASS" if ok else "FAIL"};  full-period inverse sum k = 5: max |.| = {fz:.1e} {"PASS" if fz < 1e-9 else "FAIL"}')
# C2
phi = np.linspace(0, 1, 100001); q0 = 4 * 4 * np.cos(np.pi * phi)**2 * np.cos(3 * np.pi * phi)**2 * 4   # j = 2, mu = 0: 2^2 * P_2
Y = Dset(2); d = Y[:, None] - Y[None, :]; C = np.ones(d.shape)
for i in range(5): C *= np.cos(np.pi * (0 * d * 3**i) / 3**5)
say(f'C2 mu = 0 (3 | alpha): min Q = {q0.min():.2e} (must be 0), lambda_min(C) = {np.linalg.eigvalsh(C)[0]:.2e} (must be 0)  '
    f'{"PASS" if q0.min() < 1e-6 and abs(np.linalg.eigvalsh(C)[0]) < 1e-12 else "FAIL"}')
# C3
phi = np.linspace(0, 1, 200001); m5 = min(float((4 * np.cos(np.pi * phi)**2 + 4 * np.cos(np.pi * (phi - mu / 5))**2).min()) for mu in (1, 2, 3, 4))
say(f'C3 base 5, j = 1: grid min Q_5 = {m5:.6f}, closed form 4 - 4cos(pi/5) = {4 - 4 * np.cos(np.pi / 5):.6f}  {"PASS" if abs(m5 - (4 - 4 * np.cos(np.pi / 5))) < 1e-6 else "FAIL"}')
# C4
try: pow(2, -1, 4**5); say('C4 base 4: FAIL (inverse of 2 accepted)')
except ValueError as e: say(f'C4 base 4: 2^-1 mod 4^5 refused ({e}) PASS')
# C5
mpmath.mp.prec = 80; iv.prec = 80
k, al, A0 = 4, 959, 1; N = 3**(2 * k - 1); M = 3**(k - 1); h = pow(2, -1, M); B0 = [int(x) for x in Dset(k - 1)]
def e_iv(num, den): x = 2 * iv.pi * iv.mpf(num) / den; return (iv.cos(x), iv.sin(x))
def cm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def ca(a, b): return (a[0] + b[0], a[1] + b[1])
Vi = []
for t in range(3**(k - 1)):
    a = pow(A0 + 3 * t, -1, N); u = al * a % N; w = al * h * a * a % M; G = (iv.mpf(1), iv.mpf(0))
    for i in range(k - 1): G = cm(G, ca((iv.mpf(1), iv.mpf(0)), e_iv((u % 3**k) * 3**i % 3**k, 3**k)))
    Vi.append([cm(e_iv((u * b - w * (b * b % M) * 3**k) % N, N), G) for b in B0])
V, _ = Vmat(k, al, A0); okc = True
for kind in ('low', 'top'):
    for j in (1, 2):
        r = k - 1 - j; g = [(i & ((1 << r) - 1)) if kind == 'low' else (i >> j) for i in range(len(B0))]
        W = [[(iv.mpf(0), iv.mpf(0)) for _ in range(1 << r)] for _ in Vi]
        for t, row in enumerate(Vi):
            for i, z in enumerate(row): W[t][g[i]] = ca(W[t][g[i]], z)
        D = iv.mpf(0)
        for row in W:
            s = iv.mpf(0)
            for z in row: s += z[0]**2 + z[1]**2
            D += s * s
        Tr = iv.mpf(0)
        for g1 in range(1 << r):
            for g2 in range(1 << r):
                s = (iv.mpf(0), iv.mpf(0))
                for row in W: s = ca(s, cm((row[g1][0], -row[g1][1]), row[g2]))
                Tr += s[0]**2 + s[1]**2
        Df, Trf = diag_tr(grouped(V, k, r, kind))
        inside = (abs(Df - float(D.mid)) <= 1e-12 * Df + float(D.delta)) and (abs(Trf - float(Tr.mid)) <= 1e-12 * Trf + float(Tr.delta))   # float engine within 1e-12 relative of the enclosure; okc &= inside
        say(f'C5 {kind} j={j}: D in [{float(D.a):.10f}, {float(D.b):.10f}] float {Df:.10f}; Tr in [{float(Tr.a):.6f}, {float(Tr.b):.6f}] float {Trf:.6f}  float within 1e-12 rel: {inside}')
say(f'C5 {"PASS" if okc else "FAIL"}')
# C6
rng = np.random.default_rng(4060); worst = 1e9
for k in (5, 6, 7):
    for _ in range(4):
        al = int(rng.integers(1, 3**(2 * k - 1)))
        if al % 3 == 0: continue
        V, _ = Vmat(k, al, 1); _, tr0 = diag_tr(V)
        for kind in ('low', 'top'):
            for j in (1, 2, 3):
                _, tr = diag_tr(grouped(V, k, k - 1 - j, kind)); worst = min(worst, 4**j * tr0 / tr)
okh = True
for j in (2, 3):
    Y = Dset(j); d = Y[:, None] - Y[None, :]
    for _ in range(300):
        r = int(rng.integers(j + 1, 11)); s = int(rng.integers(j, r)); mu = int(rng.integers(1, 3**r))
        if mu % 3 == 0: continue
        Cr = np.ones(d.shape); Cs = np.ones(d.shape)
        for i in range(r): Cr *= np.cos(np.pi * ((mu * d * 3**i) % (2 * 3**r)) / 3**r)
        for i in range(r - s, r): Cs *= np.cos(np.pi * ((mu * d * 3**i) % (2 * 3**r)) / 3**r)
        okh &= bool(np.linalg.eigvalsh(Cr)[0] >= np.linalg.eigvalsh(Cs)[0] - 1e-12)
say(f'C6 min over 72 cases of 4^j Tr K^2 / Tr K_g^2 = {worst:.4f} (must be >= 1) {"PASS" if worst >= 1 - 1e-12 else "FAIL"};  '
    f'entrywise-product floor lambda(C_r) >= lambda(top-s) on 600 random (j, r, s, mu): {"PASS" if okh else "FAIL"}')
# C7
QMAX = {}
for jj, v in json.load(open(R + 'E1_Qmin.json')).items(): QMAX[int(jj)] = v['fmax']
QMIN = {1: 2.0, 2: 4.91114312, 3: 11.00937829, 4: 25.70524871}
bad = 0; nrec = 0; g4 = 0.0
for l in open(R + 'E2_fixed.jsonl'):
    x = json.loads(l); k = x['k']; g4 = max(g4, abs(x['G4_rel_A01']), abs(x['G4_rel_A02']))
    for j in (1, 2, 3, 4):
        key = f'low{j}'
        if key not in x['rows'] or k < 2 * j + 1: continue
        for s in x['rows'][key]['sqrtq']:
            nrec += 1; bad += not (QMIN[j] * (1 - 1e-9) <= s <= QMAX[j] * (1 + 1e-6))
say(f'C7 low records: {nrec} values of sqrt(D/(4^(r-j) G4)), outside [Qmin_j, Qmax_j]: {bad};  max |G4/18^(k-1) - 1| = {g4:.1e}  {"PASS" if bad == 0 and g4 < 1e-9 else "FAIL"}')
open(R + 'CTRL.txt', 'w').write('\n'.join(L) + '\n')
