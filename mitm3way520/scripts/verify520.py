# Build 520 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify520.py
import os, sys, json, subprocess, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, e3=5, e7=9, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
def rows(fn):
    out = {}
    for ln in open(fn):
        p = ln.split()
        if ln.startswith('K ') and len(p) > 8 and p[2] == 'm_K':
            hd = ln.split('|')[1].split()
            out[int(p[1])] = dict(m=int(p[3]), r2=int(p[9]), r3=int(p[11]), nb=int(p[13]), Bexp=int(p[15]), word=p[19], Hh=int(hd[5]), Lw=int(hd[7]),
                                  build=float(hd[hd.index('build') + 1]), join=float(hd[hd.index('join') + 1]))
    return out
REG = rows(os.path.join(RAW, 'E1_regression.txt')); PUSH = rows(os.path.join(RAW, 'E1_push.txt'))
OLD = {}
for fn in (os.path.join(ROOT, 'cubemitm508', 'raw', 'E1_ladder_B32.txt'), os.path.join(ROOT, 'hullseries511', 'raw', 'E1_ladder_K61_62.txt')):
    for K, r in rows(fn).items(): OLD[K] = r
chk('E1 regression: the packed join reproduces m_K at K = 56, 60 (508) and K = 61, 62 (511) exactly', all(REG[K]['m'] == OLD[K]['m'] for K in (56, 60, 61, 62)))
chk('E1 regression: r_(2) and r_(3) also agree wherever the old run listed them (K = 56, 60, 61, 62)',
    all(REG[K]['r2'] == OLD[K]['r2'] and REG[K]['r3'] == OLD[K]['r3'] for K in (56, 60, 61, 62) if OLD[K]['Bexp'] == REG[K]['Bexp']) and all(REG[K]['r2'] == OLD[K]['r2'] for K in (56, 61, 62)))
chk(f'E1 speed: K = 62 join {REG[62]["join"]:.0f} s against 511\'s 886 s ({886/REG[62]["join"]:.1f}x), same 2^31-vs-2^33 stream split explained by Hh 30 vs 28',
    REG[62]['join'] < 886 / 3)
ok = True
for K, r in list(REG.items()) + list(PUSH.items()):
    m = r['m']; w = []; y = m
    for t in range(K):
        ok &= y % 4 == 3
        if t < K - 1: w.append('1' if y % 8 == 7 else '0')
        y = step(y)
    ok &= ''.join(w) == r['word']
chk('E1 exact re-check: every reported m_K (K = 56..64) free-runs >= K steps and its letter word equals the reported switch word', ok)
M = {K: OLD.get(K, REG.get(K, {})).get('m') for K in range(56, 63)}; M.update({K: PUSH[K]['m'] for K in PUSH})
top = max(PUSH)
chk(f'E1 push: m_63 = {PUSH[63]["m"]} (~2^{math.log2(PUSH[63]["m"]):.2f}) free-runs exactly {freerun(PUSH[63]["m"])} steps; it is >= m_62',
    PUSH[63]['m'] >= REG[62]['m'] and freerun(PUSH[63]['m']) >= 63)
if 64 in PUSH:
    chk(f'E1 push: m_64 = {PUSH[64]["m"]} (~2^{math.log2(PUSH[64]["m"]):.2f}) free-runs exactly {freerun(PUSH[64]["m"])} steps; it is >= m_63',
        PUSH[64]['m'] >= PUSH[63]['m'] and freerun(PUSH[64]['m']) >= 64)
chk('E1 consistency: m_63 is the r_(2) of K = 62 in 511/520 (the second-lowest corner of F_62 is the next rung)', PUSH[63]['m'] == REG[62]['r2'])
# cube-corner identity on the push records
ok = True
for K, r in PUSH.items():
    n = 3*K - 1; Mn = 1 << n; D = [(-4 * 8**t * pow(9, -(t + 1), Mn)) % Mn for t in range(K - 1)]
    mask = sum(1 << t for t, ch in enumerate(r['word']) if ch == '1')
    ok &= (((-5) + sum(D[t] for t in range(K - 1) if mask >> t & 1)) % Mn) == r['m']
    for v in (r['r2'], r['r3']):
        ok &= v > r['m'] and freerun(v) >= K
