# Build 382: cycle anatomy of the skew charts pi_n (x -> packed digit word), n <= NMAX.
# pi_n(x) = pi_N(x) mod 2^n is checked to depend only on x mod 2^n (compatibility).
# Lifting: each cycle of pi_n (rep x, length l) either SPLITS at level n+1
# (pi_{n+1}^l(x) = x: two cycles of length l) or DOUBLES (one cycle of length 2l).
# Block t = n (top bit n) then has eigenvalues: l-th roots of unity for each split
# cycle, roots of z^l = -1 for each doubled cycle. So
#   Tr M^(n) = #split fixed points - #doubled fixed points = Fix(pi_{n+1}) - Fix(pi_n)
#   det M^(n) = prod_split (-1)^(l-1) * prod_doubled (-1)^l = sgn(pi_{n+1}) sgn(pi_n).
# usage: cycles382.py NMAX out.json
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("sk", "/mnt/project-files/skewadic347/scripts/skewadic347.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)

def step_const(p, q, e):
    e = np.array([e[r] for r in range(q)], dtype=np.int64)
    def f(z):
        d = z % q
        return d, (p * z + e[d]) // q
    return f
def step_var(m):
    def f(z):
        d = z & 1
        return d, np.where(d == 1, (m * z + 1) >> 1, z >> 1)
    return f
def step_floor(z):
    d = z & 1; return d, z >> 1
def step_ceil(z):
    d = z & 1; return d, (z + d) >> 1

MACH = {
    "3/2 ceiling": (2, step_const(3, 2, {0: 0, 1: 1})),
    "3x+1": (2, step_var(3)),
    "5x+1": (2, step_var(5)),
    "7x+1": (2, step_var(7)),
    "9/8 relay": (8, step_const(9, 8, sk.M98.e)),
    "5/4 (B5)": (4, step_const(5, 4, sk.M54.e)),
    "floor wire": (2, step_floor),
    "ceiling wire": (2, step_ceil),
    "C1 4/2": (2, step_const(4, 2, {0: 0, 1: 0})),
}

def chart(name, N):
    q, st = MACH[name]; a = q.bit_length() - 1
    Nr = ((N + a - 1) // a) * a
    z = np.arange(1 << Nr, dtype=np.int64); pi = np.zeros(1 << Nr, dtype=np.int64)
    for t in range(Nr // a):
        d, z = st(z); pi += d << (a * t)
    return pi, Nr

def anatomy(name, NMAX):
    pi, Nr = chart(name, NMAX)
    x = np.arange(1 << Nr, dtype=np.int64)
    compat = all(np.array_equal(pi & ((1 << n) - 1), pi[x & ((1 << n) - 1)] & ((1 << n) - 1)) for n in range(1, Nr + 1))
    P = (pi[: 1 << NMAX] & ((1 << NMAX) - 1)).tolist()
    bij = len(set(P)) == len(P)
    res = {"compatible": bool(compat), "bijective": bool(bij), "levels": []}
    if not (compat and bij):
        res["image_size"] = [len(set(v & ((1 << n) - 1) for v in P[: 1 << n])) for n in range(1, min(NMAX, 16) + 1)]
        return res
    cyc = [(0, 1)]  # pi_0 on the one-point set
    fix_prev, sgn_prev = 1, 1
    fixed_pts = [0]
    for n in range(0, NMAX):
        mask = (1 << (n + 1)) - 1; new = []; split_fix = dbl_fix = 0; det = 1
        nsplit = 0; split_len = {}; dbl_len = {}
        for (r, l) in cyc:
            y = r
            for _ in range(l): y = P[y] & mask
            if y == r:
                new.append((r, l)); new.append((r + (1 << n), l)); nsplit += 1
                det *= (-1) ** (l - 1); split_fix += (l == 1)
                split_len[l] = split_len.get(l, 0) + 1
            else:
                new.append((r, 2 * l)); det *= (-1) ** l; dbl_fix += (l == 1)
                dbl_len[l] = dbl_len.get(l, 0) + 1
        cyc = new
        N1 = n + 1
        fix = sum(1 for (r, l) in cyc if l == 1)
        sgn = (-1) ** ((1 << N1) - len(cyc))
        hist = {}
        for (_, l) in cyc: hist[l] = hist.get(l, 0) + 1
        res["levels"].append({"N": N1, "Fix": fix, "sgn": sgn, "cycles": len(cyc), "Lmax": max(l for _, l in cyc),
                              "trace_block": fix - fix_prev, "trace_rule": split_fix - dbl_fix,
                              "det_block": sgn * sgn_prev, "det_rule": det,
                              "split_cycles": nsplit, "parent_cycles": len(cyc) - nsplit,
                              "fixed_points": sorted(r for (r, l) in cyc if l == 1) if fix <= 64 else None,
                              "len_hist": {str(k): v for k, v in sorted(hist.items())} if len(hist) <= 40 else None})
        fix_prev, sgn_prev = fix, sgn
    return res

if __name__ == "__main__":
    NMAX = int(sys.argv[1]); out = {}
    for name in MACH:
        r = anatomy(name, NMAX); out[name] = r
        if not r["levels"]:
            print(name, "compatible", r["compatible"], "bijective", r["bijective"], "image sizes", r.get("image_size")); continue
        bad = sum((L["trace_block"] != L["trace_rule"]) + (L["det_block"] != L["det_rule"]) for L in r["levels"])
        print("==", name, "compatible", r["compatible"], "| rule mismatches", bad)
        print("  N   Fix  sgn  TrBlk detBlk  cycles   Lmax  split/parent")
        for L in r["levels"]:
            print("  %2d %5d %+d %+5d %+3d %8d %8d  %d/%d" % (L["N"], L["Fix"], L["sgn"], L["trace_block"], L["det_block"],
                  L["cycles"], L["Lmax"], L["split_cycles"], L["parent_cycles"]))
        sys.stdout.flush()
    json.dump(out, open(sys.argv[2], "w"))
