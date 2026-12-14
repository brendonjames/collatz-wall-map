# Build 381 E1.2: half-tube ringdown census by binary octave, B = BMIN..BMAX, using Build 334's sieve engine (via sieve380).
# A B-bit cell k0 is a seed iff its first B parity letters are admissible (prefix rule), i.e. T_cell(k0) >= B + 1;
# its ringdown is R = T_cell - B - 1 (Build 350's convention: best total depth = B + R + 1).
import sys, subprocess, json, math
SIEVE = sys.argv[1]; B0, B1 = int(sys.argv[2]), int(sys.argv[3]); out = sys.argv[4]
res = {}
for B in range(B0, B1 + 1):
    K0, K1 = 1 << (B - 1), (1 << B) - 1
    p = subprocess.run([SIEVE, str(K0), str(K1), '0', '100000'], capture_output=True, text=True)
    lines = p.stdout.split('\n'); f = lines[0].split(); Tmax = int(f[6]); ovf = int(f[8])
    hist = list(map(int, lines[1].split()[1:])); champ = int(lines[2].split()[1])
    seeds = sum(h for T, h in enumerate(hist) if T >= B + 1)
    sumR = sum((T - B - 1) * h for T, h in enumerate(hist) if T >= B + 1)
    # top-50: rerun with a threshold low enough to hold at least 50 cells
    thr = Tmax
    while True:
        cnt = sum(h for T, h in enumerate(hist) if T >= thr)
        if cnt >= 50 or thr <= B + 1: break
        thr -= 1
    q = subprocess.run([SIEVE, str(K0), str(K1), '0', str(thr)], capture_output=True, text=True)
    cands = sorted(((int(l.split()[2]), int(l.split()[1])) for l in q.stdout.split('\n') if l.startswith('CAND')), key=lambda z: (-z[0], z[1]))[:50]
    res[B] = dict(seeds=seeds, Rmax=Tmax - B - 1, meanR=sumR / seeds, champion=champ, Tcell_max=Tmax, ovf=ovf, top50=cands)
    print(f"B={B}: seeds {seeds:,}, R_max {Tmax - B - 1}, R_max/B {(Tmax - B - 1) / B:.3f}, mean R {sumR / seeds:.4f}, champion {champ} (T_cell {Tmax}), "
          f"log_(4/3)(seeds) {math.log(seeds) / math.log(4 / 3):.2f}, overflow {ovf}", flush=True)
    json.dump(res, open(out, 'w'))
