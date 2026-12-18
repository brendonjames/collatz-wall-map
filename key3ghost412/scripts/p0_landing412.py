"""Build 412 P0: the exact k-step landing operator N_k(h) (8 x 2^(2+3k)), checked as exact integer identities against
(i) walshfive407's tree407.c counts (k = 1..3, mod 2^11) and (ii) this build's engine (k = 1..4, mod 2^14);
then P0.2: the free-desert set F_k vs the two ghost cylinders, column masses, pointwise landing TV, and the
deviation constant Lambda_k(B) = max_{u,v not in B} (1/2)|a_u - a_v|_1 / m(U).   usage: python3 -I p0_landing412.py > raw/P0.txt"""
import sys, json, time
sys.path.insert(0, '/mnt/project-files/key3ghost412/scripts'); sys.path.insert(0, '/mnt/project-files/walshfive407/scripts')
sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
from lib412 import MACH, landing, free_mask, ghost_mask, Tree, MAXN
import treeio407
OUT = {}
def signs():
    for S in range(1, 255):            # proper nonempty subsets of the 8 buckets; s = +1 on S, -1 off S
        s = np.array([1 if S >> b & 1 else -1 for b in range(8)], dtype=np.int64)
        yield S, s
def stats(L, B):
    """exact column stats for the bulk (complement of B)."""
    M = L.sum(1); mU = Fr(int(M.sum()), len(M))
    keep = ~B; best = Fr(0)
    for S, s in signs():
        v = 8 * (L @ s) - int(s.sum()) * M          # 8 s.a_u, integers
        vb = v[keep]; best = max(best, Fr(int(vb.max() - vb.min()), 16))
    Q = np.abs(8 * L - M[:, None]).sum(1)          # 16 g_u M_u
    g = [Fr(int(q), 16 * int(mm)) for q, mm in zip(Q[keep], M[keep])] if keep.sum() < 64 else None
    gmax_num = (Q[keep].astype(object) * 1)       # exact ratio max via cross-multiplication
    i = max(np.nonzero(keep)[0], key=lambda j: Fr(int(Q[j]), int(M[j])))
    return dict(Lambda=best / mU, gmax=Fr(int(Q[i]), 16 * int(M[i])), Mmax=Fr(int(M[keep].max())) / mU, Mmin=Fr(int(M[keep].min())) / mU,
                frac_bad=Fr(int(((9 * Q >= 8 * M) & keep).sum()), int(keep.sum())) if keep.sum() else None)
