"""Build 456 P0: exact reach sets of r-term sums of powers of 2 modulo F = 2^n + 1 (n = 16: 65537, n = 8: 257), under parity masks.
2^x mod F = (-1)^floor(x/n) 2^(x mod n), and x mod n has the parity of x (n even).  So an r-term sum is a sum of r signed powers
+-2^e (e < n), with the odd-e count o fixed.  Exponents may repeat mod 2n (distinct integers can share a residue).
Reach(n, r, O) = #{ residues mod F : some r signed powers with #odd e in O sum to it }.  Computed by dynamic programming over
(count of odd, count of even) terms with numpy boolean residue vectors."""
import sys, json
import numpy as np
def reach_table(n, rmax):
    F = 2 ** n + 1
    odd = [p % F for e in range(1, n, 2) for p in (2 ** e, F - 2 ** e)]
    even = [p % F for e in range(0, n, 2) for p in (2 ** e, F - 2 ** e)]
    R = {(0, 0): np.zeros(F, bool)}; R[(0, 0)][0] = True
    def add(v, steps):
        out = np.zeros(F, bool)
        for s in steps: out |= np.roll(v, s)
        return out
    for tot in range(1, rmax + 1):
        for o in range(tot + 1):
            e = tot - o
            R[(o, e)] = add(R[(o - 1, e)], odd) if o > 0 else add(R[(o, e - 1)], even)
    return F, {k: v for k, v in R.items()}
out = {}
for n in (8, 16):
    F, R = reach_table(n, 6)
    out[n] = {}
    for r in range(1, 7):
        row = {o: int(R[(o, r - o)].sum()) for o in range(r + 1)}
        out[n][r] = row
        print(f'F = {F}, r = {r}: reach by odd-count o: {row}', flush=True)
    # the two masks 425/391 used
    print(f'F = {F}: r = 3, o in (1, 3)? -> {int((R[(1,2)] | R[(3,0)]).sum())};  r = 3, o in (0, 3): {int((R[(0,3)] | R[(3,0)]).sum())};'
          f' r = 3, o = 1: {int(R[(1,2)].sum())};  r = 4, o in (1, 4): {int((R[(1,3)] | R[(4,0)]).sum())};  r = 4 any: {int(sum(R[(o, 4 - o)] for o in range(5)).astype(bool).sum())}')
    np.save(f'/tmp/reach_{n}.npy', np.array([R[(o, r - o)] for r in range(1, 7) for o in range(r + 1)]))
json.dump({str(k): {str(r): v for r, v in d.items()} for k, d in out.items()}, open('/mnt/project-files/reach65537_456/raw/P0_reach.json', 'w'))
