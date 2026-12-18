#!/usr/bin/env python3
"""Build 497 verify.  Writes raw/verify.txt."""
import sys, os, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
out = open(os.path.join(RAW, 'verify.txt'), 'w'); NP = NF = 0
def chk(label, ok):
    global NP, NF
    NP += bool(ok); NF += (not ok); s = ('PASS ' if ok else 'FAIL ') + label; print(s, flush=True); out.write(s + '\n')
def klines(fn): return [l.split(' bits ')[1].strip() + ' ' + l.split()[3] for l in open(fn) if l.startswith('K ')]
def kv(fn, K, field):
    l = [l for l in open(fn) if l.startswith(f'K {K} ')][0].split(); return l[l.index(field) + 1]
D468 = '/mnt/project-files/diversebeam468/raw/'
# E1
chk('streaming engine at W = 1024 reproduces 431 (all 146 levels, L and bits)', klines(os.path.join(RAW, 'E1_W1024_replica.txt')) == klines('/mnt/project-files/cbeam431/raw/rep1024.txt'))
chk('streaming engine at W = 65,536 reproduces 468 (all 146 levels, L and bits)', klines(os.path.join(RAW, 'E1_W65536_stream.txt')) == klines(D468 + 'E1_W65536_peak_cap0.txt'))
r65 = int(kv(os.path.join(RAW, 'E1_W65536_stream.txt'), 150, 'rss').rstrip('MB')); r468 = int(kv(D468 + 'E1_W65536_peak_cap0.txt', 150, 'rss').rstrip('MB'))
chk(f'W = 65,536 peak RSS {r65} MB < 468\'s {r468} MB (overlap removed); target 420 MB: {"met" if r65 < 420 else "not met"}', r65 < r468)
r131 = int(kv(os.path.join(RAW, 'E1_W131072_peak.txt'), 150, 'rss').rstrip('MB'))
chk(f'W = 131,072 ran to K = 150 with peak RSS {r131} MB < 2 x 468\'s W = 65,536 peak (no two-generation overlap); 800 MB target: {"met" if r131 < 800 else "not met"}', r131 < 2 * r468)
L = int(kv(os.path.join(RAW, 'E1_W131072_peak.txt'), 150, 'L'))
chk(f'W = 131,072 L(150) = {L} > 23,264 (468)', L == 23379)
V = open(os.path.join(RAW, 'VERIFY_BEST_floors497.txt')).read(); n = len(open(os.path.join(RAW, 'BEST_floors497.txt')).read().splitlines())
chk(f'every new floor ({n}) certified by verify345: ALL OK', V.strip().endswith('ALL OK') and V.count('exact prefixes ok True  step L+1 leaves cone True') == n and n == 79)
rows = {int(l.split()[1]): int(l.split()[3]) for l in open(os.path.join(RAW, 'E1_W131072_peak.txt')) if l.startswith('K ')}
s2 = (rows[150] - rows[100]) / 50
chk(f'late slope K = 100..150 at W = 131,072 = {s2:.1f}, within 2 of 162 (plateau, no climb)', abs(s2 - 162) <= 2)
# E2
T = open(os.path.join(RAW, 'E2_table.txt')).read()
chk('tree497 regression: Tmax, champion and node count equal 468 for B = 16..60', 'B = 16..60 against 468 (Tmax, champion, node count): True on 45 boxes' in T)
FL = [(3 ** u).bit_length() - 1 for u in range(400)]
def walk(X, B, strict=False):
    y, Kb, U, Tn, tape = X, 0, 0, 0, None
    while True:
        q = y & 7
        dK, dU = (1, 0) if q % 2 == 0 else ((2, 1) if q % 4 == 1 else (3, 2))
        lim = FL[U + dU] + (1 if strict else 0)
        if Kb + dK > lim: return Tn
        y = y >> 1 if dK == 1 else ((3 * y + 1) >> 2 if dK == 2 else ((9 * y + 5) >> 3 if q == 3 else (9 * y + 9) >> 3))
        Kb += dK; U += dU; Tn += 1
champs = []
for fn in ('E2_tree65.txt', 'E2_tree66.txt', 'E2_tree66_tail.txt'):
    p = os.path.join(RAW, fn)
    if os.path.exists(p):
        w = open(p).read().split(); champs.append((int(w[1]), int(w[3]), int(w[5]), w[w.index('status') + 1]))
chk('B = 65, 66 runs (66 = head + tail): no overflow; every reported champion walks to exactly its Tmax in an independent Python walk, and sits below 2^B',
    champs and all(st != 'OVERFLOW' and walk(X, B) == Tm and X < 2 ** B for B, Tm, X, st in champs))
h = open(os.path.join(RAW, 'E2_tree66.txt')).read().split(); t = open(os.path.join(RAW, 'E2_tree66_tail.txt')).read().split()
chk('B = 66 coverage: head run skipped exactly the frontier tail that the tail run covers (tasks - skipped = first), both overflow-free',
    int(h[h.index('tasks') + 1]) - int(h[h.index('skipped') + 1]) == int(t[t.index('first') + 1]) and 'OVERFLOW' not in h + t)
chk('Tmax(66) = 61 (combined), champion 61454877920834717463 is a 66-bit seed; T*(66) = 59.26, mean gap over B = 33..66 within 0.1',
    'EXACT(head+tail)' in T and '66 | 61 | 61454877920834717463' in T and (1 << 65) <= 61454877920834717463 < (1 << 66) and 'mean Tmax - T* over exact boxes B = 33..66: -0.049' in T)
# brute-force census at B = 20 against the tree engine, and a lethal control (cone rule off by one)
bf = max((walk(X, 20), -X) for X in range(1, 1 << 20)); bfT, bfX = bf[0], -bf[1]
o = subprocess.run(['/tmp/tree497', '20', '1', '8', '0'], capture_output=True, text=True).stdout.split()
chk(f'brute force over every X < 2^20: Tmax {bfT} champion {bfX} = tree497', int(o[3]) == bfT and int(o[5]) == bfX)
bs = max(walk(X, 20, strict=True) for X in range(1, 1 << 20))
chk(f'lethal control: cone rule loosened by one bit (Kb <= FL[U] + 1) changes the B = 20 record ({bs} vs {bfT})', bs != bfT)
out.write(f'TOTAL {NP} PASS {NF} FAIL\n'); print(f'TOTAL {NP} PASS {NF} FAIL')
