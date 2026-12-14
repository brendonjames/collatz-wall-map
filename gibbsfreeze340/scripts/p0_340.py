"""Build 340 P0.1: rebuild N_m(w) from 319's trees, check sum_w N_m(w) = 2^m where 3m <= K (2m <= K on B5), and cross-check
every cell against the full 2^m histograms (327's to m = 26 / 28, and this build's fresh runs to m = 30 / 32)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__)); from spec340 import *
R = '/mnt/project-files/gibbsfreeze340/raw/'
out = open(R + 'P0_1.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
for (pre, Kmax, b, hists) in (('tree', 49, 3, ['/mnt/project-files/physpart327/raw/h_B32.txt', R + 'h_B32_m30.txt']),
                              ('B5', 26, 2, ['/mnt/project-files/physpart327/raw/h_B5.txt', R + 'h_B5_m32.txt'])):
    H0 = load_hist(hists[0]); N = spectrum(pre, Kmax, H0)
    name = 'B3,2' if pre == 'tree' else 'B5'
    neg = sum(1 for row in N for v in row if v < 0)
    full = [m for m in range(len(N)) if b * m <= Kmax]
    bad = [m for m in full if sum(N[m]) != 2**m]
    say(f'{name}: spectrum N_m(w), w <= {Kmax}, m = 0..{len(N)-1};  negative cells: {neg};  complete levels (b m <= K): m <= {max(full)}, '
        f'sum_w N_m(w) = 2^m fails at {bad if bad else "none"}')
    total = sum(sum(r) for r in N); say(f'  total nodes in the spectrum = {total:,}')
    for hp in hists:
        if not os.path.exists(hp) or os.path.getsize(hp) == 0: say(f'  (histogram {hp} not available)'); continue
        H = load_hist(hp); cells = 0; mism = 0
        for m in H:
            if m >= len(N): continue
            for w in range(Kmax + 1):
                cells += 1
                if N[m][w] != H[m].get(w, 0): mism += 1
        mx = max(H); say(f'  vs full histogram {os.path.basename(hp)} (m <= {mx}): {cells} cells (m, w <= {Kmax}) compared, {mism} mismatches;  '
                         f'histogram totals 2^m at every m: {all(sum(H[m].values()) == 2**m for m in H)}')
    json.dump(N, open(R + f'N_{name.replace(",", "")}.json', 'w'))
    smin = [next((w for w in range(Kmax + 1) if N[m][w]), None) for m in range(len(N))]
    say(f'  s_min(m) from the spectrum: {smin}')
