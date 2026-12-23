# Build 631: all exact analysis.  Reads this folder's raw C / search outputs and the read-only tables of borrowweld595 and twocopy601.
# Writes raw/A.txt, raw/A.json (Stage A: k = 6 block multipliers and the crossover) and raw/B.txt, raw/B.json (Stage B: reachability inside
# strata 1 and 2, the joint (top digit, weight) window operator and the one-digit wall, character split of E(1 | d), E(2 | d)).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B capstone5b_631/scripts/p631.py
import os, json, gzip, math, random
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []
def rec(s): T_.append(s); print(s, flush=True)
def flush(name, obj):
    open(os.path.join(RAW, name + '.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(obj, open(os.path.join(RAW, name + '.json'), 'w'), indent=1, default=str); T_.clear()
x = F(16, 49); SM = 116; POP = [bin(i).count('1') for i in range(8)]; W1 = [16 ** p * 49 ** (3 - p) for p in range(4)]
def cfirst(s0, P):
    if P: return 1 if s0 == 1 else 3 * s0 - 3
    return 2 if s0 == 1 else 3 * s0 - 2
def load(M):
    T = {}
    for ln in gzip.open(os.path.join(ROOT, 'borrowweld595', 'raw', f'corner_{M}_D37.txt.gz'), 'rt'):
        p = ln.split()
        if p[0] == 'END': continue
        d, s0, q, S, c = map(int, p[1:]); T.setdefault(d, {}).setdefault(s0, [0] * 8)
        T[d][s0][q] += c * 16 ** S * 49 ** (SM - S)
    return T
def kfile(path):
    out = {0: {}, 1: {}}
    for ln in open(path):
        p = ln.split(); m, k = int(p[1]), int(p[3])
        out[m][k] = dict(M=int(p[7]), MB=int(p[9].split('=')[1]), Mc=int(p[10].split('=')[1]), m=int(p[12]), mB=int(p[14].split('=')[1]), mc=int(p[15].split('=')[1]))
    return out
def step(mach, B, c, e, md):
    if mach == 0: Q = (-B - e) % 8; nb = (9 * B + e + c * Q) % md
    else: Q = (3 * e - B) % 8; nb = (9 * B - 3 * e + c * Q) % md
    return Q, (nb // 8) % (md // 8)
def leafwalk(mach, B, c, k):
    """exact k-step multiplier numerator over 49^(3k) by walking all 2^k switch strings (big ints, fresh code)"""
    tot = 0
    for m in range(2 ** k):
        b, cc, S = B, c, 0
        for j in range(k):
            e = m >> j & 1
            if mach == 0: Q = (-b - e) % 8; nb = 9 * b + e + cc * Q
            else: Q = (3 * e - b) % 8; nb = 9 * b - 3 * e + cc * Q
            b = nb // 8; cc = cc * 9; S += POP[Q]       # exact integers: only b mod 8^(k-j) matters, carried exactly here
        tot += 16 ** S * 49 ** (3 * k - S)
    return tot
def column(mach, P, K):
    """independent Python DP: N_K(B, P) for every B mod 8^K at one clock P (mod 8^K)"""
    md = [8 ** j for j in range(K + 1)]; prev = [1]
    for j in range(1, K + 1):
        c = P
        for _ in range(K - j): c = c * 9
        c %= md[j]; cur = [0] * md[j]
        for B in range(md[j]):
            a = 0
            for e in (0, 1):
                Q, nb = step(mach, B, c, e, md[j])
                # B' mod 8^(j-1) needs the numerator mod 8^j
                a += W1[POP[Q]] * prev[nb % md[j - 1]]
            cur[B] = a
        prev = cur
    return prev
def energy(v):
    Z = sum(v); return F(8 * sum(a * a for a in v), Z * Z) - 1
OUTA = {}
rec('A. k = 6 BLOCK MULTIPLIERS AND THE PROPORTIONAL-TAIL CROSSOVER (x = 16/49).')
rec('   State (B mod 8^k, clock 9^s mod 8^k). N_k = (sum over the 2^k switch strings of x^(sum pop Q)) * 49^(3k), an exact integer.')
rec('   Backward DP with one-step lookahead (kstep631.c): N_k(B, c) = sum_e 16^p 49^(3-p) N_(k-1)(B\', 9c); 2^33 = 8,589,934,592 states at k = 6, 54 s / 65 s on 4 threads.')
K6 = kfile(os.path.join(RAW, 'kstep_c6.txt')); K5 = kfile(os.path.join(ROOT, 'twocopy601', 'raw', 'kstep_c.txt'))
same = all(K6[m][k] == K5[m][k] for m in (0, 1) for k in range(1, 6))
rec(f'   cross-check k = 1..5 against twocopy601/raw/kstep_c.txt (max / min numerators AND argmax / argmin states, both machines): bit-for-bit identical = {same}')
OUTA['crosscheck_601'] = same
rng = random.Random(631)
for mach, name in ((0, 'B32'), (1, 'B32P')):
    r = K6[mach][6]; md = 8 ** 6
    aM = leafwalk(mach, r['MB'], r['Mc'], 6); am = leafwalk(mach, r['mB'], r['mc'], 6)
    ok_arg = aM == r['M'] and am == r['m']
    okr = 0
    for _ in range(500):
        B = rng.randrange(md); c = pow(9, rng.randrange(2 ** 15), md); v = leafwalk(mach, B, c, 6); okr += r['m'] <= v <= r['M']
    cols = [r['Mc'], r['mc'], pow(9, rng.randrange(2 ** 15), md), pow(9, rng.randrange(2 ** 15), md)]
    colok = True; colinfo = []
    for c in cols:
        col = column(mach, c, 6); colok &= (min(col) >= r['m'] and max(col) <= r['M']); colinfo.append((c, max(col) == r['M'], min(col) == r['m']))
    colok &= colinfo[0][1] and colinfo[1][2]
    rec(f'   {name} k = 6: argmax (B = {r["MB"]}, c = {r["Mc"]}) and argmin (B = {r["mB"]}, c = {r["mc"]}) re-walked over all 64 leaves with fresh big-int code: exact match = {ok_arg}; '
        f'500 random states inside [m_6, M_6]: {okr}/500; 4 full clock columns (262,144 carries each, independent Python DP; argmax / argmin columns attain M_6 / m_6): {colok}')
    OUTA[f'{name}_k6_checks'] = dict(argmatch=ok_arg, random_in=okr, columns=colok)
rec('')
rec('   Crossover (PROVED given the tables, 601\'s argument verbatim): share(s0 | d) <= x^c(s0) Mup(d-1-s0) / (x^c(1) Mlow(d-2)), and the k-block rates give')
rec('   theta*_k = (ln mu_up - ln mu_low) / (3 ln(1/x) + ln mu_up), mu_up = M_k^(1/k), mu_low = m_k^(1/k).')
TT = {'B32': load('B32'), 'B32P': load('B32P')}
for mach, name in ((0, 'B32'), (1, 'B32P')):
    res = {}
    for k in range(1, 7):
        Mk = F(K6[mach][k]['M'], 49 ** (3 * k)); mk = F(K6[mach][k]['m'], 49 ** (3 * k))
        lM = math.log(Mk) / k; lm = math.log(mk) / k; th = (lM - lm) / (3 * math.log(1 / x) + lM)
        res[k] = dict(Mroot=math.exp(lM), mroot=math.exp(lm), theta=th)
        rec(f'   {name} k = {k}: M_k^(1/k) = {math.exp(lM):.6f}, m_k^(1/k) = {math.exp(lm):.6f}, theta*_k = {th:.5f}, alpha = 1 - theta* = {1 - th:.5f}')
    OUTA[name] = res
    # exact theorem check at theta = 1/2 (k = 6, B32) / 2/5 (B32P) against the tables d = 10..37
    th = F(1, 2) if mach == 0 else F(2, 5)
    M1 = F(K6[mach][1]['M'], 49 ** 3); m1 = F(K6[mach][1]['m'], 49 ** 3); M6 = F(K6[mach][6]['M'], 49 ** 18); m6 = F(K6[mach][6]['m'], 49 ** 18)
    T = TT[name]; ok = True; rows = []
    for d in range(10, 38):
        Z = sum(sum(v) for v in T[d].values()); cut = (th * d).__floor__()
        share = F(sum(sum(v) for s0, v in T[d].items() if s0 > cut), Z)
        Zlow = x ** cfirst(1, mach) * m6 ** ((d - 2) // 6) * m1 ** ((d - 2) % 6)
        bnd = sum(x ** cfirst(s0, mach) * M6 ** ((d - 1 - s0) // 6) * M1 ** ((d - 1 - s0) % 6) for s0 in range(cut + 1, d)) / Zlow
        # the stratum weights themselves under their block bound, and Z_d over its lower bound
        for s0, v in T[d].items():
            ok &= F(sum(v), 49 ** SM) <= x ** cfirst(s0, mach) * M6 ** ((d - 1 - s0) // 6) * M1 ** ((d - 1 - s0) % 6)
        ok &= F(Z, 49 ** SM) >= Zlow and share <= bnd; rows.append((d, float(share), float(bnd)))
    lM = math.log(M6) / 6; lm = math.log(m6) / 6; rate = float(th) * (3 * math.log(1 / x) + lM) - (lM - lm)
    rec(f'   {name}: theorem inequalities at theta = {th} with k = 6 blocks hold exactly at every d = 10..37 (stratum weights, Z_d lower bound, tail share): {ok}; '
        f'the bound decays like exp(-{rate:.5f} d)')
    for d, s, b in rows:
        if d in (12, 24, 37): rec(f'      d = {d}: exact tail share {s:.3e} <= bound {b:.3e}; every kept stratum runs >= {d - 1 - int(float(th) * d)} wave steps')
    OUTA[name]['check_theta'] = dict(theta=str(th), ok=ok, rate=rate)
t6 = OUTA['B32'][6]['theta']
rec(f'   HEADLINE: theta*_6 = {t6:.5f} on B32, below 1/2 (B32P control: {OUTA["B32P"][6]["theta"]:.5f}). A proportional cut at d/2 has an exponentially vanishing tail,')
rec('   and every kept stratum runs at least half the depth (d/2 - 1 wave steps). The argmax state is again B = 8^6 - 1 (the all-7 register).')
OUTA['theta6'] = t6
flush('A', OUTA)
# ======================= B
OUTB = {}
rec('B1. REACHABILITY INSIDE ONE STRATUM (reach631.c, exact u128 carries, every word of the stratum, d = 2..33).')
rec('   stratum 1: e_1 = 1, start register B_2 = 8 = (8)_9;  stratum 2: e_1 = 0, e_2 = 1, B_3 = 71 = (7, 8)_9.  N_d(m) = number of residues B_d mod 8^m reached.')
reach = {}
for name in ('B32', 'B32P'):
    for st in (1, 2):
        tab = {}
        for ln in open(os.path.join(RAW, f'reach_{name}_s{st}.txt')):
            p = ln.split(); d = int(p[5]); tab[d] = {int(p[i][1:]): int(p[i + 1].split('/')[0]) for i in range(6, len(p), 2)}
        full = {}
        for m in range(1, 10):
            ds = [d for d in sorted(tab) if tab[d][m] == 8 ** m]
            if ds:
                f0 = ds[0]; stays = all(tab[d][m] == 8 ** m for d in tab if d >= f0); full[m] = (f0, stays)
        reach[(name, st)] = full
        rec(f'   {name} stratum {st}: first depth d with ALL 8^m residues reached (and still all at every later d <= 33): ' +
            ', '.join(f'm={m}: d={f0}{"" if s else " (not persistent!)"}' for m, (f0, s) in sorted(full.items())))
OUTB['reach'] = {f'{a}_s{b}': v for (a, b), v in reach.items()}
rec('   Every stratum, both machines: residues mod 8^m are all reached from about d = 3m + 7 on (m = 2..8 to d = 33), and stay reached. The forced first switch')
rec('   (one or two fixed bits) costs nothing: a stratum is the whole cube shifted by one or two columns. (COMPUTER-ASSISTED, d <= 33; the all-d surjection is OPEN.)')
rec('')
rec('   Explicit in-stratum switch words reaching a one-digit window state (all 2^k leaves of the next k steps on one top digit, E_k = 7):')
wit = {}
for k in range(1, 7):
    for st in (1, 2):
        w = json.load(open(os.path.join(RAW, f'witness_k{k}_s{st}.json'))); word = [int(ch) for ch in w['word']]
        # fresh exact re-walk
        B = 0; p9 = 9
        for s in range(1, len(word) + 1):
            e = word[s - 1]; Q = (-B - e) % 8; num = 9 * B + e + p9 * Q; assert num % 8 == 0; B = num // 8; p9 *= 9
        s = len(word) + 1; first = word.index(1) + 1; leaves = set()
        for m in range(2 ** k):
            b = B; pp = pow(9, s)
            for j in range(k):
                e = m >> j & 1; Q = (-b - e) % 8; b = (9 * b + e + pp * Q) // 8; pp *= 9
            leaves.add((-b) % 8)
        ok = first == st and len(leaves) == 1 and B % 8 ** (k + 1) == w['carry_mod'] and pow(9, s, 8 ** (k + 1)) == w['phase']
        wit[(k, st)] = ok
        rec(f'      k = {k}, stratum {st}: word of {len(word)} switches (first switch at step {first}), window at step s = {s} (9^s = {w["phase"]} mod 8^{k+1}), '
            f'carry B_s = {w["carry_mod"]} mod 8^{k+1}: all {2 ** k} leaves -> q = {sorted(leaves)}: {ok}')
OUTB['witness'] = {f'k{k}_s{st}': v for (k, st), v in wit.items()}
rec('   So the one-digit window states are reachable INSIDE stratum 1 and INSIDE stratum 2 for every k = 1..6 (PROVED by explicit words, re-walked here).')
rec('')
rec('B2. THE JOINT (TOP DIGIT, WEIGHT) k-STEP WINDOW OPERATOR. v_k(q) = sum of x^(sum pop Q) over the leaves ending at q, E_k = 8 sum (v_k(q)/W_k)^2 - 1.')
od = {n: json.load(open(os.path.join(RAW, f'onedigit_{n}.json'))) for n in ('B32', 'B32P')}
for n in ('B32', 'B32P'):
    c = od[n]['counts']
    rec(f'   {n}: one-digit states (E_k = 7 exactly) by k: ' + ', '.join(f'k={k}: {c[k]}' for k in sorted(c, key=int)) + '   (exact backward lifting, onedigit631.py)')
rec('   Lifting theorem (PROVED): a state is one-digit at length k iff both of its children are one-digit at length k - 1 with the same digit. So once a level is empty,')
rec('   every longer level is empty. B32: the one-digit wall stands for k = 1..6 (64, 440, 2736, 15408, 64944, 51896 states) and DIES at k = 7. B32P: dies at k = 3.')
rec('   The C kernel joint631.c (mask mode, every state) agrees at k = 1..5: 64 / 440 / 2736 / 15408 / 64944 on B32, 64 / 168 / 0 / 0 / 0 on B32P; Build 562\'s q = 1 counts 8, 55, 342 reappear.')
OUTB['onedigit'] = {n: od[n]['counts'] for n in od}
rec('   Monotone theorem (PROVED): the parent\'s normalized law is a convex combination of its two children\'s laws, and 8 sum P^2 - 1 is convex,')
rec('   so E_k(parent) <= max(E_(k-1)(child 0), E_(k-1)(child 1)); hence maxE_k is non-increasing in k.')
bm = {n: json.load(open(os.path.join(RAW, f'beam_{n}.json'))) for n in ('B32', 'B32P')}
for n in bm: rec(f'      checked on 900 random states k = 2..7 ({n}): violations {bm[n]["monotone"]["violations"]}')
en = {}
for ln in open(os.path.join(RAW, 'energy_k1_4.txt')):
    p = ln.split(); en[(int(p[2]), int(p[4]))] = (float(p[14]), p[16], float(p[18]), p[20])
for fn in ('energy_B32_k5.txt', 'energy_B32P_k5.txt'):
    fp = os.path.join(RAW, fn)
    if os.path.exists(fp):
        for ln in open(fp):
            if ln.startswith('energy'): p = ln.split(); en[(int(p[2]), int(p[4]))] = (float(p[14]), p[16], float(p[18]), p[20])
rec('   Exhaustive max / min window energy over EVERY state (joint631.c energy mode; long double ranking, extremes re-checked exactly below):')
def wvec(mach, B, P, k):
    v = [0] * 8
    for msk in range(2 ** k):
        b, c, S = B, P, 0
        for j in range(k):
            e = msk >> j & 1
            if mach == 0: Q = (-b - e) % 8; b = (9 * b + e + c * Q) // 8
            else: Q = (3 * e - b) % 8; b = (9 * b - 3 * e + c * Q) // 8
            c *= 9; S += POP[Q]
        v[(-b) % 8] += 16 ** S * 49 ** (3 * k - S)
    return v
exact_ok = True
for (m, k), v in sorted(en.items()):
    st = lambda t: tuple(int(a.split('=')[1]) for a in t.strip('()').split(','))
    PM, BM = st(v[1]); Pm, Bm = st(v[3]); EM = energy(wvec(m, BM, PM, k)); Em = energy(wvec(m, Bm, Pm, k))
    exact_ok &= abs(float(EM) - v[0]) < 1e-9 and abs(float(Em) - v[2]) < 1e-9
    rec(f'      {"B32 " if m == 0 else "B32P"} k = {k}: max E_k = {v[0]:.12f} at {v[1]} (exact: {"7" if EM == 7 else f"{float(EM):.12f}"}), min E_k = {v[2]:.3e} at {v[3]} (exact: {Em if Em == 0 else float(Em)})')
rec(f'   extremes re-walked leaf by leaf with exact integers: agree = {exact_ok}. A window state with E_k = 0 EXACTLY (a perfectly uniform top digit) exists from k = 4 on.')
OUTB['energy_exact_ok'] = exact_ok
OUTB['energy_exhaustive'] = {f'{m}_{k}': v for (m, k), v in en.items()}
rec('   Past the one-digit wall, an exact backward beam (parents of the best states, every window walked leaf by leaf with exact integers) gives explicit states with:')
for n in bm:
    rec(f'      {n}: ' + ', '.join(f'k={k}: E_k >= {v["Ef"]:.6f}' for k, v in sorted(bm[n]['beam'].items(), key=lambda t: int(t[0]))))
OUTB['beam'] = {n: {k: v['Ef'] for k, v in bm[n]['beam'].items()} for n in bm}
rec('   READING: on B32 the worst window stays at E_k >= 6.9997 through k = 10 (no worst-case contraction at all), while on B32P it slides to 6.68.')
rec('   The worst-case window ranks the machines BACKWARDS: the ghost machine (true E(1 | d) = 3.8..5.8 at every d) looks better mixed than B32')
rec('   (true E(1 | d) = 3.2e-4 at d = 37). A bounded-memory worst-case operator cannot see the thing that separates them.')
rec('')
rec('B3. EXACT CHARACTER SPLIT OF THE SHALLOW-STRATUM ENERGIES, d = 2..37 (from borrowweld595\'s corner tables).')
rec('   E = 8 sum P^2 - 1 = sum_(h=1..7) |P^(h)|^2 split exactly into three rational groups: odd h {1,3,5,7} = 4 sum_q P_q (P_q - P_(q+4)),')
rec('   h = 4 = (sum_q (-1)^q P_q)^2 (parity of q), h in {2, 6} = 2 sum_(q,q\') P_q P_q\' cos(pi (q - q\')/2).')
def groups(v):
    Z = sum(v); P = [F(a, Z) for a in v]
    odd = 4 * sum(P[q] * (P[q] - P[(q + 4) % 8]) for q in range(8))
    h4 = sum(P[q] * (1 if q % 2 == 0 else -1) for q in range(8)) ** 2
    cs = {0: 1, 1: 0, 2: -1, 3: 0}
    h26 = 2 * sum(P[q] * P[r] * cs[(q - r) % 4] for q in range(8) for r in range(8))
    return odd, h4, h26
prof = {}; okg = True
for name in ('B32', 'B32P'):
    T = TT[name]; prof[name] = {}
    for d in range(2, 38):
        row = {}
        full = [sum(T[d][s][q] for s in T[d]) for q in range(8)]
        for key, v in (('E1', T[d].get(1)), ('E2', T[d].get(2)), ('E3', T[d].get(3)), ('Ed', full)):
            if v is None or sum(v) == 0: continue
            E = energy(v); g = groups(v); okg &= (sum(g) == E); row[key] = (E, g)
        prof[name][d] = row
rec(f'   identity odd + h4 + h26 = E checked exactly for E(1|d), E(2|d), E(3|d), E_d at every d, both machines: {okg}')
for name in ('B32', 'B32P'):
    rec(f'   {name}:   d |   E(1|d)    odd-h share  h=4 share  h=2,6 share |   E(2|d)    odd   h=4   h=2,6 |   E_d')
    for d in (8, 12, 16, 20, 24, 28, 32, 34, 35, 36, 37):
        r = prof[name][d]
        def sh(key):
            E, g = r[key]; return (float(E),) + tuple(float(a / E) if E else 0.0 for a in g)
        a = sh('E1'); b = sh('E2') if 'E2' in r else (0, 0, 0, 0)
        rec(f'      {d:2d} | {a[0]:.3e}   {a[1]:6.3f}     {a[2]:6.3f}     {a[3]:6.3f}     | {b[0]:.3e} {b[1]:5.2f} {b[2]:5.2f} {b[3]:5.2f} | {float(r["Ed"][0]):.3e}')
# decay rates: least-squares slope of ln(group) vs d over d = 16..37 for B32 stratum 1 and 2
def slope(name, key, gi):
    pts = []
    for d in range(16, 38):
        r = prof[name][d].get(key)
        if r is None: continue
        val = float(r[1][gi]) if gi is not None else float(r[0])
        if val > 0: pts.append((d, math.log(val)))
    n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    return sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
rates = {}
for name in ('B32', 'B32P'):
    for key in ('E1', 'E2'):
        s_all = slope(name, key, None); s_odd = slope(name, key, 0); s4 = slope(name, key, 1); s26 = slope(name, key, 2)
        rates[f'{name}_{key}'] = dict(total=s_all, odd=s_odd, h4=s4, h26=s26)
        rec(f'   {name} {key}: fitted decay per unit depth over d = 16..37 (ln-slope, MEASURED): total {s_all:+.4f}, odd h {s_odd:+.4f}, h = 4 {s4:+.4f}, h = 2,6 {s26:+.4f}'
            f'  (x{math.exp(s_all):.3f} per column)')
OUTB['char'] = {n: {d: {k: (str(v[0]), [str(a) for a in v[1]]) for k, v in r.items()} for d, r in prof[n].items()} for n in prof}
OUTB['rates'] = rates; OUTB['char_identity'] = okg
flush('B', OUTB)
