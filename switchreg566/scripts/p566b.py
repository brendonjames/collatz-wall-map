# Build 566 Stage B (MEASURED, double precision from the C engine): the column audit pushed from d = 28 to D, read from raw/colmix_D*.txt.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B switchreg566/scripts/p566b.py   -> raw/B.txt, raw/B.json
import os, json, glob, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
fn = sorted(glob.glob(os.path.join(RAW, 'colmix_D*.txt')), key=lambda p: int(p.split('_D')[1].split('.')[0]))[-1]
lines = open(fn).read().split('\n'); head = lines[0]; H = {}; HQ = {}; PS = {}; ZC = {}
for ln in lines[1:]:
    p = ln.split()
    if not p: continue
    if p[0] == 'H': H[(int(p[1]), int(p[2]))] = list(map(float, p[3:]))
    elif p[0] == 'HQ': HQ[int(p[1])] = list(map(float, p[2:]))
    elif p[0] == 'PS': PS[int(p[1])] = list(map(float, p[2:]))
    elif p[0] == 'ZC': ZC[int(p[1])] = float(p[2])
D = max(ZC); A = json.load(open(os.path.join(RAW, 'A.json')))
rec(f'B1 COLUMN AUDIT TO d = {D} (MEASURED). Engine: {head}')
def E(d, j):
    h = H[(d, j)]; s = sum(h); return 8*sum((v/s)**2 for v in h) - 1
# cross-check against 563's archived d <= 28 file
old = os.path.join(ROOT, 'bibase563', 'raw', 'colmix_D28.txt'); mx = 0.0
for ln in open(old).read().split('\n')[1:]:
    p = ln.split()
    if p and p[0] == 'H':
        a = list(map(float, p[3:])); b = H[(int(p[1]), int(p[2]))]; mx = max(mx, max(abs(u - v) / max(abs(u), 1e-300) for u, v in zip(a, b) if u or v) if any(a) else 0)
rec(f'   d <= 28 rows against bibase563/raw/colmix_D28.txt (2 threads there, 4 here): max relative difference {mx:.2e} (summation order only)')
OUT['crosscheck_rel'] = mx
rows = [8, 16, 20, 24, 28, 30, 31, 32, 33]
rows = [d for d in rows if d <= D]
rec('   E_j(d) = 8 sum_r P_j(r)^2 - 1 of the last step\'s borrow wave (0 = uniform, 7 = point mass):')
rec('   d   | j=1    j=2    j=3    j=4    j=5    j=6    middle   j=d-3  j=d-2  j=d-1')
tab = {}
for d in rows:
    m = d // 2; v = [E(d, j) for j in range(1, d)]; tab[d] = v
    rec(f'   {d:3d} | ' + ' '.join(f'{v[j-1]:.4f}' for j in range(1, 7)) + f'  {v[m-1]:.5f}  ' + ' '.join(f'{v[j-1]:.3f}' for j in (d - 3, d - 2, d - 1)))
