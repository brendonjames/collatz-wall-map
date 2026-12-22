# Build 571 driver (copy of ladder570.py): the 555 W-chart cube join at K0 = 68 (mitm570.c compiled in /tmp, chart flag W) over the window W < 2^BW, run as
# NR consecutive low-chunk ranges (each an independent checkpoint: engine stdout kept in SCRATCH, a summary line appended to LOG).
# Every printed corner (free run >= DEEP) is re-checked here in big integers: inside the window, cube membership of its mask, the W-chart
# reading of the mask, and free run of y = 4W - 5 >= K0. Writes OUT (json) with the exact histogram and the re-checked deep list.
#   python3 -I -B ladder570.py ENGINE BW K0 DEEP NR SCRATCH LOG OUT [WALL_SECONDS]
import sys, subprocess, time, math, json, os, hashlib
eng, BW, K, DEEP, NR, scr, log, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7], sys.argv[8]
WALL = float(sys.argv[9]) if len(sys.argv) > 9 else 1e18
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
n = 3*K - 3; M = 1 << n; G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(4))
H = min(30, (K - 1)//2); L = K - 1 - H; BB = min(28, H - 2)
inp = f'{K} {H} {BW}\n{limbs(0)}\n' + '\n'.join(limbs(g) for g in G) + '\n'
NCH = 1 << min(12, L); t0 = time.time(); os.makedirs(scr, exist_ok=True)
for i in range(NR):
    c0, c1 = i * NCH // NR, (i + 1) * NCH // NR; fn = os.path.join(scr, f'K{K}_BW{BW}_c{c0}_{c1}.txt')
    if os.path.exists(fn): continue
    if time.time() - t0 > WALL: open(log, 'a').write(f'WALL before range {c0}..{c1}\n'); break
    t = time.time(); res = subprocess.run([eng, '58', str(BB), 'W', str(DEEP), str(c0), str(c1)], input=inp, capture_output=True, text=True)
    if res.returncode or 'HIT BUFFER FULL' in res.stderr: raise SystemExit('engine failure ' + res.stderr[-300:])
    open(fn + '.part', 'w').write(res.stdout); os.replace(fn + '.part', fn)
    ln = res.stdout.split('\n'); open(log, 'a').write(f'range {c0} {c1} wall {time.time() - t:.0f}s sha256 {hashlib.sha256(res.stdout.encode()).hexdigest()[:16]} | {ln[0]} | {ln[1][:400]}\n')
# merge every finished range
hist = {}; deep = []; bad = 0; done = []; ghost = 0
for i in range(NR):
    c0, c1 = i * NCH // NR, (i + 1) * NCH // NR; fn = os.path.join(scr, f'K{K}_BW{BW}_c{c0}_{c1}.txt')
    if not os.path.exists(fn): continue
    done.append((c0, c1)); lines = open(fn).read().split('\n'); ghost += int(lines[0].split('ghost ')[1])
    for tok in lines[1].split()[1:]:
        f, c = map(int, tok.split(':')); hist[f] = hist.get(f, 0) + c
    for l in lines[2:]:
        if not l.startswith('H '): continue
        _, rh, lm, hm = l.split(); W = int(rh, 16); mask = int(lm, 16) | (int(hm, 16) << L)
        if W >= (1 << BW) or sum(G[j] for j in range(K - 1) if mask >> j & 1) % M != W: bad += 1; continue
        w = W; word = 0; ok = True
        for j in range(K - 1):
            if ((w + 1) & 7) > 1: ok = False; break
            if w & 1: word |= 1 << j
            w = w + ((w + 1) >> 3)
        f = freerun(4*W - 5)
        if not ok or word != mask or f < max(K, DEEP): bad += 1; continue
        deep.append((W, mask, f))
deep.sort()
complete = sum(c1 - c0 for c0, c1 in done) == NCH
rec = dict(K0=K, n=n, BW=BW, y_window_log2=BW + 2, DEEP=DEEP, ranges_done=done, complete=complete, ghost=ghost, bad=bad,
           freerun_hist={str(k): v for k, v in sorted(hist.items())}, ndeep=len(deep), wall=round(time.time() - t0, 1),
           deep=[dict(W=str(W), mask=hex(m), fr=f) for W, m, f in deep])
json.dump(rec, open(out, 'w'))
print(json.dumps({k: v for k, v in rec.items() if k != 'deep'}), flush=True)
