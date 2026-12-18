#!/usr/bin/env python3
"""Build 437 E1 driver: plain (MODE 0) vs range-legal (MODE 1) vs record-legal (MODE 2) on decades, exact overflow fallback.
usage: run437.py BIN OUT d_lo d_hi [modes]   or   run437.py BIN OUT range K0 K1 THR modes
Overflowed integers (u128 cap) are resolved by the exact big-integer cell walk (pastfuture385 rules) and then filtered by the
same legal-birth rules in exact Fraction arithmetic."""
import sys, os, subprocess, time
LAZY = os.environ.get('LAZY', '0'); EMPTYCUT = os.environ.get('EMPTYCUT', '0')   # passed through to the engine (results identical; glued counter partial)
from fractions import Fraction as Fr
sys.path.insert(0, '/mnt/project-files/pastfuture385/scripts')
from pastfuture385 import T_cell, T_cell_word, Phi_lt_34

def legal(x, T, mode, K0):
    if mode == 0: return True
    if x % 3 == 0: return not (mode == 2 or 2 * x // 3 >= K0)
    if x % 3 == 2 and (mode == 2 or (2 * x - 1) // 3 >= K0):
        _, w = T_cell_word(x); return not Phi_lt_34(w, T - 1)
    return True

def run(BIN, K0, K1, THR, mode):
    t0 = time.time()
    p = subprocess.run([BIN, str(K0), str(K1), str(THR), str(mode), LAZY, EMPTYCUT], capture_output=True, text=True)
    wall = time.time() - t0
    out = p.stdout.split('\n'); res = {'wall': wall, 'cand': [], 'ovf': []}
    for ln in out:
        f = ln.split()
        if not f: continue
        if f[0] == 'CAND': res['cand'].append((int(f[1]), int(f[2])))
        elif f[0] == 'range': res['Tmax'] = int(f[6]); res['overflow'] = int(f[8]); res['nodes'] = int(f[10])
        elif f[0] == 'champion': res['champ'] = int(f[1])
        elif f[0] == 'hist': res['hist'] = list(map(int, f[1:]))
        elif f[0] == 'mode': res['stats'] = ln
    for ln in p.stderr.split('\n'):
        f = ln.split()
        if f and f[0] == 'OVF': res['ovf'].append(int(f[1]))
        if f and f[0] == 'PHITIE': res.setdefault('ties', []).append(ln)
    for x in res['ovf']:                                   # exact fallback
        T = T_cell(x)
        if not legal(x, T, mode, K0): continue
        if T >= THR: res['cand'].append((x, T))
        if T > res['Tmax'] or (T == res['Tmax'] and x < res['champ']): res['Tmax'], res['champ'] = T, x
    res['cand'].sort()
    return res

def records(cand, floor):
    r = []; m = floor
    for x, T in cand:
        if T > m: r.append((x, T)); m = T
    return r

if __name__ == '__main__':
    BIN, OUT = sys.argv[1], sys.argv[2]
    o = open(OUT, 'a'); w = lambda s: (o.write(s + '\n'), o.flush(), print(s, flush=True))
    if sys.argv[3] == 'range':
        K0, K1, THR = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); modes = list(map(int, sys.argv[7].split(',')))
        for m in modes:
            r = run(BIN, K0, K1, THR, m)
            w(f"RANGE [{K0},{K1}] mode {m}: Tmax {r['Tmax']} champ {r['champ']} nodes {r['nodes']} ovf {len(r['ovf'])} wall {r['wall']:.2f}s | {r['stats']}")
            w(f"   CAND(T>={THR}) {r['cand']}")
        sys.exit()
    dlo, dhi = int(sys.argv[3]), int(sys.argv[4]); modes = list(map(int, sys.argv[5].split(','))) if len(sys.argv) > 5 else [0, 1, 2]
    M = int(sys.argv[6]) if len(sys.argv) > 6 else 0     # global max T of all earlier decades
    for d in range(dlo, dhi + 1):
        K0, K1 = 10 ** (d - 1), 10 ** d - 1; THR = M + 1; R = {}
        for m in modes:
            R[m] = run(BIN, K0, K1, THR, m)
            r = R[m]
            w(f"d{d} mode {m}: Tmax {r['Tmax']} champ {r['champ']} nodes {r['nodes']} ovf {len(r['ovf'])} wall {r['wall']:.2f}s | {r['stats']}")
        if 0 in R:
            r0 = R[0]; rec0 = records(r0['cand'], M)
            tot = sum(r0['hist']) + len(r0['ovf'])
            w(f"d{d}   plain total count {tot} (range size {K1 - K0 + 1}) | global records in decade (plain): {rec0}")
            if 1 in R:
                r1 = R[1]; s = r1['stats'].split(); pr0, glu = int(s[3]), int(s[5])
                w(f"d{d}   IDENTITY range-legal: Tmax {r1['Tmax'] == r0['Tmax']} champ {r1['champ'] == r0['champ']} speedup {r0['wall'] / r1['wall']:.3f} | "
                  f"conservation(LAZY={LAZY}: partial glue count) hist+pruned+glued+ovf = {sum(r1['hist']) + pr0 + glu + len(r1['ovf'])} vs {K1 - K0 + 1}")
            if 2 in R:
                rec2 = records(R[2]['cand'], M)
                w(f"d{d}   IDENTITY record-legal: records {rec2 == rec0} {rec2}")
            M = max(M, r0['Tmax'])
    w(f"global max after decade {dhi}: {M}")
