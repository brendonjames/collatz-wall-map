#!/usr/bin/env python3
"""Build 385 controls. usage: ctrl385.py OUT SIEVE_BINARY_OR_NONE"""
import sys, subprocess, itertools, random
sys.path.insert(0, "/mnt/project-files/dual32_353/scripts")
sys.path.insert(0, "/mnt/project-files/pastfuture385/scripts")
import dual32_lib as lib
from pastfuture385 import T_cell
from mirror385 import Mirror

out = open(sys.argv[1], "w")
def w(s): out.write(s); out.flush()

w("== C1 commensurable collapse: multiplier not a unit mod the base\n")
for p, q, ks in ((2, 4, (3, 5, 6)), (8, 16, (2, 3, 4))):
    R = lib.SubRing(p, q)
    for k in ks:
        seen = set(tuple(R.encode(x, k)) for x in range(q ** k))
        w(f"  {p}/{q}, k={k}: distinct words over Z/{q}^k: {len(seen)} of {q ** k}; digits used {sorted(set(d for s in seen for d in s))}\n")

w("\n== C2 contracting control (3/4, digits {0, 3}): a positive integer survives by landing on a fixed point\n")
R = lib.SubRing(3, 4)
surv = [W for W in range(-20000, 20001) if set(R.encode(W, 80)) <= {0, 3}]
w(f"  survivors in [-20000, 20000]: {surv}; orbit of 1: {R.orbit(1, 4)} digits {R.encode(1, 4)}\n")

w("\n== C3 the same mirror machine with a digit set that is NOT the relay's: (8y - e)/9 with D = {1, 2} and D = {9}\n")
for D in ({1, 2}, {9}, {1, 9}):
    M = Mirror(8, 9, D, "test")
    s = [y for y in range(-3000, 3001) if all(d in D for d in M.encode(y, 120))]
    w(f"  D = {sorted(D)}: integer survivors in [-3000, 3000]: {s}  (prediction: exactly the fixed points -e, e in D, plus their D-preimages)\n")

w("\n== C4 the 5-adic odometer 4, 20, 100, 500, ...: exact triangular bijection, k <= 6\n")
for k in range(1, 7):
    Mod = 5 ** (k + 1); N = 4 * 5 ** (k - 1)
    split = all(len({(pow(2, n + N * s, Mod) // 5 ** k) % 5 for s in range(5)}) == 5 for n in range(N))
    allres = len({pow(2, n, 5 ** k) for n in range(N)}) == N
    w(f"  k={k}: 2^n mod 5^k hits all {N} units once for n < {N}: {allres}; the 5 lifts n + {N}s carry 5 distinct digits k: {split}\n")

w("\n== C5 the cell engine against the 383 tree sieve on [1, 10^6], T >= 38\n")
sv = sys.argv[2]
if sv != "NONE":
    res = subprocess.run([sv, "1", "1000000", "0", "38"], capture_output=True, text=True).stdout.split("\n")
    cands = [(int(l.split()[1]), int(l.split()[2])) for l in res if l.startswith("CAND")]
    mism = [(k, t, T_cell(k)) for k, t in cands if T_cell(k) != t]
    mine = sorted(k for k in range(1, 1000001) if T_cell(k) >= 38)
    w(f"  sieve reports {len(cands)} cells with T >= 38; T_cell disagrees on {len(mism)}; same set of cells: {sorted(k for k, _ in cands) == mine}\n")

w("\n== C6 blindspot harness selftest\n")
r = subprocess.run([sys.executable, "-I", "/mnt/project-files/harness294/blindspot_harness.py", "--selftest"], capture_output=True, text=True)
tail = (r.stdout + r.stderr).strip().split("\n")
w(f"  exit code {r.returncode}; last lines:\n" + "".join("    " + l + "\n" for l in tail[-6:]))
