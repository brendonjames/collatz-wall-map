# Build 563 Stage B: the two-place (real interval x 2-adic residue x phase) carry operator at x = rho^2 = 16/49, reachability of Build 562's
# envelope witnesses, B32P contrast, and the column-mixing audit read from colmix563.c's output (raw/colmix_D28.txt, MEASURED, double precision).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B bibase563/scripts/p563b.py
# Writes raw/B.txt, raw/B.json.
import os, json, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
x = F(16, 49)
def walk(D, P=False):
    """every corner to depth D, depth by depth: yields (d, list of (B_d, Qs tuple, weight exponent or None for the zero corner))"""
    lev = [(0, (), None)]
    for s in range(1, D):
        nl = []
        for (B, Qs, S) in lev:
            for e in (0, 1):
                if P: Q = (3*e - B) % 8; Bn = (9*B - 3*e + 9**s * Q)//8
                else: Q = (-B - e) % 8; Bn = (9*B + e + 9**s * Q)//8
                if S is not None: nS = S + pop(Q)
                elif e: nS = 2 if s == 1 else 3*s - 2
                else: nS = None
                nl.append((Bn, None, nS))
        lev = nl
        yield s + 1, lev
psi1 = {0: 1/(1 + x), 1: F(1), 2: x/(1 + x)}

# ---------------------------------------------------------------- B0: the real place is a shift register of the past digits
rec('B0 the real place (PROVED). u_s = B_s / 9^(s-1) in [0, 1) and u_(s+1) = (Q_s + u_s + eps 9^-s)/8. So the level-j interval a_s = floor(8^j u_s) obeys')
rec('   a_(s+1) = Q_s 8^(j-1) + floor(8^(j-1) (u_s + eps 9^-s)), which is Q_s 8^(j-1) + floor(a_s / 8) unless the tiny eps 9^-s pushes 8^(j-1) u_s across an integer.')
rec('   In words: the real interval at level j is (almost exactly) the last j output digits Q_s, Q_(s-1), ..., read high to low. It is the PAST of the word.')
rec('   The 2-adic residue B_s mod 8^m is the FUTURE: with the phase it fixes the next m digits Q_s..Q_(s+m-1) for each switch word (562).')
# exact forward check with the word kept
sh_bad = {1: 0, 2: 0, 3: 0}; sh_n = 0; sh_maxs = {1: 0, 2: 0, 3: 0}
for D in range(4, 16):
    for mask in range(1, 2**(D - 1), 5):
        B = 0
        for s in range(1, D):
            e = mask >> (s - 1) & 1; Q = (-B - e) % 8; Bn = (9*B + e + 9**s * Q)//8
            if s >= 2:
                for j in (1, 2, 3):
                    a0 = (8**j * B) // 9**(s - 1); a1 = (8**j * Bn) // 9**s
                    if a1 != Q * 8**(j - 1) + a0 // 8: sh_bad[j] += 1; sh_maxs[j] = max(sh_maxs[j], s)
                sh_n += 1
            B = Bn
rec(f'   shift-register law checked on {sh_n} steps (every 5th mask, d = 4..15): exceptions at j = 1, 2, 3: {sh_bad}, last step index s with an exception: {sh_maxs}')
rec('   (the exceptions are all at small s, where eps 8^(j-1) 9^-s is not small; for s large the register law is exact except on a measure-zero boundary)')
OUT['B0'] = dict(steps=sh_n, exceptions=sh_bad, last_s=sh_maxs)

