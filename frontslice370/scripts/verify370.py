"""Build 370: re-verify every slicer witness in exact Python integers.
'smin m K witness d0 d1 ...' -> seed X = sum d_j base^j (base 8 on B32, 4 on B5); run the real relay; demand run length >= m and S2(X) = K.
For B32 also check the ping-pong run law (run length = floor(v2(y+5 or y+9)/3)) and the 7,1 handoff residues, as in 319's verifier."""
import sys, itertools
sys.path.insert(0, '/mnt/project-files/pingpongtree319/scripts')
import verifydeep319 as V
def relayB5(X):
    y = X; n = 0
    while y & 1:
        y = (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4; n += 1
    return n
def check(path, mach):
    bad = 0; rows = 0; out = []
    for line in open(path):
        if not line.startswith('smin'): continue
        f = line.split(); m, K = int(f[1]), int(f[2]); d = list(map(int, f[4:]))
        base = 8 if mach == 'B32' else 4
        X = sum(b * base ** i for i, b in enumerate(d)); w = bin(X).count('1')
        if mach == 'B32':
            L, ys, R = V.runs(X); run = len(L)
            law = all(n == v // 3 for k, n, v, u, b in R) and all(v % 3 == 2 for k, n, v, u, b in R[:-1])
        else:
            run = relayB5(X); law = True
        ok = (run >= m) and (w == K) and law and len(d) == m
        rows += 1; bad += (not ok)
        out.append(f'{mach} m {m} K {K}: X bits {X.bit_length()} weight {w} relay length {run} run-law {law} -> {"OK" if ok else "FAIL"}')
    return rows, bad, out
if __name__ == '__main__':
    mach = sys.argv[1]; tot = 0; badt = 0
    for p in sys.argv[2:]:
        r, b, out = check(p, mach); tot += r; badt += b
        for o in out: print(o)
    print(f'{mach}: {tot} witnesses, {badt} failures')
