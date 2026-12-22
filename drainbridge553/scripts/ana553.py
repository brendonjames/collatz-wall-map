# Build 553 analysis. Reads the tree553 engine output (binary counts in /tmp/s553 or as given) and writes raw/.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/ana553.py BINDIR
# Everything below is exact: integer counts, integer polynomials in x, Fractions at x = 1/4, 16/49, 4/7.
import os, sys, json, math, re, gzip, struct, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
BIN = sys.argv[1] if len(sys.argv) > 1 else '/tmp/s553'
DMAX, RC, SM = 36, 64, 112
MACH = {'B32': ('D_B32', 36, 9), 'B32P': ('D_B32P', 36, 9), 'TWIN98': ('D_TWIN98', 32, 9), 'B52': ('D_B52', 21, 25)}
XS = {'1/4': Fraction(1, 4), '16/49': Fraction(16, 49), '4/7': Fraction(4, 7)}
T = []; OUT = {}
def rec(s): T.append(s); print(s, flush=True)
def load(stem):
    raw = open(os.path.join(BIN, stem + '.bin'), 'rb').read(); n = (DMAX + 1) * (RC + 1) * SM
    a = struct.unpack(f'<{2*n}Q', raw); cnt = a[:n]; inj = a[n:]
    def C(arr):
        return [[list(arr[(d*(RC + 1) + r)*SM:(d*(RC + 1) + r + 1)*SM]) for r in range(RC + 1)] for d in range(DMAX + 1)]
    txt = open(os.path.join(BIN, stem + '.txt')).read()
    maxz = {int(m.group(1)): (int(m.group(2), 16) << 64) | int(m.group(3), 16) for m in re.finditer(r'MAXZ (\d+) (\w+) (\w+)', txt)}
    minz = {(int(m.group(1)), int(m.group(2))): (int(m.group(3), 16) << 64) | int(m.group(4), 16) for m in re.finditer(r'MINZ (\d+) (\d+) (\w+) (\w+)', txt)}
    ov = int(re.search(r'OVERFLOW (\d+)', txt).group(1)); head = txt.splitlines()[0]
    return C(cnt), C(inj), maxz, minz, ov, head
def poly_eval(p, x): return sum(c * x**S for S, c in enumerate(p) if c)
def padd(a, b): return [x + y for x, y in zip(a, b)]
ZERO = [0]*SM
# ---------------------------------------------------------------- the ladder m_R (read-only), plus small R by exact class lifting
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def fr(y, cap=200):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
def small_ladder(Rmax):
    m = {}; S = [3]; mod = 4      # classes mod 2^(3k-1) with free run >= k; k = 1: {3 mod 4}
    m[1] = 3
    for k in range(1, Rmax):
        nm = mod * 8; NS = []
        for c in S:
            for j in range(8):
                y = c + j*mod
                if fr(y, k + 2) >= k + 1: NS.append(y)
        S = NS; mod = nm; m[k + 1] = min(y for y in S if y > 0)
    return m, {k: None for k in m}
lad = {}
for fn in ('cubemitm508/raw/P0_ladder_B32.txt', 'cubemitm508/raw/E1_ladder_B32.txt', 'hullseries511/raw/E1_ladder_K61_62.txt'):
    for ln in open(os.path.join(ROOT, fn)):
        mm = re.match(r'K (\d+) m_K (\d+)', ln)
        if mm: lad[int(mm.group(1))] = int(mm.group(2))
for ln in open(os.path.join(ROOT, 'calendarzero544/raw/E2_ladder_fixed.txt')):
    for K, v in json.loads(ln)['ladder'].items(): lad[int(K)] = int(v['m'])
sm, _ = small_ladder(20)
agree20 = sm[20] == lad[20]
for k, v in sm.items():
    if k < 20: lad[k] = v
M73_LOG2 = 148     # 544: m_73 > 2^148 (every y < 2^148 coasts at most 72 free steps)
ladok = all(fr(lad[k], 400) >= k for k in lad) and all(lad[k] <= lad[k + 1] for k in range(1, 72))
rec(f'P0 ladder: m_R exact for R = 1..72 (R <= 19 by exact class lifting here, R = 20 agrees with 508: {agree20}; 20..72 read-only from 508/511/544); each m_R free-runs >= R and m_R is nondecreasing: {ladok}; m_73 > 2^148 (544)')
def mR_lower_log2(R): return math.log2(lad[R]) if R <= 72 else M73_LOG2
def Rwall(Y):   # least R with m_R > Y (certified; None if beyond what the ladder certifies)
    for R in range(1, 73):
        if lad[R] > Y: return R
    return 73 if Y < 2**M73_LOG2 else None
