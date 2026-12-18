# Build 483: the reverse-carry families.  Start from the block {0, ..., e-1} (sum of 3^r = (3^e - 1)/2) and repeatedly break one token
# 3^p into three tokens 3^(p-1).  A family is a multiset of k integers r (some may be negative) with sum 3^r = (3^e - 1)/2.
# Also: the one-residue lemma's spread (max r - min r) for each family; it must stay < min pairwise gcd of the modulus set.
import sys, json
from fractions import Fraction as Fr
def families(k):
    out = set()
    for e in range(1, k + 1):
        if (k - e) % 2: continue
        u = (k - e) // 2; layer = {tuple(range(e))}
        for _ in range(u):
            nl = set()
            for t in layer:
                for i in set(t):
                    l = list(t); l.remove(i); l += [i - 1] * 3; nl.add(tuple(sorted(l)))
            layer = nl
        for t in layer: out.add((t, e))
    return sorted(out)
if __name__ == '__main__':
    res = {}
    for k in range(2, 13):
        F = families(k)
        ok = all(sum(Fr(3) ** r for r in t) == Fr(3 ** e - 1, 2) for t, e in F)
        sp = max(max(t) - min(t) for t, e in F)
        res[k] = dict(count=len(F), fold_ok=ok, max_spread=sp)
        print(f'k = {k:2d}: {len(F):4d} families, all fold to (3^e - 1)/2: {ok}, max spread {sp}')
    json.dump(res, open(sys.argv[1], 'w'), indent=1) if len(sys.argv) > 1 else None