OUT['E'] = {d: tab[d] for d in tab}
UE = {int(k): float(F(v)) for k, v in A['A3']['uniformE'].items()}
rec('   Low columns against the exact uniform-switch values of Stage A (E_j(uniform) = 3, 3, 3/2, 3/8, 3/32, 5/128):')
rec(f'     d = {D}: ' + ', '.join(f'j={j}: {tab[D][j-1]:.4f} vs {UE[j]:.4f}' for j in range(1, 7)))
# geometric decay of the middle columns in d
mids = [(d, E(d, d // 2)) for d in range(12, D + 1)]
xs = [d for d, _ in mids]; ys = [math.log(v) for _, v in mids]
n = len(xs); mx_ = sum(xs)/n; my = sum(ys)/n; sl = sum((a - mx_)*(b - my) for a, b in zip(xs, ys)) / sum((a - mx_)**2 for a in xs)
rec(f'   middle column E_(floor(d/2))(d), d = 12..{D}: ' + ', '.join(f'{d}: {v:.2e}' for d, v in mids))
rec(f'   least-squares decay: E_mid(d) ~ C * {math.exp(sl):.4f}^d, i.e. a factor {math.exp(-sl):.3f} per added depth ({-sl/math.log(2):.3f} bits per step)')
OUT['mid_rate'] = math.exp(sl)
# profile in j at the deepest d
v = tab[D]; jj = list(range(3, D - 3)); ys = [math.log(v[j-1]) for j in jj]; n = len(jj); mx_ = sum(jj)/n; my = sum(ys)/n
slj = sum((a - mx_)*(b - my) for a, b in zip(jj, ys)) / sum((a - mx_)**2 for a in jj)
best = min(range(1, D), key=lambda j: v[j-1])
rec(f'   profile in column height at d = {D}: E_j falls from j = 3 to its minimum {v[best-1]:.2e} at j = {best}, then climbs back toward the top digit;')
rec(f'   a single least-squares slope over j = 3..{D-4} gives {math.exp(slj):.4f} per column. Lower half j = 3..{D//2}: ' + ', '.join(f'{v[j-1]:.2e}' for j in range(3, D//2 + 1)))
lo = list(range(3, 10)); ys = [math.log(v[j-1]) for j in lo]; n = len(lo); mx_ = sum(lo)/n; my = sum(ys)/n
sl3 = sum((a - mx_)*(b - my) for a, b in zip(lo, ys)) / sum((a - mx_)**2 for a in lo)
rec(f'   over the switch-register zone j = 3..9 the slope is {math.exp(sl3):.4f} per column (the exact uniform law gives 1/4 for j = 2..5)')
OUT['profile'] = dict(D=D, minj=best, minE=v[best-1], slope_all=math.exp(slj), slope_low=math.exp(sl3))
# top digit and shells
rec('   top-digit law max_q |P_d(q) - 1/8|: ' + ', '.join(f'd={d}: {max(abs(q/sum(HQ[d]) - 0.125) for q in HQ[d]):.4f}' for d in rows))
rec('   shell ratio pi_d(F_r) 4^r, r = 1..8:')
for d in rows:
    rec(f'     d = {d}: ' + ' '.join(f'{PS[d][r-1]/ZC[d]*4**r:.3f}' for r in range(1, 9)))
OUT['shell'] = {d: [PS[d][r-1]/ZC[d]*4**r for r in range(1, 9)] for d in rows}
OUT['topdev'] = {d: max(abs(q/sum(HQ[d]) - 0.125) for q in HQ[d]) for d in rows}
# corner self-collision c_d (Build 567) against the middle-column energy: E_mid ~ 7 c_d if the heavy corners' borrows land independently
x = F(16, 49); popc = lambda n: bin(n).count('1')
def cdl(D):
    out = {}
    def go(s, Bv, w, had, S):
        if s == D: return
        for e in (0, 1):
            Q = (-Bv - e) % 8; Bn = (9*Bv + e + 9**s * Q)//8; wn = w + Q * 8**(s - 1); nh = had or e
            d = s + 1
            if nh:
                Sx = popc(wn - 2); a = out.setdefault(d, [F(0), F(0)]); a[0] += x**Sx; a[1] += x**(2*Sx)
            go(d, Bn, wn, nh, S)
    go(1, 0, 0, False, 0)
    return {d: (v[1] + x**(2*(3*d - 4))) / (v[0] + x**(3*d - 4))**2 for d, v in out.items()}
cd = cdl(21)
rec('   corner self-collision c_d (exact, Build 567\'s floor quantity) against the middle-column energy: if the heavy corners land their borrow')
rec('   values independently, E_mid ~ 7 c_d (MEASURED comparison):')
rec('     ' + '  '.join(f'd={d}: 7c={7*float(cd[d]):.4f} E_mid={E(d, d // 2):.4f}' for d in range(12, 21, 2)))
OUT['cd'] = {d: str(v) for d, v in cd.items()}
json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n')
