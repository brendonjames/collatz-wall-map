#!/usr/bin/env python3
"""Build 498 verify.  Writes raw/verify.txt."""
import sys, os, json, random, re
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
out = open(os.path.join(RAW, 'verify.txt'), 'w'); NP = NF = 0
def chk(label, ok):
    global NP, NF
    NP += bool(ok); NF += (not ok); s = ('PASS ' if ok else 'FAIL ') + label; print(s, flush=True); out.write(s + '\n')
E = json.load(open(os.path.join(RAW, 'E1_kin_T19_J18.json')))
chk('slot simulation: U(t) equals 443 for t = 1..19, p = 5 and 7', E['5']['okU'] and E['7']['okU'])
chk('no exact coincidence D = 0 among all word pairs j <= 14 (p = 5, 7), as the unique-digit proof says', E['5']['zero'] == 0 and E['7']['zero'] == 0)
# proof check: I_s determines the odd positions given a (unique reading), so p I_s' + 2^j (odd positions of s' plus j) != I_s
ok = True
for p in (5, 7):
    for j in range(1, 13):
        seen = {}
        for w in range(1 << j):
            I = 0; a = 0
            for pos in range(j):
                if (w >> pos) & 1: I = p * I + (1 << pos); a += 1
            if (a, I) in seen: ok = False
            seen[(a, I)] = w
chk('I_s is injective on words of fixed odd count (p = 5, 7; j <= 12): the reading that makes D = 0 impossible', ok)
# independent recheck of W* by walking residues: random ancestors x, the actual slot maps, j <= 8
rng = random.Random(498); bad = 0; tested = 0
for p in (5, 7):
    W = E[str(p)]['W']
    for j in range(2, 9):
        for a in range(1, j + 1):
            for k in range(a, min(a + 4, 20)):
                key = f'{j},{a},{k}'
                if key not in W: continue
                pk = p ** k; inv2 = pow(2, -1, pk); i = k - a
                x = rng.randrange(p ** i) if i > 0 else 0
                cnt = 0
                ws1 = [w for w in range(1 << j) if bin(w).count('1') == a]; ws0 = [w for w in range(1 << j) if bin(w).count('1') == a - 1]
                def run(w):
                    v = x
                    for pos in range(j): v = inv2 * (p * v + 1) % pk if (w >> pos) & 1 else inv2 * v % pk
                    return v
                r1 = [run(w) for w in ws1]; r0 = [run(w) for w in ws0]
                from collections import Counter
                c0 = Counter((p * c + 1) % pk for c in r0)
                cnt = sum(c0.get(c, 0) for c in r1)
                tested += 1; bad += cnt != W[key]
chk(f'W_(j,a)(p^k) from the D-identity equals a direct residue walk from a random ancestor ({tested} cells, j <= 8)', bad == 0 and tested > 100)
T = open(os.path.join(RAW, 'E1_kin_T19_J18.txt')).read()
def seg(p):
    lines = T.split(f'p = {p}: t |')[1].splitlines()[1:]; keep = []
    for l in lines:
        if not l.startswith('  '): break
        keep.append(l)
    return keep
rows = {p: seg(p) for p in (5, 7)}
def parse(l):
    f = [x.strip() for x in l.split('|')]; return int(f[0]), int(f[1]), int(f[2].split()[0]), float(f[8]), float(f[9])
