#!/usr/bin/env python3
"""Build 389 E1.2: evict the four weight-8 ghost states that survive Build 357's engine at level 7 (L = C2 = 31104, N = 9).

A level-7 state is (class m mod 31104 with a1, exact low set E, i mod 31104, free residues F mod 31104).  Every real
solution in it has seven distinct exponents: E, plus one exponent x_r == F_r (mod 31104) for each free slot.
Each such exponent is either EXACT (x_r = F_r, the only value below 31104) or LIFTED (x_r = F_r + 31104 t, t >= 1).
So the state splits, with no loss, into (X, Y): X = exact slots, Y = lifted slots.  Distinctness: two equal residues
can't both be exact.  (Turning that rule off is the "distinctness OFF" control: then the ghost itself survives.)

For a split, A = 1 + sum_{E u X} 3^x is a fixed integer and the equation is
        2^i (1 + 2^m) = 3^a1 (A + sum_{y in Y} 3^y),     v2(right side) = i exactly.
Tests (each exact, each satisfied by every real solution with i >= c + 2):
  2-adic:  A + sum_Y 3^y == 0 (mod 2^(c+2))     (3^y mod 2^(c+2) needs y mod 2^c)
  prime p with ord_p(2) | 31104 and ord_p(3) | 2^c 3^6:
           (1 + 2^m) 2^i 3^-a1 == A + sum_Y 3^y (mod p)   (m, i known mod 31104; y known mod 2^c 3^6)
Each lifted y is enumerated over its residues mod 2^c 3^6 that reduce to F_r mod 2^7 3^5: 2^(c-7) * 3 options.
Meet in the middle over the lifted slots, keyed on (2-adic residue, all primes) by CRT.
usage: python3 -I partb389.py STATES.json C OUT [noDistinct]
"""
import sys, json, itertools, time
from math import gcd
import numpy as np

L7 = 31104
PRIMES_ALL = [257, 65537, 1459, 2917, 746497, 5038849]

def ordmod(g, p):
    n = p - 1; o = n; f = []; t = n; q = 2
    while q * q <= t:
        if t % q == 0:
            f.append(q)
            while t % q == 0: t //= q
        q += 1
    if t > 1: f.append(t)
    for q in f:
        while o % q == 0 and pow(g, o // q, p) == 1: o //= q
    return o

def usable(c):
    out = []
    for p in PRIMES_ALL:
        o2, o3 = ordmod(2, p), ordmod(3, p)
        if L7 % o2 == 0 and (2 ** c * 729) % o3 == 0: out.append((p, o2, o3))
    return out

def lhs_mod(state, p, plant=None):
    if plant is not None: return plant % p
    (_, a1, mres, Mm), E, ires, F = state
    return (1 + pow(2, mres, p)) * pow(2, ires, p) * pow(pow(3, a1, p), -1, p) % p

def options(r, c):
    """residues y mod 2^c 3^6 with y == r mod 2^7 3^5"""
    M = 2 ** c * 729
    return [y for y in range(r, M, L7)] if c >= 7 else None

def run_split(state, X, Yres, c, primes, plant=None):
    """returns list of surviving lift tuples (residues mod 2^c 3^6) for the lifted slots"""
    (_, a1, mres, Mm), E, ires, F = state
    A = 1 + sum(3 ** x for x in list(E) + list(X))
    N2 = 2 ** (c + 2)
    mods = [N2] + [p for p, _, _ in primes]
    R = 1
    for q in mods: R *= q
    tgt = {N2: (-A) % N2}
    for p, _, _ in primes: tgt[p] = (lhs_mod(state, p, plant) - A) % p
    t = 0
    for q, v in tgt.items():
        Mq = R // q; t = (t + v * Mq * pow(Mq, -1, q)) % R
    if not Yres: return [()] if t % R == 0 else []
    opts = [options(r, c) for r in Yres]
    h = len(Yres) // 2
    def half(idx):
        rows = list(itertools.product(*[opts[k] for k in idx]))
        s = [sum(pow(3, y, R) for y in row) % R for row in rows]
        return rows, s
    ia, ib = list(range(h)), list(range(h, len(Yres)))
    ra, sa = half(ia); rb, sb = half(ib)
    table = {}
    for row, s in zip(ra, sa): table.setdefault(s, []).append(row)
    out = []
    for row, s in zip(rb, sb):
        for ra_ in table.get((t - s) % R, ()):
            out.append(ra_ + row)
    return out

def splits(F, distinct=True):
    """all (X, Y) splits of the free slots; X = exact residues (distinct if `distinct`), Y = lifted"""
    n = len(F); seen = set()
    for mask in range(1 << n):
        X = tuple(sorted(F[k] for k in range(n) if mask >> k & 1)); Y = tuple(sorted(F[k] for k in range(n) if not mask >> k & 1))
        if (X, Y) in seen: continue
        seen.add((X, Y))
        if distinct and len(set(X)) < len(X): continue
        yield X, Y

def main():
    fn, c, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    distinct = not (len(sys.argv) > 4 and sys.argv[4] == 'noDistinct')
    d = json.load(open(fn)); o = open(outp, 'w'); w = o.write
    primes = usable(c)
    w(f"== Part B: c = {c} (lifted exponents read mod 2^{c} 3^6), 2-adic test mod 2^{c + 2} (valid for i >= {c + 2}), "
      f"distinctness {'ON' if distinct else 'OFF'}\n")
    w("primes on the board (p, 2-clock, 3-clock): " + ", ".join(f"({p}, {a}, {b})" for p, a, b in primes) + "\n")
    tot_alive = 0
    for st in d['states']:
        state = (tuple(st[0]), tuple(st[1]), st[2], tuple(st[3])); F = list(state[3])
        plant = st[4] if len(st) > 4 else None
        w(f"\nstate {state}" + (f"  [PLANT, i = {(plant & -plant).bit_length() - 1}]" if plant else "") + "\n")
        alive_splits = 0; nsplit = 0; t0 = time.time()
        for X, Y in splits(F, distinct):
            nsplit += 1
            surv = run_split(state, X, Y, c, primes, plant)
            if surv:
                alive_splits += 1
                w(f"  ALIVE split X = {list(X)}, Y = {list(Y)}: {len(surv)} lift tuples, e.g. {list(surv[0])}\n")
        w(f"  {nsplit} splits, {alive_splits} alive ({time.time() - t0:.1f} s)\n")
        tot_alive += alive_splits
    w(f"\nTOTAL alive splits: {tot_alive}\n"); o.close()
    print(open(outp).read()[-3000:])
main()
