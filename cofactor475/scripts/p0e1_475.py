# Build 475 P0/E1: exact checks of the class formula, the sibling-digit law, the refund bracket, the switch cofactor law,
# and the zero-digit independence statistics read from the C tree dumps.  Run: python3 -I -B scripts/p0e1_475.py
import json, math, re, sys, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
REL = {'B32 (+5,+9)': (5, 9), 'gap12 (+5,+17)': (5, 17)}
def step(y, e3, e7): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freelen(y, e3, e7, cap):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
def tree(e3, e7, KM):
    """level k -> list of (r, word) ; word = letters of steps 0..k-2 (0 = L, 1 = L'), digit path"""
    lev = {1: [(3, (), ())]}
    for k in range(1, KM):
        nxt = []; mod = 1 << (3*k - 1)
        for r, w, dg in lev[k]:
            ch = []
            for a in range(8):
                y = r + a*mod
                if freelen(y, e3, e7, k + 1) == k + 1:
                    t = y
                    for _ in range(k - 1): t = step(t, e3, e7)
                    ch.append((y, w + ((1 if t % 8 == 7 else 0),), dg + (a,)))
            assert len(ch) == 2
            nxt += ch
        lev[k + 1] = nxt
    return lev
out = []; res = {}
def P(*a):
    s = ' '.join(str(x) for x in a); out.append(s); print(s)
P('Build 475 P0/E1 exact checks'); P('=' * 60)
ok_all = True
for name, (e3, e7) in REL.items():
    delta = ((e7 - e3)//4) % 8
    lev = tree(e3, e7, 14)
    bij = form = sib = brk = 0; tot = 0
    for K in range(2, 15):
        words = set(); inv = pow(9, -(K - 1), 1 << (3*K - 1))
        for r, w, dg in lev[K]:
            tot += 1; words.add(w)
            Cw = 0  # 8^(K-1) y_(K-1) = 9^(K-1) y_0 + C_w
            for t, l in enumerate(w): Cw = 9*Cw + (e7 if l else e3) * 8**t
            rr = (inv * (3 * 8**(K - 1) - Cw)) % (1 << (3*K - 1))
            form += (rr == r)
            # refund bracket: s = terminal zero-digit streak; r < 2^(3(K-s)-1) and (s < K-1 => r >= 2^(3(K-s)-4))
            s = 0
            for a in reversed(dg):
                if a == 0: s += 1
                else: break
            j = K - s
            brk += (r < (1 << (3*j - 1))) and (j == 1 or r >= (1 << (3*j - 4)))
        bij += (len(words) == 2**(K - 1))
        # sibling law: children of each node differ by delta in digit and differ in letter
        for i in range(0, len(lev[K]), 2):
            (r1, w1, d1), (r2, w2, d2) = lev[K][i], lev[K][i + 1]
            sib += ((d2[-1] - d1[-1]) % 8 in (delta, (-delta) % 8)) and w1[-1] != w2[-1]
    n_sib = sum(len(lev[K])//2 for K in range(2, 15))
    P(f'{name}: delta=(e7-e3)/4 mod 8 = {delta}')
    P(f'  bijection words<->classes K=2..14: {bij}/13')
    P(f'  closed form r_w = 9^-(K-1)(3*8^(K-1) - C_w) mod 2^(3K-1): {form}/{tot}')
    P(f'  sibling law (digits differ by +-delta, letters differ): {sib}/{n_sib}')
    P(f'  refund bracket 2^(3j-4) <= r_w < 2^(3j-1), j = K - (terminal zero streak): {brk}/{tot}')
    ok_all &= bij == 13 and form == tot and sib == n_sib and brk == tot
    res[name] = dict(delta=delta, bij=bij, form=[form, tot], sib=[sib, n_sib], brk=[brk, tot])
# switch cofactor law on ladder records
def runs_of(y, e3, e7, K):
    """letters of the first K steps and the cofactor checks"""
    let = []; t = y
    for _ in range(K): let.append(1 if t % 8 == 7 else 0); t = step(t, e3, e7)
    R = []
    for l in let:
        if R and R[-1][0] == l: R[-1][1] += 1
        else: R.append([l, 1])
    return let, R
def v2(x):
    x = abs(x); v = 0
    while x % 2 == 0: x //= 2; v += 1
    return v
def cofactor_check(y, e3, e7, K):
    let, R = runs_of(y, e3, e7, K)
    e = {0: e3, 1: e7}; cur = y; ok = 0; nsw = 0; vals = []
    for i, (l, ln) in enumerate(R[:-1]):
        g = cur + e[l]; assert g % (4 * 8**ln) == 0
        u = g // (4 * 8**ln); assert u % 2 == 1
        d = (e[R[i + 1][0]] - e[l]) // 4
        X = 9**ln * u + d
        nsw += 1; last = (i == len(R) - 2)
        ok += (v2(X) >= 3 * R[i + 1][1] - 2) if last else (v2(X) == 3 * R[i + 1][1]); vals.append((ln, v2(X)))
        cur = 9**ln * 4 * u - e[l]
    return ok, nsw, len(R), vals
def load(path):
    d = {}
    for line in open(path):
        m = re.match(r'K (\d+) m_K (\d+)', line)
        if m: d[int(m.group(1))] = int(m.group(2))
    return d
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'freecarry447', 'raw')
src447 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'freecarry447', 'raw')
if not os.path.isdir(src447): src447 = '/mnt/project-files/freecarry447/raw'
L59 = {}; L59.update(load(src447 + '/E1_ladder_K1_34.txt')); L59.update(load(src447 + '/E1_ladder_K35plus.txt'))
L517 = load(os.path.join(OUT, 'E2_ladder_517.txt'))
P(''); P('Switch cofactor law: for every non-final run, y_i + e = 4*8^l*u (u odd) and v2(9^l u + (e\'-e)/4) = 3*(next run length); into the final (cut) run: v2 >= 3*len - 2')
for name, (e3, e7), LD in [('B32 (+5,+9)', (5, 9), L59), ('gap12 (+5,+17)', (5, 17), L517)]:
    okt = nt = 0; swr = []
    for K, m in sorted(LD.items()):
        if K < 2: continue
        ok, ns, nr, vals = cofactor_check(m, e3, e7, K); okt += ok; nt += ns; swr.append((nr - 1) / K)
    P(f'  {name}: {okt}/{nt} switches obey the law over records K=2..{max(LD)}; mean switches/step {sum(swr)/len(swr):.3f}')
    res[name]['cofactor'] = [okt, nt]; ok_all &= okt == nt