ok_up = all(parse(l)[2] >= parse(l)[1] for p in (5, 7) for l in rows[p])
chk('the word-pair bound is >= the actual merge count at every t = 2..18 (p = 5, 7)', ok_up)
a5 = [parse(l)[3] for l in rows[5] if parse(l)[0] >= 10]; a7 = [parse(l)[3] for l in rows[7] if parse(l)[0] >= 10]
chk(f'word-pair bound / B469(t), t = 10..18: p = 5 in [{min(a5):.3f}, {max(a5):.3f}] <= A* = 0.8465; p = 7 in [{min(a7):.3f}, {max(a7):.3f}] <= 1', max(a5) < 0.8465 and max(a7) < 1)
m5 = re.search(r'p = 5: sup W N_k / \(C\(j,a\)C\(j,a-1\)\) = ([\d.]+)', T).group(1); m7 = re.search(r'p = 7: sup W N_k / \(C\(j,a\)C\(j,a-1\)\) = ([\d.]+)', T).group(1)
chk(f'uniform test, j <= 18: sup W N_k / (C(j,a) C(j,a-1)) = {m5} (p = 5), {m7} (p = 7)', float(m5) <= 1.001 and float(m7) <= 1.31)
# E2
D = {m: json.load(open(os.path.join(RAW, f'E2_m{m}.json'))) for m in (3, 7, 15, 31)}
chk('grace periods (every root alive at age 1 survives to age g): m = 3, 7, 15, 31 -> g = 1, 3, 4, 5', [D[m]['grace'] for m in (3, 7, 15, 31)] == [1, 3, 4, 5])
s = {m: dict((lab, row) for lab, row in D[m]['surv'].items()) for m in D}
def aP(m, a):
    row = [r for lab, rr in D[m]['surv'].items() if lab.startswith('matched') for r in rr if r[0] == a][0]; return row[3]
chk(f'matched-depth seeding (j = 96..160) keeps the excess: a*P at a = 128 is {aP(15, 128):.2f} (15) vs {aP(7, 128):.2f} (7) vs {aP(3, 128):.2f} (3)', aP(15, 128) > 1.8 * aP(7, 128) and aP(7, 128) > aP(3, 128))
ms = {m: D[m]['meansize'] for m in D}
chk(f'mean foliage size grows for 15 (a = 4: {ms[15]["4"]:.2f} -> a = 128: {ms[15]["128"]:.2f}) but not for 3 ({ms[3]["4"]:.2f} -> {ms[3]["128"]:.2f})', ms[15]['128'] > 2 * ms[15]['4'] and ms[3]['128'] < ms[3]['4'])
chk('three-generation law: the splitting great-grandchild count is fixed by (Y mod 16, m^U mod 16) on all lifts, every m', all(D[m]['law_bad'] == 0 for m in D))
chk('fair-coin three-generation mean is exactly 1 in every m^U mod 16 class, every m', all(abs(v - 1) < 1e-12 for m in D for v in D[m]['fair'].values()))
w7 = D[7]['weighted']; w15 = D[15]['weighted']
bands = [b for b in ('160', '192', '224', '256', '288') if b in w7 and b in w15]
chk('weighted three-generation means at depth 160..319: 15 is not above 7 in any band (' + ', '.join(f'{b}: {w15[b]:.4f} vs {w7[b]:.4f}' for b in bands) + ')', all(w15[b] <= w7[b] + 1e-9 for b in bands))
# lethal control: the three-generation count is NOT a function of (Y mod 8, m^U mod 8)
m = 15
def T_(y): return (m * y + 1) >> 1 if y & 1 else y >> 1
def gen3(Y, Mu):
    nodes = [(Y, Mu)]
    for g in range(3):
        nx = []
        for y, mu in nodes:
            if y & 1: continue
            for b in (0, 1): nx.append((T_(y + b * mu), mu * (m if b else 1)))
        nodes = nx
    return sum(1 for y, mu in nodes if not (y & 1))
nonconst = sum(1 for Y8 in range(0, 8, 2) for M8 in (1, 7) if len({gen3(Y8 + 8 * l, M8 + 8 * ml) for l in range(16) for ml in range(4)}) > 1)
chk(f'lethal control: (Y mod 8, m^U mod 8) does not fix the three-generation count ({nonconst} of 8 states vary)', nonconst > 0)
out.write(f'TOTAL {NP} PASS {NF} FAIL\n'); print(f'TOTAL {NP} PASS {NF} FAIL')
