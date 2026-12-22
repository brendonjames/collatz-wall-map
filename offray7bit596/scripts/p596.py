# Build 596 analysis (exact integers).
#   Part A: the seven-bit weight-3 audit (census re-derived from scratch for trit exponents <= 60; stage ledger of 528/550/581).
#   Part B: the lone 47 at L = 120: 576's 34 finished classes + this build's resume of the other 98; the off-ray ledger after the kill.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B offray7bit596/scripts/p596.py  -> raw/A.txt, raw/A.json, raw/B.txt, raw/B.json
import os, json, gzip, math, re
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []
def rec(s): T_.append(s); print(s, flush=True)
def flush(name, obj):
    open(os.path.join(RAW, name + '.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(obj, open(os.path.join(RAW, name + '.json'), 'w'), indent=1); T_.clear()
pop = lambda n: bin(n).count('1')
# ---------------- Part A
def partA():
    OUT = {}
    rec('A. SEVEN-BIT WEIGHT 3: 1 + 2^f + ... + 2^k = 3^a + 3^b + 3^c (seven distinct bits, 0 <= a <= b <= c). Audit of what is closed.')
    sols = []
    for c in range(0, 61):
        for b in range(0, c + 1):
            for a in range(0, b + 1):
                N = 3**a + 3**b + 3**c
                if pop(N) == 7 and N % 2 == 1: sols.append((N, a, b, c))
    sols.sort()
    a0 = [s for s in sols if s[1] == 0]; a1 = [s for s in sols if s[1] >= 1]
    rec(f'A1 fresh census over every trit triple with c <= 60 (no pins, no sieve): {len(sols)} solutions, {len(a0)} with a = 0 and {len(a1)} with a >= 1;')
    rec(f'   largest N = {sols[-1][0]} = 3^{sols[-1][1]} + 3^{sols[-1][2]} + 3^{sols[-1][3]}, top bit {sols[-1][0].bit_length() - 1}; largest trit exponent {max(s[3] for s in sols)}')
    cen = [l for l in open(os.path.join(ROOT, 'sevenbitw3_528', 'raw', 'P0_census.txt'))]
    nums = sorted(set(int(m.group(1)) for l in cen for m in [re.match(r'\s+(\d+) = 1 \+', l)] if m))
    rec(f'   528 census file: {len(nums)} distinct values parsed; equal to the fresh list: {nums == [s[0] for s in sols]}')
    OUT['census'] = [list(s) for s in sols]; OUT['n'] = len(sols); OUT['n_a0'] = len(a0); OUT['n_a1'] = len(a1); OUT['match528'] = nums == [s[0] for s in sols]
    rec('A2 the ledger (read from the archived reports, exact statements):')
    led = [('a = 0, every stage A..F + box', '550', 'CLOSED: exactly the 18 census values with a = 0 (COMPUTER-ASSISTED)'),
           ('a >= 1, stage A (six free bits >= 18)', '550', 'dead (COMPUTER-ASSISTED)'),
           ('a >= 1, stage B (five free bits >= 18, f <= 17)', '581', 'dead (COMPUTER-ASSISTED)'),
           ('a >= 1, stage C (four free bits, f < g <= 17), 136 slices', '-', 'OPEN, never run'),
           ('a >= 1, stage D (three free bits), 680 slices', '-', 'OPEN'),
           ('a >= 1, stage E (two free bits), 2,380 slices', '-', 'OPEN'),
           ('a >= 1, stage F (one free bit), 6,188 slices', '-', 'OPEN'),
           ('a >= 1, box (every bit <= 17)', '528', 'inside the k <= 220 census: 39 values')]
    for a, b, c in led: rec(f'   {a:58s} [{b:>3s}]  {c}')
    OUT['ledger'] = led
    rec(f'A3 so the closed statement would list {len(sols)} values (18 + 39), not 18: the a >= 1 branch has 39 census solutions of its own.')
    rec('   Seven-bit weight 3 across N^9 is NOT closed: four of the six a >= 1 stages (C, D, E, F) have never been run.')
    flush('A', OUT)
# ---------------- Part B
def partB():
    OUT = {}
    cls = {}
    for l in open(os.path.join(ROOT, 'offray47_576', 'raw', 'classes120.txt')):
        p = l.split(); cls[int(p[0])] = p
    def kills(fn):
        out = {}
        for l in open(fn):
            if l.startswith('CLASS'):
                p = l.split(); out[int(p[1])] = dict(values=int(p[3]), surv=int(p[5]), minb=int(p[7]), sec=float(p[9]))
        return out
    k576 = kills(os.path.join(ROOT, 'offray47_576', 'raw', 'kill120.txt'))
    kunc = kills(os.path.join(RAW, 'kill120_resume_uncapped_part.txt'))      # first 3 classes, plain digit sum (exact least bound)
    k596 = dict(kunc); k596.update(kills(os.path.join(RAW, 'kill120_resume.txt')))   # the other 95, capped digit sum (576's build, -DEARLY=1)
    kreg = kills(os.path.join(RAW, 'kill120_regress.txt'))
    kregu = kills(os.path.join(RAW, 'kill120_regress_uncapped.txt'))
    rec('B. THE LONE 47 AT L = 120 (KILL mode of offray576.c, unchanged, threshold 48).')
    rec(f'B1 regression: class 832431350654 re-run here: {kreg}; 576 recorded {k576.get(832431350654)}')
    regok = all(kreg[c]['surv'] == k576[c]['surv'] and kreg[c]['minb'] == k576[c]['minb'] and kreg[c]['values'] == k576[c]['values'] for c in kreg) and len(kreg) == 1
    rec(f'   the same class with the plain (uncapped) digit sum: {kregu}; 0 survivors, and its exact least bound is >= the capped 48: '
        f'{all(kregu[c]["surv"] == 0 and kregu[c]["minb"] >= k576[c]["minb"] for c in kregu)}')
    rec(f'   (the capped build stops summing trits once the bound is decided, so it prints min(bound, 48); survivor counts are exact either way.)')
    rec(f'   uncapped classes of this build (exact least B_120): ' + ', '.join(f'{c}: {v["minb"]}' for c, v in kunc.items()))
    regok &= all(kregu[c]['surv'] == 0 and kregu[c]['minb'] >= k576[c]['minb'] for c in kregu)
    allk = dict(k576); allk.update(k596)
    cover = set(allk) == set(cls); overlap = set(k576) & set(k596)
    dead = all(v['surv'] == 0 for v in allk.values()); minb = min(v['minb'] for v in allk.values())
    vals = sum(v['values'] for v in allk.values()); sec = sum(v['sec'] for v in k596.values())
    rec(f'B2 classes finished: 576 {len(k576)}, this build {len(k596)} (overlap {len(overlap)}); union = the 132 classes of classes120.txt: {cover}')
    rec(f'   every class dead (0 values with B_120 < 48): {dead};  least B_120 seen anywhere: {minb};  lifts scanned in total {vals:,}; this build {sec:.0f} s')
    surv = [l.split() for l in gzip.open(os.path.join(ROOT, 'offray47_576', 'raw', 'surv90.txt.gz'), 'rt')]
    Mod = int(surv[0][1]); o120 = 195851919820989518578800; G = math.gcd(Mod, o120)
    res = sorted(set(int(p[0]) for p in surv)); incls = all(r % G in cls for r in res)
    rec(f'B3 the 924 residues ({len(res)} distinct) all fall in the 132 classes mod G = {G}: {incls}')
    hist = {}
    for v in allk.values(): hist[v['minb']] = hist.get(v['minb'], 0) + 1
    rec(f'   least B_120 per class, histogram: {dict(sorted(hist.items()))}')
    closed = regok and cover and dead and incls
    rec(f'B4 the 47 cell (c, t) = (531,440, 62,157): every (n, D) pair that survived L = 72, 78, 48, 54, 60, 90, 108 at threshold 48 has B_120 >= 48: {closed}')
    rec('   so its joint bound is >= 48 everywhere, and the cell floor rises from 47 to >= 48 (COMPUTER-ASSISTED).')
    rec('B5 the off-ray ledger. A cell is certified at threshold T only by a chain run at T (a lift dropped at a stage is only known to be >= T).')
    c421 = [re.match(r'cell c (\d+) t (\d+):.*=> floor >= (\d+)', l) for l in open(os.path.join(ROOT, 'floors50_421', 'raw', 'E2_coweight108.txt'))]
    c421 = [(int(m.group(1)), int(m.group(2)), int(m.group(3))) for m in c421 if m]
    rec(f'   421: {len(c421)} cells, every one certified at threshold 44 only (floor >= 44 on every line: {all(f == 44 for a, b, f in c421)})')
    others = sorted((a, b) for a, b, f in c421 if (a, b) != (531440, 62157))
    listed = sorted(tuple(map(int, l.split())) for l in open(os.path.join(RAW, 'cells175.txt')) if l.strip())
    res45 = {}; cur = None
    for l in open(os.path.join(RAW, 'th45_175.txt')):
        m = re.match(r'cell c (\d+) t (\d+) TH (\d+):', l)
        if m: cur = (int(m.group(1)), int(m.group(2))); th = int(m.group(3))
        if '=> NO SURVIVORS: floor >= 45' in l and cur: res45[cur] = 45
        elif '=> SURVIVORS' in l and cur: res45[cur] = -1
    fl = [l for l in open(os.path.join(RAW, 'th45_175.txt')) if l.startswith('CELLS')]
    ok45 = listed == others and len(res45) == len(others) and all(v == 45 for v in res45.values())
    rec(f'   threshold-45 chain (549 engine, CLASS mode, extra stage L = 108) on the {len(listed)} other cells: list = 421 minus the 47 cell: {listed == others};')
    rec(f'   cells finished {len(res45)}, with NO SURVIVORS (floor >= 45): {sum(1 for v in res45.values() if v == 45)}; summary line: {fl[-1].strip() if fl else None}')
    rec(f'   the 47 cell: chain at threshold 48 (549), its 924 survivors now all >= 48 (this build): floor >= 48 = {closed}')
    g45 = ok45 and closed
    rec(f'B6 so: wt_3(2^n) <= D - 45 for every n > 8 off the 2^8 shadow ray: {g45} (COMPUTER-ASSISTED). D - 46 .. D - 48 need the 175 cells at threshold 46 .. 48 (OPEN).')
    OUT = dict(ok45=ok45, g45=g45, n45=len(res45), regress=regok, n576=len(k576), n596=len(k596), cover=cover, dead=dead, minb=minb, values=vals, sec=sec, G=G, incls=incls, hist=hist, closed=closed)
    flush('B', OUT)
if __name__ == '__main__':
    partA(); partB()
