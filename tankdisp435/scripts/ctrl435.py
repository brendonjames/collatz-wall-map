"""Lethal controls for tankdisp435.
 C1: tankres435 ringdown histograms vs 383's own engine (relaydisc383.c, compiled read-only to /tmp), B = 10..24, both relays.
 C2: tank residues mod q^5 and ringdowns by brute force over every m < q^B (direct walk of m's orbit), B <= 6 (relay), B <= 9 (B5).
 C3: memory detector: shuffled xi*** kicks give ~5% of lags outside the 2-sd band; a planted sticky chain (P(0 after 0) = 0.30
     vs 0.25) is caught at lag 1.
 C4: look-ahead negative control: pairing each kick with a random D (shuffled) kills the model's edge over the constant.
usage: ctrl435.py"""
import sys, subprocess, random, math
import numpy as np
sys.dont_write_bytecode = True
R = '/mnt/project-files/tankdisp435/raw/'; ok = True
subprocess.run(['gcc', '-O2', '-fopenmp', '-o', '/tmp/rd383_435', '/mnt/project-files/discrepancy383/scripts/relaydisc383.c'], check=True)
subprocess.run(['gcc', '-O2', '-fopenmp', '-o', '/tmp/tr435c', '/mnt/project-files/tankdisp435/scripts/tankres435.c'], check=True)
bad = 0
for which, nm in ((9, 'relay9'), (5, 'b5')):
    o = subprocess.run(['/tmp/rd383_435', str(which), '10', '24', '3'], capture_output=True, text=True).stdout
    mine = {}
    for l in open(R + f'P0_{nm}_ring.txt'):
        _, B, r, c = l.split(); mine.setdefault(int(B), {})[int(r)] = int(c)
    for l in o.split('\n'):
        f = l.split()
        if not f or f[0] != 'H': continue
        B = int(f[1]); h = {int(a): int(b) for a, b in (x.split(':') for x in f[4:])}
        bad += h != mine[B]
print(f'C1: ringdown histograms vs 383 engine, B = 10..24, both relays: {bad} mismatching B'); ok &= bad == 0
def brute(which, B):
    if which == 9: q, p, al = 8, 9, (3, 7); E = [(8 - r) % 8 for r in range(8)]; E[3] = 5; E[7] = 9
    else: q, p, al = 4, 5, (1, 3); E = [0, 3, 2, 1]
    res = np.zeros(q ** 5, dtype=np.int64); ring = {}
    for m in range(q ** B):
        z = m; ok_ = True
        for _ in range(B):
            if z % q not in al: ok_ = False; break
            z = (p * z + E[z % q]) // q
        if not ok_: continue
        res[z % q ** 5] += 1; r = 0; y = z
        while y % q in al and r < 63: y = (p * y + E[y % q]) // q; r += 1
        ring[r] = ring.get(r, 0) + 1
    return res, ring
bad = 0
for which, B in ((9, 5), (9, 6), (5, 8), (5, 9)):
    res, ring = brute(which, B)
    pre = f'/tmp/c2_{which}_{B}'
    o = subprocess.run(['/tmp/tr435c', str(which), str(B), str(B), '1', pre], capture_output=True, text=True).stdout
    dres = np.fromfile(pre + '_res.bin', dtype=np.uint64).astype(np.int64)
    dring = {int(l.split()[2]): int(l.split()[3]) for l in o.split('\n') if l.startswith('R ')}
    bad += (not np.array_equal(res, dres)) + (ring != dring)
print(f'C2: DFS tank residues mod q^5 and ringdowns vs brute force over every m < q^B (relay B = 5, 6; B5 B = 8, 9): {bad} mismatches'); ok &= bad == 0
k3 = list(map(int, open(R + 'E1_kicks_xi3.txt').read().split('\n')[0].split()))
x = np.array([int(k == 0) for k in k3], dtype=float)
def acf(x, S):
    p = x.mean(); v = p * (1 - p); return [np.mean((x[:-s] - p) * (x[s:] - p)) / v for s in range(1, S + 1)]
rnd = np.random.default_rng(435); xs = x.copy(); rnd.shuffle(xs)
band = 2 / math.sqrt(len(x)); out = sum(abs(c) > band for c in acf(xs, 60))
print(f'C3a: shuffled xi*** kicks: {out} of 60 lags outside the band (null ~3)'); ok &= out <= 8
y = np.zeros(len(x)); st = 0
for t in range(len(x)):
    pz = 0.30 if st else 0.2333; st = int(rnd.random() < pz); y[t] = st
c1 = acf(y, 1)[0]
print(f'C3b: planted sticky chain: lag-1 correlation {c1:+.3f} vs band {band:.3f} -> {"caught" if c1 > band else "MISSED"}'); ok &= c1 > band
L = open(R + 'E2_lookahead.txt').read()
import re
m = re.search(r'B32 xi\*\*\*.*?Brier score model ([0-9.]+) vs constant ([0-9.]+)', L, re.S)
D3 = np.array(list(map(float, open(R + 'E1_kicks_xi3.txt').read().split('\n')[1].split())))
n = min(len(D3) - 1, len(k3)); kk = np.array(k3[:n]); D = D3[:n].copy()
W = np.abs(D).max() * 1.0001; fine = np.linspace(-W, W, 201); dens, _ = np.histogram(D, bins=fine, density=True)
def rho(v): i = np.clip(((v + W) / (2 * W) * 200).astype(int), 0, 199); return np.where(np.abs(v) < W, dens[i], 0.0)
Ds = D.copy(); rnd.shuffle(Ds)
pr = rho(9 / 8 * Ds) / np.maximum(sum(rho(9 / 8 * Ds + j) for j in range(-3, 4)), 1e-300); ob = (kk == 0).astype(float)
bm, bc = np.mean((pr - ob) ** 2), np.mean((ob.mean() - ob) ** 2)
print(f'C4: look-ahead with D shuffled against the kicks: Brier {bm:.4f} vs constant {bc:.4f} (real pairing: {m.group(1)} vs {m.group(2)}) -> edge {"gone" if bm >= bc else "STILL THERE"}'); ok &= bm >= bc
print('CONTROLS', 'ALL PASS' if ok else 'FAILED')
