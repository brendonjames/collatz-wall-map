#!/usr/bin/env python3
"""P0.2: anatomy of the closed tube's extra classes.  Same class-tree walk as Build 334's spectrum334.py (closed rules), with
every branch tagged 'interval' or 'point'.  Per level r: S_open(r), S_closed(r), Delta(r) = S_closed - S_open,
births(r) = point branches born at step r, point-only classes (alive in closed only through point branches),
and overlap classes (point branch inside an open-alive class)."""
import sys
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 26
So = [0] * (RMAX + 1); Sc = [0] * (RMAX + 1); births = [0] * (RMAX + 2); ponly = [0] * (RMAX + 1); overlap = [0] * (RMAX + 1)
npts = [0] * (RMAX + 1)
stack = [(0, [(0, 0, 1, 'I')])]
while stack:
    t, br = stack.pop()
    Sc[t] += 1
    hasI = any(b[3] == 'I' and b[1] < b[2] for b in br)   # a genuine half-open interval branch
    hasP = any(b[3] == 'P' or b[1] == b[2] for b in br)
    npts[t] += sum(1 for b in br if b[3] == 'P')
    if hasI: So[t] += 1
    else: ponly[t] += 1
    if hasI and any(b[3] == 'P' for b in br): overlap[t] += 1
    if t == RMAX: continue
    D = 1 << (t + 1)
    for c in (0, 1):
        nb = []
        for (k, A, B, typ) in br:
            k += c * 3 ** t; eps = k & 1
            if eps == 1 and A == 0:
                nb.append(((3 * k - 1) // 2, D, D, 'P')); births[t + 1] += 1
            A2 = max(3 * A - eps * D, 0); B2 = min(3 * B - eps * D, D)
            if A2 <= B2: nb.append(((3 * k + eps) // 2, A2, B2, typ if A2 < B2 else ('P' if typ == 'P' else 'I')))
        if nb: stack.append((t + 1, nb))
print(f"{'r':>3} {'S_open':>9} {'S_closed':>9} {'Delta':>8} {'births':>7} {'cum births':>10} {'point-only':>10} {'overlap':>8} {'Delta/(3/2)^r':>14} {'Sc/(3/2)^r':>11}")
cum = 0
for r in range(RMAX + 1):
    cum += births[r]
    print(f"{r:>3} {So[r]:>9} {Sc[r]:>9} {Sc[r]-So[r]:>8} {births[r]:>7} {cum:>10} {ponly[r]:>10} {overlap[r]:>8} {(Sc[r]-So[r])/1.5**r:>14.6f} {Sc[r]/1.5**r:>11.6f}")
