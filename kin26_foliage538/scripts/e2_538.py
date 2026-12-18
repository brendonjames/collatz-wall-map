#!/usr/bin/env python3
"""Build 538 E2: does correlation ALONG lineages explain 15x+1's fat foliage?
Engine = 498's E2 tree (434/469; exact gmpy2): residue x mod 2^n carries Y = T^n(x), U = #odd steps; it splits iff Y is even;
child b: Y' = T(Y + b m^U), U' = U + b.  Line nodes = residues of 0, 2^k c, 2^k d; every other node belongs to the foliage
subtree of the root where it fell off a line.
Measured here, over foliage nodes at depths D0 <= n < D1:
  state s = (Y mod 16, m^U mod 16) of a SPLITTER (Y even);  A[s][s'] = mean number of splitting children in state s' per
  splitter in state s (the parent-to-child mean matrix of a multi-type branching chain);  rho(A) = its spectral radius.
  If lineages had no memory beyond their own state, rho would be the per-level growth of the foliage, and the chain
  v A^(a-1) (v = state mix of splitting roots at birth) would predict the mean foliage size at age a.  We compare that
  prediction with the measured mean subtree size (498: 3.68 for 15x+1 against about 1.5 for 7x+1 at a = 128).
  Lethal control: a chain built on the marginal state mix only (rank-1 A = c u^T, no lineage memory) is also reported.
usage: e2_538.py m NMAX D0 D1 J0 J1 OUT"""
import sys, json
from fractions import Fraction
from collections import defaultdict, Counter
sys.dont_write_bytecode = True
import numpy as np
import gmpy2
from gmpy2 import mpz
m, NMAX, D0, D1, J0, J1, OUTF = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
j_ = m.bit_length(); assert m == 2 ** j_ - 1
cores = [Fraction(-1, 2 ** (j_ - 1) - 1), Fraction(2 ** (j_ - 1) - 1, 2 ** j_ - 1)]
MOD = 1 << (NMAX + 1)
def res(c): return (c.numerator * pow(c.denominator, -1, MOD)) % MOD
fam = {0}
for c in cores:
    r = res(c)
    for k in range(NMAX + 1): fam.add((r << k) % MOD)
LN = {n: {f % (1 << n) for f in fam} for n in range(1, NMAX + 2)}
MP = [mpz(m) ** u for u in range(NMAX + 2)]
def T(y): return (m * y + 1) >> 1 if y & 1 else y >> 1
Mcls = sorted({int(MP[u] % 16) for u in range(64)})
states = [(y, c) for y in range(0, 16, 2) for c in Mcls]; SI = {s: i for i, s in enumerate(states)}; NS = len(states)
par = Counter(); trans = defaultdict(Counter); rootmix = Counter(); rootleaf = 0
size = defaultdict(int); last = {}; birth = {}; nid = 0
lvl = [(mpz(0), mpz(0), 0, -1), (mpz(1), T(mpz(1)), 1, -1 if 1 in LN[1] else 0)]
for n in range(1, NMAX + 1):
    for x, Y, U, rid in lvl:
        if rid >= 0:
            jb = birth[rid]
            if J0 <= jb <= J1 and n - jb <= 160: size[n - jb] += 1
            if n == jb and J0 <= jb <= J1:
                if Y & 1: rootleaf += 1
                else: rootmix[SI[(int(Y % 16), int(MP[U] % 16))]] += 1
    if n == NMAX: break
    nxt = []
    for x, Y, U, rid in lvl:
        if Y & 1: continue
        s = SI[(int(Y % 16), int(MP[U] % 16))] if (rid >= 0 and D0 <= n < D1) else None
        if s is not None: par[s] += 1
        for b in (0, 1):
            xc = x + (b << n); Yc = T(Y + b * MP[U]); Uc = U + b
            if s is not None and not (Yc & 1): trans[s][SI[(int(Yc % 16), int(MP[Uc] % 16))]] += 1
            if rid == -1:
                if int(xc) in LN[n + 1]: nxt.append((xc, Yc, Uc, -1))
                else:
                    nid += 1; birth[nid] = n + 1; nxt.append((xc, Yc, Uc, nid))
            else: nxt.append((xc, Yc, Uc, rid))
    lvl = nxt
A = np.zeros((NS, NS))
for s in range(NS):
    if par[s]:
        for s2, c in trans[s].items(): A[s][s2] = c / par[s]
ev = np.linalg.eigvals(A); rho = max(abs(ev))
tot = sum(par.values()); u = np.array([par[s] / tot for s in range(NS)])
fert = A.sum(axis=1); marg = float(u @ fert)               # one-node mean splitting children per splitter
# lineage-free control: each child's state drawn from the pooled child-state mix, fertility kept per state
cm = A.sum(axis=0); cm = cm / cm.sum(); A0 = np.outer(fert, cm); rho0 = max(abs(np.linalg.eigvals(A0)))
nroots = {a: sum(1 for r, j in birth.items() if J0 <= j <= J1 and j + a <= NMAX) for a in range(0, 161)}
meas = {a: size[a] / nroots[a] for a in range(0, 161) if nroots.get(a)}
nr = rootleaf + sum(rootmix.values()); v = np.array([rootmix[s] / nr for s in range(NS)])
def pred(Am, a):    # mean nodes at age a from a root: 1 at a = 0, 2 * (splitters at age a - 1) after
    if a == 0: return 1.0
    return 2.0 * float(v @ np.linalg.matrix_power(Am, a - 1) @ np.ones(NS))
L = []
def P(s): print(s, flush=True); L.append(s)
P(f'm = {m}: foliage splitters measured at depths {D0}..{D1 - 1}: {tot}; states (Y mod 16, m^U mod 16): {NS}; m^U mod 16 in {Mcls}')
P(f'  one-node mean splitting children per splitter (marginal mix): {marg:.5f}')
P(f'  spectral radius of the {NS}x{NS} parent-to-child mean matrix: rho = {rho:.5f}')
P(f'  lineage-free control (child state from the pooled mix): rho0 = {rho0:.5f}')
P(f'  root state mix: {nr} roots born at j = {J0}..{J1}, {rootleaf / nr:.3f} born as leaves')
for a in (1, 2, 4, 8, 16, 32, 64, 128):
    if a in meas: P(f'  age {a}: measured mean size {meas[a]:.3f}; chain prediction {pred(A, a):.3f}; lineage-free prediction {pred(A0, a):.3f}')
rows = [' '.join(f'{A[s][s2]:.3f}' for s2 in range(NS)) for s in range(NS)]
P('  matrix rows (parent state -> mean splitting children per child state), states in order ' + ' '.join(f'{y},{c}' for y, c in states))
for s in range(NS): P(f'    {states[s]} (n = {par[s]}): ' + rows[s])
json.dump({'m': m, 'rho': float(rho), 'rho0': float(rho0), 'marg': marg, 'states': states, 'A': A.tolist(), 'par': [par[s] for s in range(NS)],
           'meas': meas, 'pred': {a: pred(A, a) for a in (1, 2, 4, 8, 16, 32, 64, 128)}, 'pred0': {a: pred(A0, a) for a in (1, 2, 4, 8, 16, 32, 64, 128)}},
          open(OUTF + '.json', 'w'))
open(OUTF + '.txt', 'w').write('\n'.join(L) + '\n')
