# Build 570 analysis (big integers only): reads the merged K0 = 68 W-chart join over W < 2^BW (ladder570.py output), keeps the corners with
# free run >= 74 in raw/window_fr74.json.gz, cross-checks the slice W < 2^159 (y < 2^161) bit for bit against blockjump561's deep list,
# re-derives the old records, certifies the new ones m_K inside the window, and extends C(e) and R_max(e) to e = E.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B mitm82_570/scripts/p570.py WINDOW.json E [KEEP_FR]   -> raw/A.txt, raw/A.json, raw/window_fr74.json.gz
import os, sys, json, gzip, math
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
src, E = sys.argv[1], int(sys.argv[2]); KEEP = int(sys.argv[3]) if len(sys.argv) > 3 else 74
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y):
    k = 0
    while y % 4 == 3: y = stepy(y); k += 1
    return k
J = json.load(open(src)); BW = J['BW']; deep = [(int(d['W']), d['mask'], d['fr']) for d in J['deep']]
rec(f'A0 window W < 2^{BW} (y < 2^{BW + 2}), K0 = {J["K0"]}, n = {J["n"]} bits; ranges complete: {J["complete"]} ({len(J["ranges_done"])} ranges); '
    f'driver re-check failures {J["bad"]}; ghost W = 0 listed {J["ghost"]} time(s); wall {J["wall"]} s')
rec(f'   free-run histogram of every non-ghost corner with free run >= {J["K0"]}: {J["freerun_hist"]}')
rec(f'   corners with free run >= {J["DEEP"]} returned and re-checked: {len(deep)}')
OUT['A0'] = dict(BW=BW, complete=J['complete'], bad=J['bad'], hist=J['freerun_hist'], ndeep=len(deep), ranges=J['ranges_done'])
# A1 independent re-check of every corner with free run >= KEEP, and the archived slice
keep = [(W, m, f) for W, m, f in deep if f >= KEEP and W > 0]; ok = all(freerun(4*W - 5) == f for W, m, f in keep)
rec(f'A1 corners with free run >= {KEEP}: {len(keep)}; free run of y = 4W - 5 recomputed here equals the engine value on all of them: {ok}')
json.dump(dict(BW=BW, KEEP=KEEP, deep=[dict(W=str(W), y=str(4*W - 5), mask=m, fr=f) for W, m, f in keep]),
          gzip.open(os.path.join(RAW, f'window_fr{KEEP}.json.gz'), 'wt'))
OUT['A1'] = dict(n=len(keep), ok=ok)
# A2 cross-check against 561 on W < 2^159
old = json.load(gzip.open(os.path.join(ROOT, 'blockjump561', 'raw', 'big69_deep72.json.gz'), 'rt'))
oldset = {int(d['W']) for d in old['deep'] if int(d['W']) > 0}; newset = {W for W, m, f in deep if W < (1 << 159) and W > 0 and f >= 72}
m2 = oldset == newset
rec(f'A2 slice W < 2^159 (y < 2^161), corners with free run >= 72: 561 has {len(oldset)}, this window has {len(newset)}; same integers: {m2}')
OUT['A2'] = dict(old=len(oldset), new=len(newset), match=m2)
# A3 records
ys = sorted((4*W - 5, f) for W, m, f in deep if W > 0); best = {}
for y, f in ys:
    for K in range(72, f + 1):
        if K not in best: best[K] = y
A561 = {79: 570406097452873351190171963131646762931478509563, 80: 2106999183731452544743782705174244712667483734007}
Kmax = max(best); rec(f'A3 record minimizers m_K = least y with free run >= K inside the exhaustive window y < 2^{BW + 2} (K = 72..{Kmax}):')
for K in range(72, Kmax + 1):
    y = best[K]; n = sum(1 for yy, f in ys if f >= K)
    rec(f'   m_{K} = {y}  (log2 {math.log2(y):.4f}, free run exactly {freerun(y)}, starts in window with fr >= K: {n})' + ('  [561 value re-derived: ' + str(A561[K] == y) + ']' if K in A561 else '  [NEW]' if K > 80 else ''))
rec(f'   m_{Kmax + 1}: none below 2^{BW + 2}, so log2 m_{Kmax + 1} > {BW + 2}  [COMPUTER-ASSISTED lower bound]')
OUT['A3'] = dict(records={str(K): str(y) for K, y in best.items()}, Kmax=Kmax, old_ok=all(best[K] == v for K, v in A561.items()))
# A4 C(e) and R_max(e): C(e) = max free run over 0 < y < 8^e; R_max(e) = max free run over the shell [8^(e-1), 8^e) minus e
rows = {}
for e in range(53, E + 1):
    lo, hi = 8**(e - 1), 8**e
    if 4*(1 << BW) - 5 < hi: break
    c = max(f for y, f in ys if y < hi); sh = max((f for y, f in ys if lo <= y < hi), default=None)
    rows[e] = dict(C=c, shell=sh, Rmax=sh - e)
    rec(f'A4 e = {e}: C({e}) = {c} (y < 2^{3*e});  max free run in the shell [2^{3*e - 3}, 2^{3*e}) = {sh}, so R_max({e}) = {sh - e}')
OUT['A4'] = rows
rec('   (the window is exhaustive for free run >= 68, and every value above exceeds 68, so these maxima are exact)')
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
