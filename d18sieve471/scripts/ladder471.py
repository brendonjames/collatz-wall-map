# Build 471: mirror (upper-tube) T* ladder for decades 1..16, plus the two-signed T* table and the best-of-two shift.
# Engine: /tmp/w471/bs471 (compiled from scripts/birthsieve471.c), MODE 0, EMPTYCUT 1, MIR 1, candidates T_cell >= THR.
# Exactness: T* <= T_cell - 2 (380), so a best T* >= THR - 2 cannot be beaten by an unprinted cell; else THR is lowered.
# usage: ladder471.py OUT
import sys, subprocess, math
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from tstar471 import tstar, tcell
OUT = sys.argv[1]; out = []
def say(s): out.append(s); print(s, flush=True)
up_cell = {}
for d in range(1, 18):
    for l in open(f'mirrorbreak386/raw/E1_upper_d{d}.txt'):
        if l.startswith('mir'): up_cell[d] = int(l.split()[8])
up_cell[17] = 137
up_t = {}
for d in range(1, 17):
    lo, hi = 10 ** (d - 1), 10 ** d - 1
    thr = max(1, up_cell[d] - 6)
    while True:
        r = subprocess.run(['/tmp/w471/bs471', str(lo), str(hi), str(thr), '0', '0', '1', '1'], capture_output=True, text=True)
        best = (-1, None, None)
        for l in (r.stdout + r.stderr).split('\n'):
            w = l.split()
            if not w: continue
            if w[0] == 'CAND': m, tc = int(w[1]), int(w[2])
            elif w[0] == 'OVF': m = int(w[1]); tc = tcell(m, 1)
            else: continue
            ts = tstar(m, 1)
            if ts > best[0] or (ts == best[0] and m < best[1]): best = (ts, m, tc)
        if best[0] >= thr - 2: break
        thr = max(1, thr - 4)
        if thr == 1 and best[0] >= 0: break
    up_t[d] = best
    say(f'mirror decade {d}: THR {thr}, T* max {best[0]} at m {best[1]} (k0 = {-1 - best[1]}), its T_cell {best[2]}; exact {best[0] >= thr - 2 or thr == 1}')
up_t[17] = (135, 79699774322057803, 137)
low_t = {1: 4, 2: 11, 3: 27, 4: 34, 5: 33, 6: 41, 7: 56, 8: 55, 9: 73, 10: 72, 11: 86, 12: 95, 13: 97, 14: 103, 15: 116, 16: 126, 17: 131}  # 380 + 433
say('\n d  lower T*  upper T*  max  |l-u|/2')
diffs = []
for d in range(1, 18):
    l, u = low_t[d], up_t[d][0]; say(f'{d:3d} {l:8d} {u:9d} {max(l, u):5d} {abs(l - u) / 2:7.1f}')
    if d >= 5: diffs.append(abs(l - u) / 2)
mu = sum(diffs) / len(diffs); sd = math.sqrt(sum((x - mu) ** 2 for x in diffs) / (len(diffs) - 1)); se = sd / math.sqrt(len(diffs))
say(f'best-of-two shift on T*, d = 5..17: mean |l-u|/2 = {mu:.3f} +- {se:.3f} (n = {len(diffs)}), prediction log_(4/3) 2 = {math.log(2) / math.log(4 / 3):.3f}, z = {(mu - math.log(2) / math.log(4 / 3)) / se:+.2f}')
# residual correlation against a common line in d
xs = list(range(5, 18))
def resid(v):
    n = len(xs); mx = sum(xs) / n; my = sum(v) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, v)) / sum((x - mx) ** 2 for x in xs)
    return [y - my - b * (x - mx) for x, y in zip(xs, v)], b
rl, bl = resid([low_t[d] for d in xs]); ru, bu = resid([up_t[d][0] for d in xs])
cor = sum(a * b for a, b in zip(rl, ru)) / math.sqrt(sum(a * a for a in rl) * sum(b * b for b in ru))
say(f'slopes d = 5..17: lower T* {bl:.3f}/decade, upper T* {bu:.3f}/decade; residual correlation {cor:+.3f}')
open(OUT, 'w').write('\n'.join(out) + '\n')
