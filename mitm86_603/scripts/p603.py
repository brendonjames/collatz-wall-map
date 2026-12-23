# Build 603 analysis (p571.py adapted: KEEP 76, chunk-restricted cross-check against 571's window y < 2^167, records from K = 76, shell lower bounds
# for e = 56, 57, deepest witness written out). Works on a complete or a PARTIAL window (finished low chunks only).
# Build 571 analysis (p570.py adapted) (big integers only): reads the merged K0 = 68 W-chart join over W < 2^BW (ladder570.py output), keeps the corners with
# free run >= 74 in raw/window_fr74.json.gz, cross-checks the slice W < 2^162 (y < 2^164) bit for bit against mitm82_570's archived corners (and W < 2^159 against blockjump561),
# re-derives the old records, certifies the new ones m_K inside the window, and extends C(e) and R_max(e) to e = E.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B mitm84_571/scripts/p571.py WINDOW.json E [KEEP_FR]   -> raw/A.txt, raw/A.json, raw/window_fr74.json.gz
import os, sys, json, gzip, math
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
src, E = sys.argv[1], int(sys.argv[2]); KEEP = int(sys.argv[3]) if len(sys.argv) > 3 else 76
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
# A2 cross-check against 571 (W < 2^165, every corner with free run >= 76 there), restricted to the low chunks this build finished.
# The chunk of a corner is read off its mask: the low half is mask bits 0..L-1 (L = 37 at K0 = 68), and chunk = (mask mod 2^L) >> (L - 12).
Lh = J['K0'] - 1 - min(30, (J['K0'] - 1)//2); chunk = lambda m: (m & ((1 << Lh) - 1)) >> (Lh - 12)
def wmask(W, K0):
    w = W; word = 0
    for j in range(K0 - 1):
        if w & 1: word |= 1 << j
        w = w + ((w + 1) >> 3)
    return word
DONE = set(c for c0, c1 in J['ranges_done'] for c in range(c0, c1))
o571 = json.load(gzip.open(os.path.join(ROOT, 'mitm84_571', 'raw', 'window_fr74.json.gz'), 'rt'))
s571 = {int(d['W']) for d in o571['deep'] if d['fr'] >= 76 and chunk(int(d['mask'], 16)) in DONE}
n571 = {W for W, m, f in deep if 0 < W < (1 << 165) and f >= 76}
m2 = s571 == n571
rec(f'A2 free run >= 76, slice W < 2^165 (y < 2^167), inside the {len(DONE)} finished low chunks: {len(n571)} corners here, {len(s571)} in 571 on the same chunks; same integers: {m2}')
OUT['A2'] = dict(chunks=len(DONE), n571=len(s571), n603=len(n571), match=m2)
# A3 records
ys = sorted((4*W - 5, f) for W, m, f in deep if W > 0); best = {}
for y, f in ys:
    for K in range(76, f + 1):
        if K not in best: best[K] = y
A561 = {82: 51406196110070767076770306265609019045852808910587, 83: 117598356414881206494106421505722877262546725046263, 79: 570406097452873351190171963131646762931478509563, 80: 2106999183731452544743782705174244712667483734007, 81: 9222966878337159340410297996690885118510250129403}
Kmax = max(best); full = J['complete']
rec(f'A3 least y with free run >= K among the corners found (K = 76..{Kmax}); the window is ' + ('COMPLETE, so these are the record minimizers m_K' if full else
    f'PARTIAL ({len(DONE)} of 4096 low chunks), so each value is only an upper bound m_K <= y, while every archived m_K <= 83 must be re-found when its chunk is done:'))
OUT['A3'] = dict(full=full, best={str(K): str(y) for K, y in best.items()}, Kmax=Kmax, old={})
for K in range(76, Kmax + 1):
    y = best[K]; n = sum(1 for yy, f in ys if f >= K); tag = ''
    if K in A561:
        a = A561[K]; ch = chunk(wmask((a + 5)//4, J['K0'])) in DONE; fd = a in {yy for yy, f in ys}
        tag = f'  [archive m_{K} = {a}: its chunk finished {ch}, found here {fd}; no smaller y with free run >= {K} found: {y >= a}]'
        OUT['A3']['old'][str(K)] = dict(chunk_done=ch, found=fd, ok=(fd == ch) and y >= a)
    elif K > 83: tag = f'  [NEW: 2^167 < m_{K} <= this y  (lower end from 571, upper end this witness)]'
    rec(f'   K = {K}: y = {y}  (log2 {math.log2(y):.4f}, free run exactly {freerun(y)}, corners found with fr >= K: {n})' + tag)
# A4 shells.  C(e) = max free run over 0 < y < 8^e, R_max(e) = (max free run over the shell [8^(e-1), 8^e)) - e.
# With a PARTIAL window every value read off the found corners is a LOWER bound on C(e) and on R_max(e) (a found corner is a real start).
rows = {}
for e in (56, 57):
    lo, hi = 8**(e - 1), 8**e; inw = [f for y, f in ys if y < hi]; sh = [f for y, f in ys if lo <= y < hi]
    if not sh: continue
    rows[e] = dict(C_lb=max(inw), shell_lb=max(sh), Rmax_lb=max(sh) - e, shell_part=hi > 4*(1 << BW))
    rec(f'A4 e = {e}: C({e}) >= {max(inw)};  shell [2^{3*e - 3}, 2^{3*e})' + (f' (only y < 2^{BW + 2} searched)' if hi > 4*(1 << BW) else '') +
        f' holds a start with free run {max(sh)}, so R_max({e}) >= {max(sh) - e}')
OUT['A4'] = rows
# A5 the deepest witness written out: its y-chart walk, step by step mod 8, until it leaves y = 3 mod 4
fbest = max(f for y, f in ys); yb = min(y for y, f in ys if f == fbest); w = yb; res = []
for i in range(fbest + 1): res.append(w % 8); w = stepy(w) if w % 4 == 3 else w
rec(f'A5 deepest corner: y = {yb} (log2 {math.log2(yb):.4f}) free run {fbest}; residues mod 8 along the walk: ' + ''.join(map(str, res)))
rec(f'   (every residue before the last is 3 or 7, the last is {res[-1]}, i.e. not 3 mod 4: the run is exactly {fbest})')
OUT['A5'] = dict(y=str(yb), fr=fbest, res=''.join(map(str, res)))
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
