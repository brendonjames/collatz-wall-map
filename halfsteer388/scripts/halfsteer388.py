#!/usr/bin/env python3
"""Build 388 E1: far-bit beam steering on the 3/2 half tube (half-open cells), exact big integers.

usage: python3 -I halfsteer388.py W KTOP SCORE OUT
  W      beam width (members kept per weight)
  KTOP   last weight
  SCORE  T      rank children by cell depth T (ties: smaller integer)
         slack  rank by T + (T - 1 - topbit)/2  (keeps members with room for far bits)
State of a member x (odd, weight K): topbit tb, cell depth T, and the exact state after tb + 1 steps.
Snapshot trick (334's template lemma): x and x + 2^a share their first a skew digits, and at step a the child's k is
the parent's k plus 3^a, with the same cell.  So every child x + 2^a, a in [tb + 1, T - 1], starts from the parent's
snapshot at step a instead of from scratch.  Children with a >= T die exactly when x does and are never useful.
Step rule (half-open, bottom always 0): at step t, D = 2^(t+1), eps = k mod 2; eps = 1 needs 3B > D;
B' = min(3B - eps D, D); k' = (3k + eps)/2.  Death at step t gives T = t + 1.
"""
import sys, time

def run_from(k, B, t):
    """alive after t steps with state (k, B).  returns (T, k1, B1) where (k1, B1) is the state after t + 1 steps
    (None if the very next step kills it)."""
    first = None
    while True:
        D = 1 << (t + 1); e = k & 1
        if e and 3 * B <= D: return t + 1, first
        B = 3 * B - (D if e else 0)
        if B > D: B = D
        k = (3 * k + e) >> 1; t += 1
        if first is None: first = (k, B)

def seed(x):
    """member record for an integer x from scratch"""
    k, B, t = x, 1, 0; tb = x.bit_length() - 1; snap = None
    while True:
        D = 1 << (t + 1); e = k & 1
        if e and 3 * B <= D: return (x, tb, t + 1, snap)
        B = min(3 * B - (D if e else 0), D); k = (3 * k + e) >> 1; t += 1
        if t == tb + 1: snap = (k, B)

def children(mem):
    x, tb, T, snap = mem
    if snap is None or T - 1 < tb + 1: return []
    k, B = snap; t = tb + 1; out = []; P3 = 3 ** t
    while t <= T - 1:
        # child x + 2^t from the snapshot at step t
        Tc, first = run_from(k + P3, B, t)
        if Tc > t + 1 or first is not None:
            out.append((x + (1 << t), t, Tc, first))
        else:
            out.append((x + (1 << t), t, Tc, None))
        # advance the parent one step
        D = 1 << (t + 1); e = k & 1
        B = min(3 * B - (D if e else 0), D); k = (3 * k + e) >> 1; t += 1; P3 *= 3
    return out

def main():
    W, KT, SC, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    o = open(OUT, "w"); w = o.write
    w(f"== half-tube beam W = {W}, score {SC}, K = 1..{KT}\n")
    w("K L_beam slack_best n_children champion_bits\n")
    beam = [seed(1)]; t0 = time.time()
    key = (lambda c: (-c[2], c[0])) if SC == "T" else (lambda c: (-(c[2] + (c[2] - 1 - c[1]) / 2), -c[2], c[0]))
    for K in range(1, KT + 1):
        best = max(beam, key=lambda c: (c[2], -c[0]))
        bits = [i for i in range(best[0].bit_length()) if best[0] >> i & 1]
        w(f"{K} {best[2]} {best[2] - 1 - best[1]} {len(beam)} {' '.join(map(str, bits))}\n"); o.flush()
        if K == KT: break
        seen = {}; 
        for mem in beam:
            for c in children(mem):
                if c[0] not in seen: seen[c[0]] = c
        cand = sorted(seen.values(), key=key)
        beam = cand[:W]
    w(f"# wall {time.time() - t0:.1f} s\n"); o.close()

if __name__ == "__main__":
    main()
