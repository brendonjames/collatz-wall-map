# Build 382 E1: the mod-4 fixed-point law for mx+1 parity charts, m odd.
# Lemma: g_1(b0=1) = ((m+1)/2) mod 2, and pi(2y) = 2 pi(y). So for m = 1 mod 4 the only
# fixed points of pi_N are 0 and 2^(N-1) (Fix = 2 for every N); for m = 3 mod 4 odd fixed points exist.
# Also: survivors of the level-n fixed points that still have a fixed descendant at level NMAX.
# usage: modfour382.py NMAX
import sys, importlib.util
spec = importlib.util.spec_from_file_location("cy", "/mnt/project-files/blocksieve382/scripts/cycles382.py")
cy = importlib.util.module_from_spec(spec); spec.loader.exec_module(cy)
NMAX = int(sys.argv[1])
for m in (1, 3, 5, 7, 9, 11, 13, 15, 17, 19):
    name = "%dx+1" % m
    cy.MACH[name] = (2, cy.step_var(m))
    r = cy.anatomy(name, NMAX); L = r["levels"]
    fx = [l["Fix"] for l in L]; sg = [l["sgn"] for l in L]; dets = [l["det_block"] for l in L]
    pi, _ = cy.chart(name, NMAX); P = (pi & ((1 << NMAX) - 1)).tolist()
    top = [x for x in range(1 << NMAX) if P[x] == x]
    surv = {n: len(set(x & ((1 << n) - 1) for x in top)) for n in (4, 8, 12, 16)}
    print("m=%2d (m mod 4 = %d): Fix(pi_N) N=1..%d: %s" % (m, m % 4, NMAX, fx))
    print("      sgn(pi_N): %s ; det of blocks t>=3 all +1: %s ; level-n fixed points with a fixed descendant at N=%d: %s"
          % ("".join("+" if s > 0 else "-" for s in sg), all(d == 1 for d in dets[3:]), NMAX, surv))