# ---------------------------------------------------------------- P0: height ceiling
def Yrec(e, P, plus):
    Y = 0
    for k in range(1, e + 1): Y = (P*(Y + 7*P**(k - 1)) + plus)//8
    return Y
PLUS = {'B32': 9, 'B32P': 5, 'B52': 5, 'TWIN98': 4}
data = {}
for name, (stem, D, P) in MACH.items():
    cnt, inj, maxz, minz, ov, head = load(stem); data[name] = (cnt, inj, maxz, minz, D, P)
    ok = all(maxz[e] <= Yrec(e, P, PLUS[name]) for e in range(D + 1))
    closed = all(Yrec(e, 9, 9) <= 9**e + 8*Fraction(9, 8)**e - 9 for e in range(D + 1)) if P == 9 else True
    rec(f'P0 {name}: engine "{head}", overflow flag {ov}; exhaustive max image <= extremal-branch recurrence at every depth 0..{D}: {ok}' + (f'; recurrence <= 9^e + 8(9/8)^e - 9 <= 2 9^e: {closed}' if name == 'B32' else ''))
    OUT.setdefault('P0', {})[name] = dict(overflow=ov, ceiling_ok=ok, closed_ok=closed,
        maxz_over_9e=[round(maxz[e] / P**e, 6) for e in range(1, D + 1)], tight=[maxz[e] == Yrec(e, P, PLUS[name]) for e in range(D + 1)])
B = data['B32']
rec('P0 B32 max image / 9^e at e = 1, 5, 10, 20, 30, 36: ' + ', '.join(f'{B[2][e]/9**e:.6f}' for e in (1, 5, 10, 20, 30, 36)) + f'; equals the recurrence at {sum(OUT["P0"]["B32"]["tight"])}/37 depths')
# ---------------------------------------------------------------- P0: index match, zero wedge
cnt, inj, maxz, minz, D, P = B
idx_ok = all(z >= lad[r] for (d, r), z in minz.items() if 1 <= r < RC and r <= 72)
idx_tight = sorted({r for (d, r), z in minz.items() if 1 <= r <= 72 and z == lad[r]})
rec(f'P0 index match: every depth-d node with free run exactly r has image >= m_r (all d <= 36, r <= 72): {idx_ok}; the tree reaches m_r itself for r in {idx_tight[:12]}{"..." if len(idx_tight) > 12 else ""} ({len(idx_tight)} values)')
OUT['index'] = dict(ok=idx_ok, tight=idx_tight)
wedge = []; viol = 0
for e in range(1, 61):
    Y = Yrec(e, 9, 9); Rw = Rwall(Y)
    emp = None
    if e <= D:
        emp = max((r for r in range(RC + 1) if any(inj[e][r])), default=0)
        if Rw is not None and emp >= Rw: viol += 1
    wedge.append(dict(e=e, log2Y=round(math.log2(Y), 3), Rwall=Rw, Rmax_emp=emp))
rec(f'P0 zero wedge (PROVED + C-A): I_e(x; F_R) = 0 for all x whenever R >= Rwall(e) = least R with m_R > Ymax(e). Certified for every e with Ymax(e) < 2^148: e <= {max(w["e"] for w in wedge if w["Rwall"] is not None)}; violations in the exhaustive depth-36 tree: {viol}')
for w in wedge:
    if w['e'] in (1, 2, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 46, 47):
        rec(f'   e {w["e"]:2d}  log2 Ymax {w["log2Y"]:7.2f}  Rwall {w["Rwall"]}  empirical Rmax {w["Rmax_emp"]}')
OUT['wedge'] = wedge
# ---------------------------------------------------------------- P0: drain identity, exact integer polynomials
def Zpoly(cnt, d, r): 
    p = ZERO[:]
    for rr in range(r, RC + 1): p = padd(p, cnt[d][rr])
    return p
