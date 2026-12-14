#!/usr/bin/env python3
"""Build 386 P0: (1) the real shadow Xi is mirror-odd, exactly; it vanishes on every periodic point;
(2) S_upper(r) = S_lower(r) by the word flip, every endpoint convention, r = 1..24 (word-track counts, exact Fractions).
Shadow (335): z = y + c0, z' = (p z + c sigma)/q, tau_0 = sum_s (q/p)^(s+1) c sigma_s / q, Xi = z_0 + tau_0, (p/q)^t Xi = z_t + tau_t."""
import sys, itertools
from fractions import Fraction as F

RINGS = {   # name: (p, q, shift c0, c, forward rule y -> (e or None), mirror)
    "B32": (9, 8, 7, 2, lambda y: {3: 5, 7: 9}.get(y % 8), lambda y: -14 - y, lambda e: (9, 8, -1 if e == 5 else 1)),
    "B5":  (5, 4, 2, 1, lambda y: {1: 3, 3: 1}.get(y % 4), lambda y: -4 - y, lambda e: (5, 4, -1 if e == 1 else 1)),
}
def relay_word(name, y, cap):
    p, q, c0, c, rule, mir, sig = RINGS[name]; w = []
    while len(w) < cap:
        e = rule(y)
        if e is None: break
        w.append(e); y = (p * y + e) // q
    return w
def sigma(name, e): return RINGS[name][6](e)[2]
def Xi_trunc(name, y, word):
    p, q, c0, c, *_ = RINGS[name]
    return (y + c0) + sum(F(q, p) ** (s + 1) * F(c * sigma(name, e), q) for s, e in enumerate(word))
def Xi_periodic(name, y, word):     # exact: sigma periodic with period L
    p, q, c0, c, *_ = RINGS[name]; L = len(word); r = F(q, p) ** L
    head = sum(F(q, p) ** (s + 1) * F(c * sigma(name, e), q) for s, e in enumerate(word))
    return (y + c0) + head / (1 - r)

def part1(w):
    w("== P0.1a the real shadow Xi under the mirror\n")
    for name, (p, q, c0, c, rule, mir, sg) in RINGS.items():
        alph = sorted(set(v for v in ({3: 5, 7: 9} if name == "B32" else {1: 3, 3: 1}).values()))
        # periodic points r_W
        nz = 0; odd = 0; nw = 0
        for L in range(1, 13):
            for W in itertools.product(alph, repeat=L):
                C = sum(p ** (L - 1 - j) * q ** j * W[j] for j in range(L)); r = F(-C, p ** L - q ** L)
                X = Xi_periodic(name, r, W); nw += 1
                if X != 0: nz += 1
                Wm = tuple(alph[1] if e == alph[0] else alph[0] for e in W)
                Cm = sum(p ** (L - 1 - j) * q ** j * Wm[j] for j in range(L)); rm = F(-Cm, p ** L - q ** L)
                if rm != mir(r) or Xi_periodic(name, rm, Wm) != -X: odd += 1
        w(f"{name}: {nw} periodic points r_W (L <= 12): mirror sends r_W to r_flip(W) and Xi to -Xi: failures {odd}; "
          f"Xi(r_W) != 0 for {nz} of them  (every periodic point has Xi = 0 exactly)\n")
        # integers: finite-depth shadow along the whole finite relay
        bad = 0; n = 0; signs = {"pos y": [0, 0], "neg y": [0, 0]}
        lo, hi = (-200000, 200000)
        for y in range(lo, hi + 1):
            wd = relay_word(name, y, 400)
            if not wd: continue
            ym = mir(y); wm = relay_word(name, ym, 400)
            if len(wm) != len(wd) or Xi_trunc(name, ym, wm) != -Xi_trunc(name, y, wd): bad += 1
            n += 1
            X = Xi_trunc(name, y, wd)
            if y >= 0: signs["pos y"][X > 0] += 1
            elif y < mir(0): signs["neg y"][X > 0] += 1
        w(f"{name}: integers in [{lo}, {hi}] with a nonempty relay ({n}): Xi_m(mirror y) = -Xi_m(y) at m = relay length: failures {bad}; "
          f"sign of Xi_m: y >= 0 -> [#<=0, #>0] = {signs['pos y']}; y < mirror(0) -> {signs['neg y']}\n")
    # C2 odd relay: z = u, z' = (3z + sigma)/2, sigma = -1 if u = 1 mod 4 else +1 ; mirror -u
    bad = 0; zero = 0; nw = 0
    for L in range(1, 13):
        for S in itertools.product((-1, 1), repeat=L):
            C = sum(3 ** (L - 1 - j) * 2 ** j * S[j] for j in range(L)); r = F(-C, 3 ** L - 2 ** L)
            # check the word really is the odd relay's word of r
            y = r; ok = True
            for s in S:
                res = (y.numerator * pow(y.denominator, -1, 4)) % 4
                if (res == 1 and s != -1) or (res == 3 and s != 1): ok = False; break
                y = (3 * y + s) / 2
            head = sum(F(2, 3) ** (j + 1) * F(S[j], 2) for j in range(L)); X = r + head / (1 - F(2, 3) ** L)
            nw += 1; zero += (X == 0)
            if not ok or y != r: bad += 1
    w(f"C2 odd relay: {nw} periodic words: word check + exact return failures {bad}; Xi = 0 on {zero} of {nw}; mirror -u flips sigma, so Xi(-u) = -Xi(u) termwise\n")
    w("Why Xi = 0 on periodic points: (p/q)^L Xi = z_L + tau_L = z_0 + tau_0 = Xi, and (p/q)^L != 1.\n"
      "Same argument: any eternal relay with Xi != 0 has |z_t| = (p/q)^t |Xi| + O(1) -> infinity. For an integer y >= 0 on B32, Xi >= y + 7 - 2 > 0.\n\n")