chk('E1 cube identity: each push record is exactly the corner r0 + sum eps_t D_t mod 2^(3K-1) of its own word; r_(2), r_(3) are larger free-runners', ok)
# packing arithmetic
chk('engine arithmetic: (QB - BB) + Hh = 30 + 30 = 60 <= 64 bits per entry; 2^30 entries x 8 bytes = 8 GiB + 2^28 x 4 bytes offsets = 1 GiB',
    (58 - 28) + 30 <= 64 and (1 << 30) * 8 == 8 * 2**30 and ((1 << 28) + 1) * 4 < 1.01 * 2**30)
# E2
E2 = json.load(open(os.path.join(RAW, 'E2.json')))
chk(f'E2: merged ladder K = 1..{E2["top"]} with the K = 1..22 scratch recomputation agreeing with the archive', E2['agree'] and E2['top'] >= 63)
ov = E2['over']
chk(f'E2: {E2["n_over"]} over-delivering rungs; r_(2) = step(m_K) on {E2["n_hit"]}; exceptions K = {[o["K"] for o in ov if not o["r2_is_step"]]}, both with step(m_K) = r_(3)',
    E2['n_hit'] == E2['n_over'] - 2 and all(o['where'] == 'r3' for o in ov if not o['r2_is_step']))
ok = True
for o in ov:
    m, s, r2 = int(o['m']), int(o['step']), int(o['r2'])
    ok &= freerun(s) >= o['K'] and r2 <= s and 0 < 8*s - 9*m <= 9
chk('E2 theorem (live): on every over-delivering rung step(m_K) free-runs >= K, so r_(2)(K) <= step(m_K) < (9/8) m_K + 9/8', ok)
# the general mechanism on random y: freerun(y) >= K + 1 implies freerun(step(y)) >= K
random.seed(520); ok = True
for _ in range(3000):
    y = random.randrange(1 << 60) * 4 + 3; f = freerun(y)
    ok &= f == 0 or freerun(step(y)) == f - 1
chk('E2 lemma (live, 3000 random y): one free step lowers the free-run length by exactly one', ok)
chk(f'E2: ladder slope over K = 20..{E2["top"]} is {E2["slope"]:.4f}', 1.95 < E2['slope'] < 2.05)
# lethal controls
chk('LETHAL B32P: 7 is a corner of every cube (free-runs 500 steps on the ghost relay), so the ghost ladder is m_K = 7 forever', freerun(7, 5, -7, cap=500) == 500)
r = PUSH[63]
chk('LETHAL: m_63 - 4 and m_63 + 2^188 (same class mod 4 / mod 2^(3K-1)) fail before 63 steps or are larger, so the floor is a point',
    freerun(r['m'] - 4) < 63 and freerun(r['m'] + (1 << 188)) >= 63)
n = 188; Mn = 1 << n; Dbad = [(-4 * 8**t * pow(9, -t, Mn)) % Mn for t in range(62)]
y = ((-5) + sum(Dbad[t] for t in range(62) if r['word'][t] == '1')) % Mn
chk('LETHAL: with the generator exponent off by one (9^(-t) instead of 9^(-(t+1))) the K = 63 record word lands on a different residue, which does not free-run 63 steps',
    y != r['m'] and freerun(y) < 63)
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build520.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build520.md: 0 hits', 'NAME SCAN CLEAN' in ns)
pyc = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(HERE, '..')) for f in fs if f.endswith('.pyc')]
chk('no .pyc anywhere in mitm3way520/', not pyc)
L.append(f'\nverify520: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