def Ipoly(inj, d, r):
    p = ZERO[:]
    for rr in range(r, RC + 1): p = padd(p, inj[d][rr])
    return p
dr_bad = 0; dr_n = 0; tel_bad = 0
for name in ('B32', 'B32P', 'B52'):     # TWIN98 has no free/halt gate, so 'free run >= 1 <=> coin 0' fails there and the recursion does not apply
    cnt, inj, _, _, Dm, _ = data[name]
    for d in range(Dm):
        for r in range(0, RC):
            dr_n += 1
            if Zpoly(cnt, d + 1, r) != padd(Zpoly(cnt, d, r + 1), Ipoly(inj, d + 1, r)): dr_bad += 1
    for d in range(1, Dm + 1):
        for r in range(0, RC - d + 1):
            s = ZERO[:]
            for e in range(1, d + 1): s = padd(s, Ipoly(inj, e, r + d - e))
            if r + d >= 1 and Zpoly(cnt, d, r) != s: tel_bad += 1
cnt, inj, _, _, Dm, _ = data['TWIN98']
tw_dr = sum(1 for d in range(Dm) for r in range(RC) if Zpoly(cnt, d + 1, r) != padd(Zpoly(cnt, d, r + 1), Ipoly(inj, d + 1, r)))
OUT['drain_twin_fail'] = tw_dr
rec(f'P0 TWIN98 control: the recursion fails on {tw_dr} of {Dm*RC} (d, r) pairs, as it must: every TWIN98 node is eternal but only coin-0 nodes have an unpaid child')
rec(f'P0 drain recursion Z_(d+1)(F_r) = Z_d(F_(r+1)) + I_(d+1)(F_r) as exact integer polynomials, B32, B32P, B52: {dr_n} (d, r) pairs, failures {dr_bad}; telescoped Z_d(F_r) = sum_(e=1..d) I_e(F_(r+d-e)): failures {tel_bad}')
OUT['drain'] = dict(n=dr_n, bad=dr_bad, tel_bad=tel_bad)
# ---------------------------------------------------------------- E1: the exact (e, R) matrices, per-depth checkpoints
os.makedirs(os.path.join(RAW, 'matrix'), exist_ok=True)
summary = {}
for name in ('B32', 'B32P', 'TWIN98', 'B52'):
    cnt, inj, maxz, minz, Dm, P = data[name]
    Zc = {e: [sum(cnt[e][r][S] for r in range(RC + 1)) for S in range(SM)] for e in range(Dm + 1)}
    with open(os.path.join(RAW, 'matrix', f'{name}.jsonl'), 'w') as fh:
        peak = {k: (Fraction(0), None) for k in XS}; rows = []
        for e in range(1, Dm + 1):
            Rmax = max((r for r in range(RC + 1) if any(inj[e][r])), default=0)
            row = dict(e=e, Rmax=Rmax, paid_nodes=sum(map(sum, inj[e])), c={})
            for k, x in XS.items():
                Zprev = poly_eval(Zc[e - 1], x); cs = {}
                for R in range(1, min(Rmax, RC) + 1):
                    I = poly_eval(Ipoly(inj, e, R), x)
                    c = I / (x * Zprev) * 4**R
                    cs[R] = c
                    if c > peak[k][0]: peak[k] = (c, (e, R))
                row['c'][k] = {R: [str(c), float(c)] for R, c in cs.items()}
            fh.write(json.dumps(row) + '\n'); rows.append(row)
    summary[name] = dict(peak={k: [float(v[0]), v[1], str(v[0])] for k, v in peak.items()}, Rmax=[r['Rmax'] for r in rows])
    rec(f'E1 {name} (depth 1..{Dm}): R_max(e) = {[r["Rmax"] for r in rows]}')
    rec(f'E1 {name} peak c_e(R): ' + '; '.join(f'x = {k}: {v[0]:.6g} at (e, R) = {v[1]}' for k, v in peak.items()))