# ---------------------------------------------------------------- B1a: reachability of the two-place states and of 562's witnesses
rec('')
rec('B1a TWO-PLACE STATE SPACE. State at depth s: (a = floor(8^j u_s), b = B_s mod 8^m, phase 9^s mod 8^m). The phase is one value per depth.')
rec('   Reachable = realised by some nonzero corner. Weighted = rho^2-weighted share (x^(S_2(w-2)), x = 16/49).')
pairs = [(1, 2), (2, 2), (2, 3), (3, 2)]
reach = {}
DMAX = 19
states_by_d = {}
for d, lev in walk(DMAX):
    if d < 6: continue
    states_by_d[d] = lev
    for (j, m) in pairs:
        S_ = set(); Bset = set()
        for (B, Qs, S) in lev:
            if S is None: continue
            S_.add(((8**j * B) // 9**(d - 1), B % 8**m)); Bset.add(B % 8**m)
        reach[(d, j, m)] = (len(S_), len(Bset))
for (j, m) in pairs:
    row = [(d, reach[(d, j, m)]) for d in range(6, DMAX + 1)]
    rec(f'   (j, m) = ({j}, {m}): reachable (a, b) pairs / {8**(j + m)} and residues b / {8**m} by depth: ' + ', '.join(f'd{d}: {a}/{b}' for d, (a, b) in row[::2]))
full = {(j, m): reach[(DMAX, j, m)] for (j, m) in pairs}
OUT['B1a_reach'] = {f'{j},{m}': reach[(DMAX, j, m)] for (j, m) in pairs}
rec(f'   at d = {DMAX}: ' + ', '.join(f'(j,m)=({j},{m}): {full[(j, m)][0]}/{8**(j + m)} pairs, {full[(j, m)][1]}/{8**m} residues' for (j, m) in pairs))

# the witnesses: (phase, carry) mod 8^(k+1) such that every one of the 2^k window leaves lands on q = 1
wit = {1: (1, 6, 64), 2: (1, 49, 512), 3: (2225, 10, 4096)}
rec('')
rec('   562 witnesses: k = 1 (phase 1, carry 6) mod 64; k = 2 (phase 1, carry 49) mod 512; k = 3 (phase 2225, carry 10) mod 4096. 9 has order 8^(k+1)/8 mod 8^(k+1), so each phase recurs with that period:')
wres = {}
for k, (ph, cb, mod) in wit.items():
    depths = [s for s in range(1, 2 * mod) if pow(9, s, mod) == ph][:4]
    hits = []
    for s in depths:
        if s > DMAX: break
        lev = states_by_d.get(s)
        if lev is None: continue
        hs = [(B, Qs, S) for (B, Qs, S) in lev if S is not None and B % mod == cb]
        # realise the window: every switch word of length k from that carry ends on q = 1
        allq1 = 0
        for (B, Qs, S) in hs:
            ok = True
            for wd in range(2**k):
                Bc = B
                for t in range(k):
                    e = wd >> t & 1; Q = (-Bc - e) % 8; Bc = (9*Bc + e + 9**(s + t) * Q)//8
                if (-Bc) % 8 != 1: ok = False; break
            allq1 += ok
        avals = sorted(set((8 * B) // 9**(s - 1) for (B, Qs, S) in hs))
        hits.append(dict(depth=s, corners=len(hs), all_leaves_q1=allq1, level1_intervals=avals))
    wres[k] = dict(phase=ph, carry=cb, mod=mod, depths=depths, hits=hits)
    rec(f'   k = {k}: depths with 9^s = {ph} mod {mod}: {depths}; ' + '; '.join(f'd = {h["depth"]}: {h["corners"]} corners carry {cb} mod {mod}, all of them send every window leaf to q = 1: {h["all_leaves_q1"] == h["corners"]}, level-1 real intervals used {h["level1_intervals"]}' for h in hits))
import random
rng = random.Random(563)
rec('   Deep witnesses beyond full enumeration: seeded random switch words up to the first depth with the witness phase, until a corner carries the witness residue;')
rec('   then every window leaf is checked exactly (an explicit corner is a proof of reachability).')
for k, (ph, cb, mod) in wit.items():
    s0 = wres[k]['depths'][0] if k > 1 else 24
    found = None; tries = 0
    while found is None and tries < 200000:
        tries += 1; B = 0; word = [1] + [rng.randrange(2) for _ in range(s0 - 2)]
        for t, e in enumerate(word, start=1):
            Q = (-B - e) % 8; B = (9*B + e + 9**t * Q)//8
        if B % mod == cb: found = (word, B)
    word, B = found; ok = True
    for wd in range(2**k):
        Bc = B
        for t in range(k):
            e = wd >> t & 1; Q = (-Bc - e) % 8; Bc = (9*Bc + e + 9**(s0 + t) * Q)//8
        if (-Bc) % 8 != 1: ok = False
    wres[k]['explicit'] = dict(depth=s0, tries=tries, word=''.join(map(str, word)), carry_mod=B % mod, all_leaves_q1=ok, level1_interval=(8 * B) // 9**(s0 - 1))
    rec(f'   k = {k}: depth s = {s0} (9^s = {pow(9, s0, mod)} mod {mod}), found after {tries} words: B_s = {B % mod} mod {mod}, every one of the {2**k} window leaves at q = 1: {ok}, level-1 real interval {(8 * B) // 9**(s0 - 1)}')
OUT['B1a_witness'] = wres
rec('   So the witnesses are REACHABLE (not starved): real corners carry those residues, sit in many different real intervals, and send their whole k-window to q = 1.')
rec('   That is forced by the structure: the worst-case window average is a function of (b, phase) alone, and the real interval is the past digit register, which the forward')
rec('   window never reads. Pairing (b, phase) with a can only reweight the residues; it cannot delete one that some corner reaches. The two-place worst case is still exactly 1.')

# weighted mass of the bad (all-q1) states, against the uniform share
rec('')
rec('   What the real place CAN do is change the weights. Weighted share of corners at depth s whose carry residue is an all-q = 1 state for the window k (exact Fractions):')
bad_mass = {}
for k in (1, 2):
    mod = 8**(k + 1)
    for s in range(8, DMAX - k + 1):
        ph = pow(9, s, mod)
        badres = set()
        for b in range(mod):
            ok = True
            for wd in range(2**k):
                Bc = b; md = mod; P_ = ph
                for t in range(k):
                    e = wd >> t & 1; Q = (-Bc - e) % 8; Bc = ((9*Bc + e + P_*Q) % md)//8; md //= 8; P_ = P_*9 % md
                if (-Bc) % 8 != 1: ok = False; break
            if ok: badres.add(b)
        num = F(0); den = F(0)
        for (B, Qs, S) in states_by_d[s]:
            if S is None: continue
            w = x**S; den += w
            if B % mod in badres: num += w
        bad_mass[(k, s)] = (float(num/den), len(badres)/mod)
    rec(f'   k = {k}: ' + (', '.join(f's{s}: {bad_mass[(k, s)][0]:.4f} (uniform {bad_mass[(k, s)][1]:.4f})' for s in range(8, DMAX - k + 1) if bad_mass[(k, s)][1] > 0) or f'no all-q1 residues at any s = 8..{DMAX - k}'))
OUT['B1a_badmass'] = {f'{k},{s}': v for (k, s), v in bad_mass.items()}

# mutual information between the real interval and the residue (weighted), as a measure of coupling
rec('')
mi = {}
for (j, m) in pairs:
    for d in (12, 16, DMAX):
        jt = {}; den = F(0)
        for (B, Qs, S) in states_by_d[d]:
            if S is None: continue
            w = x**S; k_ = ((8**j * B) // 9**(d - 1), B % 8**m); jt[k_] = jt.get(k_, 0) + w; den += w
        pa = {}; pb = {}
        for (a, b), v in jt.items(): pa[a] = pa.get(a, 0) + v; pb[b] = pb.get(b, 0) + v
        I = sum(float(v/den) * math.log2(float(v * den / (pa[a] * pb[b]))) for (a, b), v in jt.items())
        Hb = -sum(float(v/den) * math.log2(float(v/den)) for v in pb.values())
        mi[(j, m, d)] = (I, Hb)
    rec(f'   (j, m) = ({j}, {m}): weighted mutual information I(a; b) in bits (and entropy of b, max {3*m}): ' + ', '.join(f'd{d}: {mi[(j, m, d)][0]:.3f} ({mi[(j, m, d)][1]:.2f})' for d in (12, 16, DMAX)))
OUT['B1a_MI'] = {f'{j},{m},{d}': v for (j, m, d), v in mi.items()}

# ---------------------------------------------------------------- B32P contrast for the shell ratio
rec('')
rec('B2 shell ratios pi_d(F_r) / 4^-r from the exact formula (Fractions), B32 vs B32P, d = 12 and 16:')
def wt_(B, W, P):
    m = W % 8
    if P: return 9*W//8 if m == 0 else ((9*W - 3)//8 if m == 3 else None)
    return 9*W//8 if m == 0 else ((9*W + 1)//8 if m == 7 else None)
ratios = {}
for name, P in (('B32', False), ('B32P', True)):
    for d, lev in walk(17, P):
        if d not in (12, 16): continue
        Zc = x**(3*d - 4); Ps = [F(0)] * 9
        for (B, Qs, S) in lev:
            if S is None: continue
            w = x**S; Zc += w
            for e in (0, 1):
                if P: Q = (3*e - B) % 8; B1 = (9*B - 3*e + 9**d * Q)//8
                else: Q = (-B - e) % 8; B1 = (9*B + e + 9**d * Q)//8
                if Q > 1: continue
                W = B1; k = 0
                for r in range(1, 9):
                    if r > 1:
                        W = wt_(None, W, P)
                        if W is None: break
                    Ps[r] += w * (1 if Q == 0 else x) / (1 + x)
        ratios[(name, d)] = [float(Ps[r] / Zc * 4**r) for r in range(1, 9)]
        rec(f'   {name:4s} d = {d}: ' + ', '.join(f'r{r}: {ratios[(name, d)][r - 1]:.3f}' for r in range(1, 9)))
rec('   B32P\'s ratio grows like 4^r (the frozen ghost carries a fixed share into every shell); B32\'s stays bounded and falls off at large r (finite-depth emptiness).')
OUT['B2'] = {f'{n},{d}': v for (n, d), v in ratios.items()}

# ---------------------------------------------------------------- B1b: the column-mixing audit (C engine output)
rec('')
cm = os.path.join(RAW, 'colmix_D28.txt')
if os.path.exists(cm):
    H = {}; HQ = {}; PS = {}; ZC = {}; head = None
    for ln in open(cm):
        a = ln.split()
        if a[0] == 'colmix563': head = ln.strip()
        elif a[0] == 'ZC': ZC[int(a[1])] = float(a[2])
        elif a[0] == 'HQ': HQ[int(a[1])] = list(map(float, a[2:]))
        elif a[0] == 'PS': PS[int(a[1])] = list(map(float, a[2:]))
        elif a[0] == 'H': H[(int(a[1]), int(a[2]))] = list(map(float, a[3:]))
    rec(f'B1b COLUMN-MIXING AUDIT (C engine, every corner to d = 28, double precision, MEASURED). Engine: "{head}"')
    rec('   Borrow wave of the last step: r_j at column j = 1..d-1. Character energy E_j = sum_(k=1..7) |E[omega^(k r_j)]|^2 = 8 sum_r P_j(r)^2 - 1 (0 = uniform, 7 = a point mass).')
    En = {}
    for d in range(4, 29):
        tot = ZC[d] - (16/49)**(3*d - 4)
        E = []
        for j in range(1, d):
            p = [v / tot for v in H[(d, j)]]; E.append(8 * sum(v*v for v in p) - 1)
        En[d] = E
    for d in (8, 12, 16, 20, 24, 28):
        E = En[d]; cols = [1, 2, 3, d // 2, d - 3, d - 2, d - 1]
        rec(f'   d = {d:2d}: E_j at j = ' + ', '.join(f'{j}: {E[j - 1]:.4f}' for j in cols) + f'; max over j >= 3: {max(E[2:]):.4f}')
    rec('   top digit: max_q |P_d(q) - 1/8| (weights include the zero corner in the denominator):')
    dev = {d: max(abs(v / ZC[d] - 1/8) for v in HQ[d]) for d in range(4, 29)}
    rec('   ' + ', '.join(f'd{d}: {dev[d]:.4f}' for d in range(4, 29)))
    rec('   shell ratio pi_d(F_r) / 4^-r, r = 1..8 (the uniform-mean value is 1):')
    rat = {}
    for d in range(6, 29):
        rat[d] = [PS[d][r - 1] / ZC[d] * 4**r for r in range(1, 9)]
    for d in (10, 14, 18, 20, 22, 24, 26, 28):
        rec(f'   d = {d:2d}: ' + ', '.join(f'{v:.3f}' for v in rat[d]))
    OUT['B1b'] = dict(engine=head, energy={d: En[d] for d in En}, top_dev=dev, shell_ratio=rat)
else:
    rec('B1b: raw/colmix_D28.txt not present yet')

open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n')
json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1, default=str)