def count_words(r, lo, lo_c, hi, hi_c):
    """number of words eps in {0,1}^t (t = 0..r) whose feasible set {delta_0 : delta_s in tube for s <= t} is nonempty.
    tube = (lo, hi) with closedness flags; delta' = (3/2) delta - eps/2."""
    counts = [0] * (r + 1)
    def nonempty(a, ac, b, bc): return a < b or (a == b and ac and bc)
    stack = [(0, lo, lo_c, hi, hi_c)]
    while stack:
        t, a, ac, b, bc = stack.pop()
        counts[t] += 1
        if t == r: continue
        for e in (0, 1):
            a2, b2 = F(3, 2) * a - F(e, 2), F(3, 2) * b - F(e, 2)
            # intersect with tube
            if a2 > lo or (a2 == lo and not lo_c): na, nac = a2, ac
            elif a2 < lo: na, nac = lo, lo_c
            else: na, nac = lo, lo_c and ac
            if b2 < hi or (b2 == hi and not hi_c): nb, nbc = b2, bc
            elif b2 > hi: nb, nbc = hi, hi_c
            else: nb, nbc = hi, hi_c and bc
            if nonempty(na, nac, nb, nbc): stack.append((t + 1, na, nac, nb, nbc))
    return counts

def part2(w, R):
    w(f"== P0.1b S_upper(r) vs S_lower(r), word-track counts, r = 0..{R}\n")
    h = F(1, 2)
    tubes = {"lower [0,1/2)": (0, True, h, False), "lower (0,1/2)": (0, False, h, False), "lower [0,1/2]": (0, True, h, True),
             "lower (0,1/2]": (0, False, h, True),
             "upper (1/2,1]": (h, False, 1, True), "upper (1/2,1)": (h, False, 1, False), "upper [1/2,1]": (h, True, 1, True),
             "upper [1/2,1)": (h, True, 1, False)}
    C = {k: count_words(R, F(v[0]), v[1], F(v[2]), v[3]) for k, v in tubes.items()}
    for k in tubes: w(f"  {k:15s}: {C[k]}\n")
    pairs = [("lower [0,1/2)", "upper (1/2,1]"), ("lower (0,1/2)", "upper (1/2,1)"), ("lower [0,1/2]", "upper [1/2,1]"),
             ("lower (0,1/2]", "upper [1/2,1)"), ("lower (0,1/2)", "lower [0,1/2)"), ("upper (1/2,1)", "upper (1/2,1]")]
    for a, b in pairs:
        mism = [r for r in range(R + 1) if C[a][r] != C[b][r]]
        w(f"  {a} vs {b}: mismatches at r = {mism}\n")
    w("flip: delta -> 1 - delta, eps -> 1 - eps sends delta' = (3/2)delta - eps/2 to itself (1 - 3/2 + 1/2 = 0), and sends\n"
      "[0,1/2) <-> (1/2,1], (0,1/2) <-> (1/2,1), [0,1/2] <-> [1/2,1], (0,1/2] <-> [1/2,1): word counts equal termwise.\n")
    # cross-check the word count against the 334 engine count S(r) from its raw file when present
    try:
        txt = open("/mnt/project-files/halftube334/raw/P0_sieve_counts.txt").read()
        w("  334 engine S(r) file (first lines):\n" + "".join("    " + l + "\n" for l in txt.strip().split("\n")[:6]))
    except Exception as ex:
        w(f"  (334 count file not read: {ex})\n")

if __name__ == "__main__":
    out = open(sys.argv[1], "w")
    def w(s): out.write(s); out.flush()
    part1(w); part2(w, int(sys.argv[2]))
