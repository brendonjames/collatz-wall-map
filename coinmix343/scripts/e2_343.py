"""Build 343 E2: the tilt-coin covariance in the +-1-character basis on letter words {L, L'}^m.
f = rho^S2(r_W) (Gibbs tilt), g = 2*1[c=0] - 1[c=3].  X_Gibbs = E[f g]/E[f];  X_Gibbs - E[g] = Cov(f/Ef, g)  (exact, integers).
Character expansion: F = WHT(f/Ef), G = WHT(g) (normalised so F(S) = E[(f/Ef) chi_S]); Cov = sum_{S != 0} F(S) G(S).
Reports by level |S|; global and levelwise CS budgets; the phase-blind sum sum |F G|; the margin 5/12 = 2/3 - 1/4.
Mirror weight reflection (B32): r(mirror word) = 8^m - 14 - r (or 2*8^m - 14 - r), so S2(r') = 3m - S2(r + 13) = 3m - 3 - S2(r) + carries(r + 13)."""
import numpy as np, json, sys
from fractions import Fraction as Fr
def wht(a):
    a = a.copy(); h = 1; n = len(a)
    while h < n:
        a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
    return a / n
out = open('/mnt/project-files/coinmix343/raw/E2.txt', 'w'); J = {}
def say(s): print(s, flush=True); out.write(s + '\n')
for mach in ('B32', 'B32P', 'B52'):
    for m in (12, 16, 20):
        a = np.fromfile(f'/tmp/b343/W_{mach}_{m}.bin', dtype=np.int8).reshape(-1, 2); w = a[:, 0].astype(np.int64); c = a[:, 1].astype(np.int64)
        g = 2 * (c == 0).astype(np.int64) - (c == 3).astype(np.int64)
        for rn, rd in ((1, 2), (1, 4)):
            # exact: rho^w * rd^(3m) is an integer
            fi = [rn**int(x) * rd**(3 * m - int(x)) for x in w]
            Ef = Fr(sum(fi), 2**m * rd**(3 * m)); Efg = Fr(sum(x * int(y) for x, y in zip(fi, g)), 2**m * rd**(3 * m)); Eg = Fr(int(g.sum()), 2**m)
            Xg = Efg / Ef; cov_exact = Xg - Eg
            Ef2 = Fr(sum(x * x for x in fi), 2**m * rd**(6 * m)); varF = Ef2 / Ef**2 - 1
            f = np.array([float(Fr(x, rd**(3 * m)) / Ef) for x in fi])
            F = wht(f); G = wht(g.astype(float)); lev = np.array([bin(i).count('1') for i in range(2**m)])
            prod = F * G; cov_c = prod[1:].sum()
            byl = [float(prod[lev == l].sum()) for l in range(m + 1)]
            cs_glob = float(np.sqrt((F[1:]**2).sum() * (G[1:]**2).sum()))
            cs_lev = float(sum(np.sqrt((F[lev == l]**2).sum() * (G[lev == l]**2).sum()) for l in range(1, m + 1)))
            blind = float(np.abs(prod[1:]).sum())
            Fl2 = [float((F[lev == l]**2).sum()) for l in range(m + 1)]; Gl2 = [float((G[lev == l]**2).sum()) for l in range(m + 1)]
            r = dict(mach=mach, m=m, rho=f'{rn}/{rd}', X_gibbs=float(Xg), X_unif=float(Eg), cov_exact=float(cov_exact), cov_from_characters=float(cov_c),
                     var_tilt=float(varF), var_tilt_from_char=float((F[1:]**2).sum()), CS_global=cs_glob, CS_levelwise=cs_lev, phase_blind=blind,
                     margin=float(Fr(2, 3) - Eg), cov_by_level=byl, F_level_L2=Fl2, G_level_L2=Gl2)
            J[f'{mach}_{m}_{rn}{rd}'] = r
            say(f'{mach} m={m} rho={rn}/{rd}: X_Gibbs={float(Xg):.5f} X_unif={float(Eg):.6f} cov={float(cov_exact):+.5f} (chars {cov_c:+.5f});  '
                f'Var(f/Ef)={float(varF):.3f};  CS global={cs_glob:.3f}  CS levelwise={cs_lev:.3f}  phase-blind sum|FG|={blind:.3f};  margin to 2/3: {float(Fr(2,3)-Eg):.4f}')
            if m == 20 and rn == 1 and rd == 2:
                say('    cov by level l=1..10: ' + ' '.join(f'{x:+.4f}' for x in byl[1:11]))
                say('    tilt L2 by level   : ' + ' '.join(f'{x:.3f}' for x in Fl2[1:11]) + f' ... total {sum(Fl2[1:]):.3f}')
                say('    coin L2 by level   : ' + ' '.join(f'{x:.3f}' for x in Gl2[1:11]) + f' ... total {sum(Gl2[1:]):.3f}')
# unweighted coin counts
for mach in ('B32', 'B32P', 'B52'):
    for m in (12, 16, 20):
        a = np.fromfile(f'/tmp/b343/W_{mach}_{m}.bin', dtype=np.int8).reshape(-1, 2); c = a[:, 1]
        cnt = [int((c == k).sum()) for k in range(4)]
        say(f'unweighted coin counts {mach} m={m}: {cnt}   (brief: 2^(m-2) -1, 2^(m-2), 2^(m-2), 2^(m-2)+1 = {2**(m-2)-1}, {2**(m-2)}, {2**(m-2)}, {2**(m-2)+1});  N3 - N0 = {cnt[3]-cnt[0]}')
# mirror weight reflection on B32 (subset-sum residue formula)
for m in (12, 16):
    Mo = 8**m; A = [(-4 * 8**j * pow(9, -(j + 1), Mo)) % Mo for j in range(m)]
    a = np.fromfile(f'/tmp/b343/W_B32_{m}.bin', dtype=np.int8).reshape(-1, 2); w = a[:, 0]; c = a[:, 1]
    bad_w = bad_refl = bad_c = 0; maxk = 0
    for s in range(2**m):
        r = (Mo - 5 + sum(A[j] for j in range(m) if s >> j & 1)) % Mo
        if bin(r).count('1') != w[s]: bad_w += 1
        sb = s ^ (2**m - 1); rb = (Mo - 5 + sum(A[j] for j in range(m) if sb >> j & 1)) % Mo
        kap = bin(r).count('1') + 3 - bin(r + 13).count('1')
        maxk = max(maxk, kap)
        pred = 3 * m - bin(r + 13).count('1') if r + 13 <= Mo - 1 else None
        if pred is not None and bin(rb).count('1') != pred: bad_refl += 1
        if s not in (0, 2**m - 1) and c[sb] != 3 - c[s]: bad_c += 1
    say(f'mirror B32 m={m}: S2(r) from the subset-sum formula vs scanner: {bad_w} mismatches;  S2(r_mirror) = 3m - S2(r+13): {bad_refl} mismatches;  '
        f'coin c -> 3 - c off the ghost words: {bad_c} mismatches;  max carries of r+13 = {maxk}')
json.dump(J, open('/mnt/project-files/coinmix343/raw/E2.json', 'w'), indent=1)
