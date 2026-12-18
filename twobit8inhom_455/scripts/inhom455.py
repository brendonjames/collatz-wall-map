"""Build 455 E2: inhomogeneous size clash for one-copy lifted twins at MOVING i (i and m both free).
A one-copy twin:  2^i (1 + 2^m) = 3^a1 (A + 3^y),  A = 1 + sum of the exact exponents,  y = r + L t (t >= 1)  =>  y >= r + L.
Put Y = a1 + y, A' = 3^a1 A, a = log2 3, b_m = log2(1 + 2^m).  Then  |Y a - i - b_m| = log2(1 + A'/3^Y) < 2 A' / 3^Y.
(1) Large m: b_m - m = log2(1 + 2^-m) < 2^-m/ln2, so |Y a - (i+m)| < 2A'/3^Y + 2^-m/ln2.  Best approximation: for q_k <= Y < q_(k+1),
    |Y a - x| > 1/(q_k + q_(k+1)).  The 3^-Y term is < 10^-10000 here, so 2^-m/ln2 > 1/(2(q_k+q_(k+1))): m < bitlen(q_k+q_(k+1)) + 2 =: MCAP.
(2) m <= MCAP, generic m: inhomogeneous reduction (elementary).  For a convergent p/q and 0 <= Y <= Ymax, integer x:
        q (Y a - x - b) = Y (q a - p) + (Y p - q x) - q b   =>   |Y a - x - b| >= (||q b|| - Ymax |q a - p|) / q = eps / q.
    With eps > 0, any solution has 3^Y < 2 A' q / eps, i.e. Y < Ybig(m), checked to sit below the lifted minimum.
(3) Exceptional m: 1 + 2^m a power of 3 (m = 1: 3, m = 3: 9; no others, since 1 + 2^m = 3^c forces (m, c) in {(1,1), (3,2)}).
    Then 2^i 3^c = A' + 3^Y with Y > c: need v3(A') = c, else impossible mod 3^(c+1).  If v3(A') = c it is the fixed-difference
    equation 2^i - 3^(Y-c) = A'/3^c, killed by the plain best-approximation clash as in twinclash424.
Window: Y < 10^DIG.  usage: inhom455.py DIG"""
import sys, json, math, time
sys.dont_write_bytecode = True
import mpmath as mp
DIG = int(sys.argv[1]) if len(sys.argv) > 1 else 300
mp.mp.dps = 3 * DIG + 120
YMAX = 10 ** DIG
FAMS = [  # name, a1, exact exponents (besides the leading 1), lifted residue r, state period L
    ('w8 65-family (twin of 2^23 + 2^29)', 0, [4, 5, 6, 15, 17, 18], 15, 31104),
    ('w10 (a1=0, i=23 class)', 0, [2, 6, 8, 10, 11, 12, 13, 15], 10, 124416),
    ('w10 (a1=1, i=24/25 classes)', 1, [2, 6, 8, 10, 11, 12, 13, 15], 10, 124416),
    ('w10 (a1=2, i=24/27 classes)', 2, [2, 6, 8, 10, 11, 12, 13, 15], 10, 124416)]
a = mp.log(3) / mp.log(2)
ps, qs = [], []; pm, qm, p, q = 0, 1, 1, 0; x = a
while q <= 10 ** (DIG + 40):
    ai = int(mp.floor(x)); pm, p = p, ai * p + pm; qm, q = q, ai * q + qm; ps.append(p); qs.append(q); x = 1 / (x - ai)
ok_br = all(((ps[k] - qs[k] * a) * (-1) ** (k + 1)) > 0 for k in range(len(ps) - 1))
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def homog_clash(D, Ylo):          # 2^i - 3^Z = D, Z in [Ylo, YMAX): True if impossible
    for k in range(len(qs) - 1):
        lo, hi = max(Ylo, qs[k]), min(qs[k + 1], YMAX)
        if hi <= lo: continue
        if not lo * 10986 > (3 * abs(D) * (qs[k] + qs[k + 1])).bit_length() * 6932 + 100000: return False
    return True
out = [f'DIG {DIG}: {len(qs)} convergents of log2 3, brackets certified {ok_br}']
res = []
kq = next(k for k in range(len(qs)) if qs[k] > 100 * YMAX)
for name, a1, ex, r, L in FAMS:
    t0 = time.time()
    A = 1 + sum(3 ** e for e in ex); Ap = 3 ** a1 * A; YMIN = a1 + r + L
    mcap = max((qs[k] + qs[k + 1]).bit_length() + 2 for k in range(len(qs) - 1) if min(qs[k + 1], YMAX) > max(YMIN, qs[k]))
    fails = []; worst = 0; exc = {}
    for m in range(1, mcap + 1):
        if m in (1, 3):
            c = 1 if m == 1 else 2
            if v3(Ap) != c: exc[m] = f'impossible mod 3^{c + 1} (v3(A\') = {v3(Ap)})'
            else: exc[m] = 'fixed-difference clash: ' + ('dead' if homog_clash(Ap // 3 ** c, YMIN - c) else 'FAILS')
            continue
        b = mp.log(1 + mp.mpf(2) ** m) / mp.log(2); ok = False
        for k in range(kq, len(qs) - 1):
            qb = qs[k] * b; eps = abs(qb - mp.nint(qb)) - YMAX * abs(qs[k] * a - ps[k])
            if eps > 0:
                yb = float((mp.log(2 * Ap) + mp.log(qs[k]) - mp.log(eps)) / mp.log(3)); worst = max(worst, yb); ok = True; break
        if not ok: fails.append(m)
    dead = not fails and worst < YMIN and all('impossible' in v or v.endswith('dead') for v in exc.values())
    s = (f'{name}: A\' = {Ap}, lifted Y >= {YMIN}; m <= {mcap} forced; exceptional m: {exc}; generic m failures {fails}; '
         f'reduction needs Y < {worst:.1f}  =>  {"NO TWIN for Y < 10^" + str(DIG) + " at any (i, m)" if dead else "NOT certified"}  [{time.time() - t0:.0f}s]')
    out.append(s); print(s, flush=True)
    res.append(dict(name=name, a1=a1, exact=ex, r=r, L=L, Ap=str(Ap), ymin=YMIN, mcap=mcap, exc=exc, fails=fails, worst=worst, dead=dead))
# ghost sanity: exact small-y search for the weight-8 equation
A8 = 1 + sum(3 ** e for e in FAMS[0][2]); sols = []
for yy in range(0, 201):
    R = A8 + 3 ** yy; v = (R & -R).bit_length() - 1; o = (R >> v) - 1
    if o > 0 and o & (o - 1) == 0: sols.append((v, o.bit_length() - 1, yy))
out.append(f'w8 65-family exact search y <= 200: (i, m, y) = {sols} (the ghost, with the doubled 15)')
open(f'/mnt/project-files/twobit8inhom_455/raw/E2_inhom_D{DIG}.txt', 'w').write('\n'.join(out) + '\n')
json.dump(dict(DIG=DIG, nconv=len(qs), brackets=ok_br, fams=res, small=sols), open(f'/mnt/project-files/twobit8inhom_455/raw/E2_inhom_D{DIG}.json', 'w'))
print(out[-1])
