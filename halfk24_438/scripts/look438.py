#!/usr/bin/env python3
"""Build 438 E2b: 1-step lookahead in the 388 half-tube beam.
Pool = all children of the beam (388's snapshot engine, imported read-only).  The 388 beam keeps the top W by T.
Lookahead: pre-select the top PRE*W by T, expand each one level (its own children x + 2^a), and rank by
   score = (best child depth, own T, -x)   ["how deep can this member's NEXT bit go"],
keep W.  Witnesses are the members' own T (every reported L(K) is a real integer of weight exactly K).
usage: look438.py W KTOP PRE OUT"""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/halfsteer388/scripts')
from halfsteer388 import seed, children
W, KT, PRE, OUT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
o = open(OUT, 'w'); w = o.write
w(f"== half-tube beam W = {W}, 1-step lookahead (pre-select {PRE}W by T), K = 1..{KT}\nK L_beam n_pool champion_bits\n")
beam = [seed(1)]; t0 = time.time()
for K in range(1, KT + 1):
    best = max(beam, key=lambda c: (c[2], -c[0]))
    bits = [i for i in range(best[0].bit_length()) if best[0] >> i & 1]
    w(f"{K} {best[2]} {len(beam)} {' '.join(map(str, bits))}\n"); o.flush()
    if K == KT: break
    seen = {}
    for mem in beam:
        for c in children(mem):
            if c[0] not in seen: seen[c[0]] = c
    pool = sorted(seen.values(), key=lambda c: (-c[2], c[0]))[:PRE * W]
    scored = []
    for c in pool:
        ch = children(c); bc = max((g[2] for g in ch), default=0)
        scored.append(((-bc, -c[2], c[0]), c))
    scored.sort(key=lambda s: s[0])
    beam = [c for _, c in scored[:W]]
w(f"# wall {time.time() - t0:.1f} s\n"); o.close()