def main():
    t0 = time.time(); fails = 0; nchk = 0
    print('# P0.1 exact transfer identities  nu~_n = N_k(P^(n-k+1)) pi_(n-k+1)')
    for m in ('B32', 'B32P', 'B52'):
        P = MACH[m]; T = Tree(m)
        nu = {n: T.agg(T.AA, n, 1) for n in range(MAXN + 1)}          # scale 2^(84+2)
        cnt = {'tree407': [0, 0], 'engine412': [0, 0], 'agg': [0, 0]}
        for k in range(1, 5):
            K = 2 + 3 * k
            for mm in range(0, MAXN - k + 2):
                n = mm + k - 1; h = pow(P, mm, 1 << K); L = landing(m, k, h)
                # (ii) this build's residues mod 2^14 (scale 2^84)
                pi = np.array(T.res(mm, K), dtype=object)
                lhs = [int(x) for x in (L.astype(object).T @ pi)]          # scale 2^(84 + 3k - 1)
                rhs = [x << (3 * k - 3) for x in nu[n]]
                cnt['engine412'][0] += 1; cnt['engine412'][1] += lhs != rhs
                agg = T.agg(T.AA, mm, k); cnt['agg'][0] += 1; cnt['agg'][1] += agg != lhs
                # (i) walshfive407's tree407.c counts, mod 2^11, scale 2^90
                if k <= 3 and n <= 27:
                    p407 = np.array(treeio407.pit(m, mm, K), dtype=object)
                    l407 = [int(x) for x in (L.astype(object).T @ p407)]
                    cnt['tree407'][0] += 1; cnt['tree407'][1] += [x << 6 for x in lhs] != l407
        for key, (a, b) in cnt.items(): print(f'  {m:5s} vs {key:9s}: {a} identities, {b} mismatches'); nchk += a; fails += b
        OUT.setdefault(m, {})['transfer'] = cnt
    print(f'# P0.1 total: {nchk} exact vector identities, {fails} mismatches  ({time.time() - t0:.0f}s)\n')
    print('# P0.1b uniform in -> uniform out: column sums of N_k(h) equal over b, every phase P^m (m <= 28), k = 1..5')
    for m in ('B32', 'B32P', 'B52'):
        P = MACH[m]; bad = 0; vals = []
        for k in range(1, 6):
            K = 2 + 3 * k; cs = set()
            for mm in range(MAXN + 1):
                L = landing(m, k, pow(P, mm, 1 << K)); s = L.sum(0); bad += len(set(s.tolist())) != 1; cs.add(int(s[0]))
            mU = Fr(8 * cs.pop(), 1 << K) / (1 << (3 * k - 1)) if len(cs) == 1 else None
            vals.append(str(mU))
        print(f'  {m:5s}: {bad} unequal; m(U) for k = 1..5: {vals}  [(27/32)^(k-1) * 9/16 = {[str(Fr(27, 32) ** (k - 1) * Fr(9, 16)) for k in range(1, 6)]}]')
    print('\n# P0.2 the free-desert set F_k (k zero coins legal) vs the ghost cylinders G_k (z = ghost mod 2^(3k-1))')
    for m in ('B32', 'B32P', 'B52'):
        P = MACH[m]; print(f'  [{m}]')
        for k in range(1, 6):
            K = 2 + 3 * k; F = free_mask(m, k, K); G = ghost_mask(m, k, K); Fc = free_mask(m, k, 3 * k - 1)
            cyl = int(Fc.sum()); assert (G & ~F).sum() == 0
            row = dict(size_F=int(F.sum()), dens_ratio=str(Fr(int(F.sum()) * 4 ** k, 1 << K)), cylinders=cyl, ghost_cyl=int(ghost_mask(m, k, 3 * k - 1).sum()))
            worst = {}
            for mm in sorted({0, 1, 2, 5, 10, 20, 28}):
                L = landing(m, k, pow(P, mm, 1 << K)); M = L.sum(1)
                # every u in F_k: the all-zero path has weight exactly 2^(3k-1) (scale), i.e. tilt 1 (PROVED: t = 0 costs 0 bits)
                E = 3 * k - 1
                for name, B in (('none', np.zeros_like(F)), ('ghost', G), ('free', F)):
                    st = stats(L, B)
                    for key, v in st.items():
                        if v is None: continue
                        worst.setdefault(name, {}).setdefault(key, v); worst[name][key] = max(worst[name][key], v) if key != 'Mmin' else min(worst[name][key], v)
                gF = stats(L, ~F)
                worst.setdefault('inside_F', {}); [worst['inside_F'].__setitem__(kk, max(worst['inside_F'].get(kk, vv), vv) if kk != 'Mmin' else min(worst['inside_F'].get(kk, vv), vv)) for kk, vv in gF.items() if vv is not None]
                gFG = stats(L, ~(F & ~G)) if (F & ~G).any() else None
                if gFG: worst.setdefault('switched', {}); [worst['switched'].__setitem__(kk, max(worst['switched'].get(kk, vv), vv) if kk != 'Mmin' else min(worst['switched'].get(kk, vv), vv)) for kk, vv in gFG.items() if vv is not None]
            row['worst_over_phases'] = {a: {b: str(c) for b, c in d.items()} for a, d in worst.items()}
            OUT[m].setdefault('P0.2', {})[k] = row
            print(f'   k={k}: |F_k mod 2^{K}| = {row["size_F"]} (= 2^(2+k)? {row["size_F"] == 2 ** (2 + k)}; density/4^-k = {row["dens_ratio"]}); '
                  f'{cyl} cylinders mod 2^{3*k-1}, {row["ghost_cyl"]} of them ghost')
            for name in ('none', 'ghost', 'free', 'inside_F', 'switched'):
                if name in worst:
                    d = worst[name]
                    print(f'      bulk = not-{name:9s}: Lambda {float(d["Lambda"]):8.4f}  max M/m(U) {float(d["Mmax"]):7.4f}  max pointwise TV {float(d["gmax"]):.4f}'
                          + (f'  share with TV>=1/18 {float(d["frac_bad"]):.4f}' if 'frac_bad' in d else ''))
    json.dump(OUT, open('/mnt/project-files/key3ghost412/raw/P0.json', 'w'), indent=1, default=str)
    print(f'\n# done ({time.time() - t0:.0f}s)')
main()