OUT['matrix'] = summary
# B32P: the ghost. Where are the paid landings on the eternal cell, and what do they feed?
cnt, inj, maxz, minz, Dm, P = data['B32P']
land = [e for e in range(1, Dm + 1) if any(inj[e][RC])]
eternal_unpaid = all(any(cnt[e][RC]) for e in range(1, Dm + 1))
is7 = minz.get((1, RC)) == 7 and sum(inj[1][RC]) == 1 and inj[1][RC][3] == 1
rec(f'E1 B32P ghost: paid landings with free run >= {RC} occur at depths {land} only; the depth-1 one is the single node 7 = step(0 + 7), weight x^3: {is7}; '
    f'7 then runs unpaid (coin 0, digit 0) and sits in the >= {RC} bucket at every depth 1..{Dm}: {eternal_unpaid}')
x = XS['16/49']
c1 = [poly_eval(Ipoly(inj, 1, R), x) / (x * poly_eval(Zpoly(cnt, 0, 0), x)) * 4**R for R in range(1, RC + 1)]
exact4 = all(c1[i + 1] == 4*c1[i] for i in range(len(c1) - 1))
floor_terms = all(poly_eval(Ipoly(inj, 1, r + d - 1), x) == x**3 for d in range(1, Dm + 1) for r in range(1, RC - d + 2) if r + d - 1 >= 1)
rec(f'E1 B32P: c_1(R) = 4^R x^2 exactly, so x4 per shell for R = 1..{RC}: {exact4}; the e = 1 term of every drain sum Z_d(F_r) (r + d - 1 <= {RC}) is the constant x^3: {floor_terms}')
# B32 has no such cell: compare the e = 1 term
cb, ib = data['B32'][0], data['B32'][1]
rec(f'E1 B32: the depth-1 paid images are {sorted(z for (d, r), z in data["B32"][3].items() if d == 1)}, free run 0; the e = 1 term vanishes for every r + d - 1 >= 1: {all(poly_eval(Ipoly(ib, 1, R), x) == 0 for R in range(1, RC + 1))}')
OUT['ghost'] = dict(landing_depths=land, is7=is7, eternal_unpaid=eternal_unpaid, c1_x4=exact4, floor=floor_terms)
# per-R suprema of c_e(R) over e, and the measured support line R_max(e) against e/2 (the 2-bit node count) and Rwall(e) (positivity)
sup = {}
for name in ('B32', 'B32P', 'B52'):
    cnt, inj, _, _, Dm, _ = data[name]
    Zc = {e: [sum(cnt[e][r][S] for r in range(RC + 1)) for S in range(SM)] for e in range(Dm + 1)}
    for k, xx in XS.items():
        row = {}
        for e in range(2 if name == 'B32P' else 1, Dm + 1):
            Zp = poly_eval(Zc[e - 1], xx)
            for R in range(1, RC):
                I = poly_eval(Ipoly(inj, e, R), xx)
                if I == 0: break
                c = I / (xx * Zp) * 4**R
                if c > row.get(R, (0,))[0]: row[R] = (c, e)
        sup[(name, k)] = row
    Rm = [max((r for r in range(RC + 1) if any(inj[e][r])), default=0) for e in range(1, Dm + 1)]
    excess = max(Rm[e - 1] - e/2 for e in range(2, Dm + 1))
    OUT.setdefault('support', {})[name] = dict(Rmax=Rm, max_excess_over_half_e=excess)
    rec(f'E1b {name}: R_max(e) - e/2 <= {excess} for every e = 2..{Dm} (measured support line ~ e/2; positivity wall Rwall(e) ~ 1.6 e)')
for (name, k), row in sup.items():
    if k == '16/49' or name == 'B32':
        rec(f'E1b {name} x = {k} ' + ('(e >= 2) ' if name == 'B32P' else '') + 'sup_e c_e(R) by R: ' + ', '.join(f'{R}:{float(v[0]):.3g}@{v[1]}' for R, v in sorted(row.items())))