# zero digit statistics from the C dumps
P(''); P('Zero-digit (Archimedean refund) statistics, all levels k = 8..22 pooled (from raw/E1_tree_*.txt)')
for name, f in [('B32 (+5,+9)', 'E1_tree_59.txt'), ('gap12 (+5,+17)', 'E1_tree_517.txt')]:
    zz = zp = sz = s = nz = n = 0; refmax = {}
    for line in open(os.path.join(OUT, f)):
        k = int(line.split()[1]); refmax[k] = float(re.search(r'refmax (\S+)', line).group(1))
        m = re.search(r'\((\d+)/(\d+)\) Pzero\|switch (\S+) Pzero\|stay (\S+)', line)
        if m and k >= 8:
            zz += int(m.group(1)); zp += int(m.group(2))
            nodes = int(re.search(r'nodes (\d+)', line).group(1))
            pz = float(re.search(r'Pzero (\S+)', line).group(1)); nz += pz * nodes; n += nodes
    p = zz / zp; se = math.sqrt(0.25 * 0.75 / zp)
    P(f'  {name}: P(zero child | parent digit 0) = {zz}/{zp} = {p:.5f}  (1/4 +- {se:.5f}, z = {(p - .25)/se:+.2f});  P(zero child) = {nz/n:.5f}')
    P('    max refund 3K-1-log2(m_K) by K: ' + ' '.join(f'{k}:{refmax[k]:.2f}' for k in sorted(refmax) if k >= 10))
    res[name]['Pzz'] = [zz, zp, p]; res[name]['refmax'] = refmax
P(''); P('ALL EXACT CHECKS PASS' if ok_all else 'FAILURE')
open(os.path.join(OUT, 'P0_E1.txt'), 'w').write('\n'.join(out) + '\n')
json.dump(res, open(os.path.join(OUT, 'P0_E1.json'), 'w'), indent=1)
