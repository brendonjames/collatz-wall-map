#!/usr/bin/env python3
"""Build 334 controls, exact (Fractions / big ints only).
C2   critical 3/2 tube {(3/2)^t x} not in (1/3, 2/3): a generic residue-class sieve (same template mechanics as sievedz334.c,
     but with a two-piece retained set) must NOT kill the cells that hold the eternal odd-relay points xi(u0)/4.
C3   near-zero cell xi in (0,1): T(xi) = least t with (3/2)^t xi >= 1/2, checked exactly; and the C engine's cell 0 never dies.
C4   closed >= half-open, cell by cell, for every k0 in [1, 2*10^4] plus 2000 random 12-15 digit cells (big-int engine).
C5   rational xi = p/q (q <= 60, 0 < xi < 40): every one leaves (direct definition, exact) -- consistent with, but NOT implied by,
     the periodic-word theorem (a rational xi need not have a periodic word).
C6   planted survivor: a fake tube [0, 1) (everything survives) must give S(r) = 2^r in the generic sieve."""
import sys, math, random, subprocess
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/halftube334/scripts')
from champ334 import run as cellrun

def generic_sieve(pieces, r, lam_num=3, lam_den=2):
    """count classes R mod 2^r of n0 = floor(x0) that still hold a point x0 in [R, R+1) + 2^r Z with
    {(3/2)^t x0} in the retained pieces for t = 0..r. Retained pieces: list of (lo, hi, closed_hi) in [0,1].
    Works on the exact set of x0-intervals inside the cell [R, R+1) (template lemma: survival to step r depends on R only)."""
    alive = 0
    for R in range(1 << r):
        ivs = [(F(R), F(R + 1))]
        ok = True
        for t in range(r + 1):
            sc = F(lam_num, lam_den) ** t
            new = []
            for a, b in ivs:
                ya, yb = a * sc, b * sc
                for n in range(math.floor(ya), math.floor(yb) + 1):
                    for lo, hi, ch in pieces:
                        L, H = max(ya, n + lo), min(yb, n + hi)
                        if L < H or (ch and L == H):
                            new.append((L / sc, H / sc))
            # x0 = R+1 belongs to the next cell: drop a degenerate piece sitting exactly there (cell is [R, R+1))
            ivs = [(L, H) for L, H in new if not (L == H == R + 1)]
            if not ivs: ok = False; break
        alive += ok
    return alive