OUT['sup'] = {f'{n}|{k}': {R: [str(v[0]), float(v[0]), v[1]] for R, v in row.items()} for (n, k), row in sup.items()}
# TWIN98: every node is in every F_R
cnt, inj, _, _, Dm, _ = data['TWIN98']
tw_ok = all(sum(map(sum, inj[e][:RC])) == 0 for e in range(1, Dm + 1))
rec(f'E1 TWIN98: every node has unbounded run (all mass in the >= {RC} bucket at every depth): {tw_ok}; so I_e(F_R) = I_e(all) and c_e(R) = 4^R I_e/(x Z_(e-1)) exactly')
OUT['twin'] = tw_ok
# ---------------------------------------------------------------- E2: regime decomposition of Z_d(F_r) on B32 vs B32P
cnt_b, inj_b = data['B32'][0], data['B32'][1]
x = XS['16/49']; dec = []
for name in ('B32', 'B32P'):
    cnt, inj, _, _, Dm, _ = data[name]
    for d in (20, 28, 36):
        for r in (1, 4, 8, 12):
            if r + d > RC: continue
            tot = poly_eval(Zpoly(cnt, d, r), x)
            if tot == 0: dec.append((name, d, r, 0, None, None)); continue
            terms = [(e, poly_eval(Ipoly(inj, e, r + d - e), x)) for e in range(1, d + 1)]
            nz = [e for e, v in terms if v]
            certzero = sum(1 for e, v in terms if Rwall(Yrec(e, 9, 9)) is not None and r + d - e >= Rwall(Yrec(e, 9, 9)))
            emin = min(nz) if nz else None
            top = max(terms, key=lambda t: t[1])
            dec.append((name, d, r, len(nz), emin, top[0], certzero, float(top[1]/tot)))
            rec(f'E2 {name:4s} d {d:2d} r {r:2d}: Z_d(F_r) = {float(tot):.4e}; nonzero terms {len(nz)}/{d} (shallowest e = {emin}); certified-zero by the wedge {certzero}/{d}; largest term e = {top[0]} ({float(top[1]/tot):.3f} of the total)')
OUT['decomp'] = dec
# ---------------------------------------------------------------- E3: the weak-5a bridge, as numbers
logm = {R: math.log2(lad[R]) for R in range(1, 73)}
fits = []
for beta in (0.5, 1.0, 1.5, 1.9):
    C0 = max(beta*R - logm[R] for R in range(1, 73))
    # bridge: term (e, R) vanishes if beta R - C0 > log2 Ymax(e); check against the exhaustive tree (never a nonzero term in the zone)
    bad = 0; zone = 0
    for e in range(1, 37):
        lY = math.log2(Yrec(e, 9, 9))
        for R in range(1, RC):
            if beta*R - C0 > lY:
                zone += 1
                if any(inj_b[e][rr][S] for rr in range(R, RC + 1) for S in range(SM)): bad += 1
    fits.append(dict(beta=beta, C0=round(C0, 3), zone=zone, bad=bad, kappa=round(math.log2(9)/beta, 3)))
    rec(f'E3 beta = {beta}: C0 = {C0:.3f} makes log2 m_R >= beta R - C0 true for R = 1..72; zone (e <= 36) {zone} cells, nonzero injections inside it: {bad}; surviving cells have R <= {math.log2(9)/beta:.3f} e + {(C0 + 1)/beta:.2f}')
OUT['bridge'] = fits
slope_cert = min((logm[R] + 0.0)/R for R in range(30, 73))
rec(f'E3 the surviving deep cells read 3R bits against a node of log2 Ymax(e) < e log2 9 + 1 bits: 3R <= log2 Ymax needs beta >= 3. Ladder slope (min log2 m_R / R, R = 30..72) = {slope_cert:.4f}; the pinning count caps every slope at 3. So the deep wedge always reaches past the top bit.')
OUT['slope'] = slope_cert
open(os.path.join(RAW, 'ana.txt'), 'w').write('\n'.join(T) + '\n')
json.dump(OUT, open(os.path.join(RAW, 'ana.json'), 'w'), indent=1, default=str)
# exact counts, nonzero entries only, for re-checking
for name in ('B32', 'B32P', 'TWIN98', 'B52'):
    cnt, inj, maxz, minz, Dm, P = data[name]
    with gzip.open(os.path.join(RAW, f'counts_{name}.txt.gz'), 'wt') as g:
        for d in range(Dm + 1):
            for r in range(RC + 1):
                for S in range(SM):
                    if cnt[d][r][S] or inj[d][r][S]: g.write(f'{d} {r} {S} {cnt[d][r][S]} {inj[d][r][S]}\n')
        for d, z in maxz.items(): g.write(f'MAXZ {d} {z}\n')
        for (d, r), z in minz.items(): g.write(f'MINZ {d} {r} {z}\n')
print('done')
