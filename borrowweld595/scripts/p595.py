# Build 595 analysis (exact Fractions / integers only in every certificate line).
#   A: the s0-stratified corner law (corner595.c tables, raw/corner_<M>_D37.txt.gz)
#   B: the cut-depth subtree check (subtree595.c tables, raw/sub_<M>_E<e0>_m<m>.txt.gz) + the convex cut + the 568 stitch
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B borrowweld595/scripts/p595.py  -> raw/A.txt, raw/A.json, raw/B.txt, raw/B.json
import os, json, gzip, sys
sys.set_int_max_str_digits(0)
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
x = F(16, 49)
T_ = []
def rec(s): T_.append(s); print(s, flush=True)
def flush(name, obj):
    open(os.path.join(RAW, name + '.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(obj, open(os.path.join(RAW, name + '.json'), 'w'), indent=1); T_.clear()
def energy8(v):
    Z = sum(v); return 8 * sum(F(a) * a for a in v) / (Z * Z) - 1
def cfirst(s0, P):        # weight exponent pop(w - 2) of the first-switch corner (PROVED in the report; checked against the tables below)
    if P: return 1 if s0 == 1 else 3*s0 - 3
    return 2 if s0 == 1 else 3*s0 - 2
def stepmax(P):           # max over q of the two-child step factor x^pop(Q(e=0)) + x^pop(Q(e=1))
    pop = lambda n: bin(n).count('1')
    if P: return max(x**pop(q) + x**pop((q + 3) % 8) for q in range(8))
    return max(x**pop(q) + x**pop((q - 1) % 8) for q in range(8))
def stepmin(P):
    pop = lambda n: bin(n).count('1')
    if P: return min(x**pop(q) + x**pop((q + 3) % 8) for q in range(8))
    return min(x**pop(q) + x**pop((q - 1) % 8) for q in range(8))
def load_corner(M):
    T = {}; end = None
    for ln in gzip.open(os.path.join(RAW, f'corner_{M}_D37.txt.gz'), 'rt'):
        p = ln.split()
        if p[0] == 'END': end = ln.strip(); continue
        d, s0, q, S, c = map(int, p[1:]); T.setdefault(d, {}).setdefault(s0, {}).setdefault(q, {})[S] = c
    return T, end
def partA():
    OUT = {}
    rec('A. THE s0-STRATIFIED CORNER LAW (exact). x = rho^2 = 16/49. Nonzero corners w of depth d, split by first-switch step s0 and top state q = (-B_d) mod 8.')
    for P, M in ((0, 'B32'), (1, 'B32P')):
        T, end = load_corner(M); rec(f'=== {M}: {end}')
        cM = stepmax(P); cm = stepmin(P)
        rec(f'   step factors (PROVED, exact): max_q = {cM} ({float(cM):.5f}), min_q = {cm} ({float(cm):.5f})')
        res = {}
        # A1: count sanity and the first-switch weight law
        okcount = all(sum(sum(T[d][s0][q].values()) for s0 in T[d] for q in T[d][s0]) == 2**(d - 1) - 1 for d in T)
        okc = all(min(S for q in T[d][s0] for S in T[d][s0][q]) >= cfirst(s0, P) for d in T for s0 in T[d])
        okc_eq = all(min(min(T[d][s0][q]) for q in T[d][s0]) == cfirst(s0, P) for d in T for s0 in T[d] if s0 == d - 1)
        rec(f'   A1 corner count 2^(d-1) - 1 at every d = 2..{max(T)}: {okcount};  pop(w - 2) >= c(s0) on every row: {okc};  = c(s0) at s0 = d - 1: {okc_eq}')
        rows = {}
        for d in sorted(T):
            W = {s0: [sum(c * x**S for S, c in T[d][s0].get(q, {}).items()) for q in range(8)] for s0 in T[d]}
            Wsq = sum(c * x**(2*S) for s0 in T[d] for q in T[d][s0] for S, c in T[d][s0][q].items())
            Z = sum(sum(v) for v in W.values())
            full = [sum(W[s0][q] for s0 in W) for q in range(8)]
            Ef = energy8(full)
            Es = {s0: energy8(W[s0]) for s0 in W if sum(W[s0])}
            sh = {s0: sum(W[s0]) / Z for s0 in W}
            jen = sum(sh[s0] * Es[s0] for s0 in Es)
            bias = {s0: max(abs(W[s0][q] / sum(W[s0]) - F(1, 8)) for q in range(8)) for s0 in Es}
            rows[d] = dict(Z=Z, Ef=Ef, Es=Es, sh=sh, jen=jen, bias=bias, cd=Wsq / (Z * Z))
        res['rows'] = rows
        rec('   A2 full top-state energy E_d = 8 sum_q P(q)^2 - 1, the convex (mixture) bound sum_s0 share*E(s0), the corner self-collision c_d, and the bulk max:')
        rec('       d     E_d        convex bound   c_d        max_(s0 <= d-8) E(s0)   argmax   tail share s0 > d-8')
        okjen = True; tab = {}
        for d in sorted(rows):
            r = rows[d]; okjen &= r['Ef'] <= r['jen']
            bulk = {s0: e for s0, e in r['Es'].items() if s0 <= d - 8}
            tail = sum(v for s0, v in r['sh'].items() if s0 > d - 8)
            bm = max(bulk.values()) if bulk else None; ba = max(bulk, key=bulk.get) if bulk else None
            tab[d] = dict(Ef=str(r['Ef']), jen=str(r['jen']), cd=str(r['cd']), bulkmax=str(bm) if bm is not None else None, argmax=ba, tail8=str(tail))
            if d >= 12 and (d % 4 == 0 or d >= 33):
                rec(f'      {d:3d}  {float(r["Ef"]):.3e}   {float(r["jen"]):.3e}    {float(r["cd"]):.3e}  {float(bm) if bm is not None else float("nan"):.3e}            {ba!s:>4}     {float(tail):.3e}')
        rec(f'   convex bound E_d <= sum_s0 share(s0) E(s0) holds at every d (PROVED by convexity of sum P^2; checked exactly): {okjen}')
        res['tab'] = tab
        # A3: the tail theorem, exact bound vs exact share, L0 = 4, 6, 8
        rec('   A3 deep-first-switch tail (PROVED bound): share(s0 > d - L0) <= sum_(s0 > d-L0) x^c(s0) * maxstep^(d-1-s0) / Z_d; with the PROVED lower')
        rec('      bound Z_d >= x^c(1) * minstep^(d-2) this is <= K(L0) * (x^3 / minstep)^d up to the s0 = 1 offset: exponentially negligible at every d.')
        okT = True; tl = {}
        for L0 in (4, 6, 8):
            for d in sorted(rows):
                if d <= L0 + 1: continue
                share = sum(v for s0, v in rows[d]['sh'].items() if s0 > d - L0)
                ub_num = sum(x**cfirst(s0, P) * cM**(d - 1 - s0) for s0 in range(d - L0 + 1, d))
                ub = ub_num / rows[d]['Z']; ubL = ub_num / (x**cfirst(1, P) * cm**(d - 2))
                okT &= share <= ub <= ubL
                if d == max(rows): tl[L0] = dict(share=str(share), ub_exactZ=str(ub), ub_proved=str(ubL))
                if d == max(rows): rec(f'      L0 = {L0}, d = {d}: exact tail share {float(share):.3e} <= bound with exact Z {float(ub):.3e} <= all-d bound {float(ubL):.3e}')
        rec(f'      share <= bound(exact Z) <= all-d bound at every (L0, d): {okT}')
        res['tail'] = tl; res['okT'] = okT; res['okjen'] = okjen; res['okcount'] = okcount and okc and okc_eq
        # A4: does E(s0 | d) depend only on the register width d - s0?
        D = max(rows)
        rec('   A4 width profile: E(s0 | d) as a function of the register width w = d - s0, at d = D and d = D - 4 (exact values, floats shown):')
        wp = {}
        for w in (2, 4, 6, 8, 10, 12, 16, 20, 24, 28, 32):
            a = rows[D]['Es'].get(D - w); b = rows[D - 4]['Es'].get(D - 4 - w)
            if a is None or b is None: continue
            wp[w] = (str(a), str(b)); rec(f'      w = {w:2d}: E at d = {D}: {float(a):.4e}   at d = {D - 4}: {float(b):.4e}')
        res['width'] = wp
        # A5: bias table at d = D
        rec(f'   A5 top-digit bias max_q |P(q | s0) - 1/8| at d = {D}, by s0:')
        rec('      ' + '  '.join(f'{s0}:{float(rows[D]["bias"][s0]):.3f}' for s0 in sorted(rows[D]['bias'])))
        # A6: where the mass sits: share and energy of the shallow strata s0 = 1..6, and the share ratio share(s0+1)/share(s0)
        rec(f'   A6 shallow strata at d = {D}: s0, share, E(s0), share(s0+1)/share(s0)  (s0 = 1 is the narrowest start register, 1 column, and the longest wave)')
        sa = {}
        for s0 in range(1, 9):
            sh_ = rows[D]['sh'][s0]; nx = rows[D]['sh'][s0 + 1] / sh_
            sa[s0] = (str(sh_), str(rows[D]['Es'][s0]), str(nx))
            rec(f'      s0 = {s0}: share {float(sh_):.6e}   E = {float(rows[D]["Es"][s0]):.4e}   next/this = {float(nx):.4e}')
        rec('   A7 E_d against the single stratum s0 = 1 and the share it carries, by depth:')
        s1 = {}
        for d in sorted(rows):
            if d < 12: continue
            s1[d] = (str(rows[d]['Es'][1]), str(rows[d]['sh'][1]), str(sum(v for k, v in rows[d]['sh'].items() if k <= 3)))
            if d % 4 == 0 or d >= 33: rec(f'      d = {d}: E_d = {float(rows[d]["Ef"]):.3e}   E(s0 = 1) = {float(rows[d]["Es"][1]):.3e}   share(s0 = 1) = {float(rows[d]["sh"][1]):.6f}   share(s0 <= 3) = {float(sum(v for k, v in rows[d]["sh"].items() if k <= 3)):.8f}')
        OUT.setdefault(M, {})
        OUT[M] = dict(end=end, tab=tab, tail=tl, width=wp, okT=okT, okjen=okjen, okcount=res['okcount'], shallow=sa, s1=s1,
                      biasD={s0: str(v) for s0, v in rows[D]['bias'].items()}, EsD={s0: str(v) for s0, v in rows[D]['Es'].items()},
                      shD={s0: str(v) for s0, v in rows[D]['sh'].items()})
    flush('A', OUT)

rho = F(4, 7); y = rho * rho
def C2(m4):
    Z = sum(m4); return 4 * sum(F(v) * v for v in m4) / (Z * Z) - 1
def fr(z, P, cap=500):
    k = 0
    while k < cap and z % 4 == 3: z = (9*z + 5)//8 if z % 8 == 3 else ((9*z - 7)//8 if P else (9*z + 9)//8); k += 1
    return k
def partB():
    Cs = F(json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'P3.json')))['theorem']['Cstar'])
    OUT = {}
    rec(f'B. CUT-DEPTH SUBTREE CHECK (exact). Ceilings: C_2 at tilt rho = 4/7 <= C* = {Cs}, C_2 at tilt rho^2 <= 1/75 (the 558/569 pair).')
    rec('   Convex cut (PROVED): the depth-(e0+m) law of the root-0 tree is the mixture of the 2^e0 subtree laws with masses rho^S0 Z_sub, and')
    rec('   C_2 = 4 sum P^2 - 1 is convex, so C_2(full) <= sum_i mu_i C_2(sub_i) at each tilt (mu_i = mass share at that tilt).')
    H568s = {}
    for MM, fn5 in (('B32', 'tree_B32_D38.txt.gz'), ('B32P', 'tree_B32P_D37.txt.gz')):
        H568 = H568s.setdefault(MM, {})
        for ln in gzip.open(os.path.join(ROOT, 'deepdrain568', 'raw', fn5), 'rt'):
            p = ln.split()
            if p[0] == 'H':
                d, u, S, n = map(int, p[1:]); H568[(d, u % 4, S)] = H568.get((d, u % 4, S), 0) + n
    for tag in ('B32_E4_m30', 'B32P_E4_m30', 'B32_E5_m31', 'B32P_E5_m30', 'B32_E6_m30'):
        fn = os.path.join(RAW, f'sub_{tag}.txt.gz')
        if not os.path.exists(fn): rec(f'=== {tag}: not present'); continue
        M, E, m = tag.split('_'); e0 = int(E[1:]); P = 1 if M == 'B32P' else 0
        roots = [ln.split() for ln in open(os.path.join(RAW, f'roots_{M}_E{e0}.txt'))]
        acc = {}; end = None
        for ln in gzip.open(fn, 'rt'):
            p = ln.split()
            if p[0] == 'END': end = ln.strip(); continue
            if p[0] != 'R': continue
            i, d, u, S, c = map(int, p[1:]); acc.setdefault(i, {}).setdefault(d, {})[(u, S)] = c
        Dm = int(end.split()[4]); rec(f'=== {tag}: {end}')
        okcnt = all(sum(acc[i][d].values()) == 2**d for i in acc for d in acc[i])
        rows = []; full = {}
        for i, (name, z, S0) in enumerate(roots):
            z = int(z); S0 = int(S0); r = fr(z, P)
            c1 = {}; c2 = {}; mass = {}
            for d, tb in acc[i].items():
                a1 = [0]*4; a2 = [0]*4
                for (u, S), c in tb.items():
                    a1[u] += c * rho**S; a2[u] += c * y**S
                    f = full.setdefault(d, {}); f[(u, S + S0)] = f.get((u, S + S0), 0) + c
                c1[d] = C2(a1); c2[d] = C2(a2); mass[d] = (sum(a1) * rho**S0, sum(a2) * y**S0)
            good = [mm for mm in range(1, Dm + 1) if all(c1[j] <= Cs and c2[j] <= F(1, 75) for j in range(mm, Dm + 1))]
            ms = good[0] if good else None
            rows.append(dict(name=name, z=str(z), S0=S0, r=r, mstar=ms, c1=c1, c2=c2, mass=mass))
        # convex cut at every relative depth
        cut = {}
        for d in range(1, Dm + 1):
            M1 = sum(b['mass'][d][0] for b in rows); M2 = sum(b['mass'][d][1] for b in rows)
            avg1 = sum(b['mass'][d][0] / M1 * b['c1'][d] for b in rows); avg2 = sum(b['mass'][d][1] / M2 * b['c2'][d] for b in rows)
            a1 = [0]*4; a2 = [0]*4
            for (u, S), c in full[d].items(): a1[u] += c * rho**S; a2[u] += c * y**S
            f1 = C2(a1); f2 = C2(a2)
            worst = max(rows, key=lambda b: b['c2'][d])
            cut[d] = dict(full1=f1, full2=f2, avg1=avg1, avg2=avg2, worst=worst['name'], worst2=worst['c2'][d],
                          nfail=sum(1 for b in rows if not (b['c1'][d] <= Cs and b['c2'][d] <= F(1, 75))))
        okjen = all(c['full1'] <= c['avg1'] and c['full2'] <= c['avg2'] for c in cut.values())
        # stitch against 568 (B32 only): the mixture at relative depth d equals 568's mod-4 histogram at absolute depth e0 + d
        H568 = H568s[M]
        if True:
            st = all(full[d].get(k, 0) == H568.get((e0 + d, k[0], k[1]), 0) for d in range(1, Dm + 1) for k in set(full[d]) | {(u, S) for (dd, u, S) in H568 if dd == e0 + d})
        rec(f'   2^d count sanity per root: {okcnt};  convex cut holds at every depth: {okjen};  stitch to deepdrain568 mod-4 table (every depth): {st}')
        ent = [b for b in rows if b['mstar'] is not None]
        rec(f'   roots {len(rows)}; entered by depth {Dm}: {len(ent)}; never: {len(rows) - len(ent)};  m* max = {max((b["mstar"] for b in ent), default=None)}')
        for thr in (27, 28, 29, 30):
            if thr <= Dm: rec(f'      every root in both ceilings at every depth {thr}..{Dm}: {all(b["mstar"] is not None and b["mstar"] <= thr for b in rows)}  (roots failing: {sum(1 for b in rows if not (b["mstar"] is not None and b["mstar"] <= thr))})')
        wr = max(rows, key=lambda b: (b['mstar'] is None, b['mstar'] or 0, b['c2'][Dm]))
        rec(f'   worst root: {wr["name"]} z = {wr["z"]} (free run {wr["r"]}), m* = {wr["mstar"]}, C_2(rho^2) at {Dm}: {float(wr["c2"][Dm]):.5f}')
        rec('   rel d  abs d   #roots failing   worst C_2(rho^2)   weighted avg C_2(rho^2)  full C_2(rho^2)   weighted avg C_2(rho)   full C_2(rho)')
        for d in range(max(1, Dm - 12), Dm + 1):
            c = cut[d]
            rec(f'   {d:5d}  {e0 + d:5d}   {c["nfail"]:6d}          {float(c["worst2"]):.5f}            {float(c["avg2"]):.6f}             {float(c["full2"]):.6f}        {float(c["avg1"]):.6f}             {float(c["full1"]):.6f}')
        cav = [d for d in range(1, Dm + 1) if all(cut[j]['avg1'] <= Cs and cut[j]['avg2'] <= F(1, 75) for j in range(d, Dm + 1))]
        failmass = {}
        for d in range(Dm - 4, Dm + 1):
            M2 = sum(b['mass'][d][1] for b in rows)
            failmass[d] = sum(b['mass'][d][1] for b in rows if not (b['c1'][d] <= Cs and b['c2'][d] <= F(1, 75))) / M2
        rec(f'   sharpest cut: the mass-weighted mean of the subtree C_2 sits under BOTH ceilings at every relative depth {cav[0] if cav else None}..{Dm} '
            f'(absolute {e0 + cav[0] if cav else None}..{e0 + Dm}); rho^2 mass share of failing roots at depths {Dm - 4}..{Dm}: ' + ', '.join(f'{float(v):.4f}' for v in failmass.values()))
        rec('   mstar per root: ' + ' '.join(f'{b["name"][1:]}:{b["mstar"]}' for b in rows))
        OUT[tag] = dict(end=end, okcnt=okcnt, okjen=okjen, stitch=st, cutfrom=(cav[0] if cav else None), failmass={d: str(v) for d, v in failmass.items()}, roots=[dict(name=b['name'], z=b['z'], S0=b['S0'], r=b['r'], mstar=b['mstar'],
                        c2D=str(b['c2'][Dm]), c1D=str(b['c1'][Dm])) for b in rows],
                        cut={d: {k: (str(v) if isinstance(v, F) else v) for k, v in c.items()} for d, c in cut.items()})
    flush('B', OUT)
if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'AB'
    if 'A' in which: partA()
    if 'B' in which: partB()