def main():
    out = []
    P = out.append
    # ---------------- C2 ----------------
    P("C2 critical 3/2 tube {(3/2)^t x} in [0,1/3] u [2/3,1] (closed), generic residue sieve on x0-cells")
    crit = [(F(0), F(1, 3), True), (F(2, 3), F(1), True)]
    for r in range(1, 11):
        s = generic_sieve(crit, r)
        P(f"  r = {r:2d}: alive classes {s:5d} / {1 << r:5d}  ratio {s / (1 << r):.4f}")
    # the cells holding xi(u0)/4 for odd u0 in [3, 31]: they must be alive to depth 60 (exact interval engine, single cell)
    def relay_x(u0, T=80):
        u = u0; s = F(u0)
        for t in range(T):
            e = -1 if u % 4 == 1 else 1
            s += F(2, 3) ** (t + 1) * F(e, 2)
            u = (3 * u - 1) // 2 if u % 4 == 1 else (3 * u + 1) // 2
        return s / 4, F(2, 3) ** T / 4
    def cell_alive(lo, hi, pieces, T):
        ivs = [(lo, hi)]
        for t in range(T + 1):
            sc = F(3, 2) ** t; new = []
            for a, b in ivs:
                ya, yb = a * sc, b * sc
                for n in range(math.floor(ya), math.floor(yb) + 1):
                    for l, h, ch in pieces:
                        L, H = max(ya, n + l), min(yb, n + h)
                        if L < H or (ch and L == H): new.append((L / sc, H / sc))
            ivs = new
            if not ivs: return t
        return None
    bad = 0
    for u0 in range(3, 32, 2):
        x, err = relay_x(u0)
        cell = math.floor(x)
        T = cell_alive(F(cell), F(cell + 1), crit, 60)
        P(f"  u0 = {u0:2d}: x = xi/4 ~ {float(x):.10f} in cell {cell}: engine verdict {'ALIVE to t=60' if T is None else 'DEAD at ' + str(T)}")
        bad += T is not None
    P(f"  C2 verdict: {'PASS (no eternal point killed)' if bad == 0 else 'FAIL'}")
    # ---------------- C6 planted ----------------
    P("\nC6 planted all-survive tube [0,1): generic sieve must keep every class")
    full = [(F(0), F(1), False)]
    ok6 = all(generic_sieve(full, r) == (1 << r) for r in range(1, 9))
    P(f"  S(r) = 2^r for r = 1..8: {ok6}")
    # generic sieve on the half tube itself must reproduce the S(r) of the C/spectrum engine (S counted on k0-classes)
    half_o = [(F(0), F(1, 2), False)]; half_c = [(F(0), F(1, 2), True)]
    so = [generic_sieve(half_o, r) for r in range(0, 11)]
    sc = [generic_sieve(half_c, r) for r in range(0, 11)]
    P(f"  generic sieve, half tube, classes mod 2^r alive through step r (r = 0..10): open {so}")
    P(f"                                                                       closed {sc}")
    # ---------------- C3 ----------------
    P("\nC3 near-zero cell: xi in (0,1), k stays 0 until (3/2)^t xi >= 1/2, then lands in [1/2, 3/4) and dies")
    allok = True
    for j in range(1, 41):
        xi = F(1, 10 ** j) if j <= 20 else F(7, 3 * 10 ** (j - 20)) / 10 ** 20
        t = 0
        while True:
            v = F(3, 2) ** t * xi
            if v - math.floor(v) >= F(1, 2): break
            t += 1
        pred = 0
        while F(3, 2) ** pred * xi < F(1, 2): pred += 1
        allok &= (t == pred)
        if j in (1, 2, 5, 10, 20, 30, 40):
            P(f"  xi = {'1e-' + str(j) if j <= 20 else '7/3e-' + str(j)}: T = {t}  log_(3/2)(1/(2 xi)) = {math.log(1 / (2 * float(xi)), 1.5):.3f}")
    P(f"  exact T = ceil(log_(3/2)(1/(2 xi))) for all 40 samples: {allok}")
    r = subprocess.run(['/tmp/b334/sievedz334', '0', '0', '0'], capture_output=True, text=True)
    P(f"  C engine on cell 0 (half-open): stdout '{r.stdout.splitlines()[0]}', stderr '{r.stderr.strip()}'  -> cell 0 is never declared dead (flagged, not counted)")
    # ---------------- C4 ----------------
    P("\nC4 closed >= half-open cell by cell")
    viol = 0; n = 0; gain = {}
    cells = list(range(1, 20001))
    random.seed(334)
    cells += [random.randrange(10 ** 11, 10 ** 15) for _ in range(2000)]
    for k in cells:
        To = cellrun(k, 0)[0]; Tc = cellrun(k, 1)[0]
        n += 1; viol += Tc < To; gain[Tc - To] = gain.get(Tc - To, 0) + 1
    P(f"  cells checked {n}, violations {viol}; distribution of T_closed - T_open: {dict(sorted(gain.items()))}")
    # ---------------- C5 ----------------
    P("\nC5 rational xi = p/q, q <= 60, 0 < xi < 40, direct definition {(3/2)^t xi} < 1/2")
    worst = (0, None); cnt = 0
    for q in range(1, 61):
        for p in range(1, 40 * q):
            if math.gcd(p, q) != 1: continue
            xi = F(p, q); t = 0; num, den = p, q
            while True:
                # (3/2)^t p/q exactly: num/den with num = p 3^t, den = q 2^t
                if 2 * (num % den) >= den: break
                t += 1; num *= 3; den *= 2
            cnt += 1
            if t > worst[0]: worst = (t, xi)
    P(f"  {cnt} rationals checked, all leave; longest stay T = {worst[0]} at xi = {worst[1]}")
    print("\n".join(out))

if __name__ == '__main__':
    main()
