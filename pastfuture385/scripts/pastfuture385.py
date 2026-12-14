#!/usr/bin/env python3
"""Build 385, E1.2: bi-infinite past | future words around x0 on the 3/2 half tube.
Future: half-open cell [x0, x0 + 1/2), x -> (3x + eps)/2 = ceil(3x/2); offsets [A/D, B/D), D = 2^(t+1);
        A' = max(3A - eps D, 0), B' = min(3B - eps D, D); dies at the first step with A >= B. F(x0) = T_cell(x0).
        (Same rules as the 334 engine / champ334.py half-open branch.)
Past:   x -> (2x - tau)/3, tau = 2x mod 3; tau = 2 (x = 1 mod 3) means no integer parent. P(x0) = number of {0,1} steps.
Exact integers only."""
import sys
from fractions import Fraction as Fr

def T_cell(k):
    A, B, t = 0, 1, 0
    while True:
        D = 1 << (t + 1); e = k & 1
        A, B = max(3 * A - e * D, 0), min(3 * B - e * D, D)
        k = (3 * k + e) >> 1; t += 1
        if A >= B: return t

def T_cell_word(k):
    """T and the parity word eps_0..eps_{T-1}"""
    A, B, t, w = 0, 1, 0, []
    while True:
        D = 1 << (t + 1); e = k & 1; w.append(e)
        A, B = max(3 * A - e * D, 0), min(3 * B - e * D, D)
        k = (3 * k + e) >> 1; t += 1
        if A >= B: return t, w

def past(x):
    taus = []; xs = [x]
    while True:
        tau = (2 * x) % 3
        if tau == 2: return taus, xs
        x = (2 * x - tau) // 3; taus.append(tau); xs.append(x)

def Phi_lt_34(w, m):
    """Phi_0(m) = sum_{s<m} eps_s (2/3)^s < 3/4, exactly"""
    return sum(Fr(w[s] * 2 ** s, 3 ** s) for s in range(m)) < Fr(3, 4)

CHAMPS = [4, 53, 149, 8101, 690773, 9547742, 13272845, 60983717, 396683704, 5328275054, 27255143437, 704731028141,
          8255931584461, 62715017180782, 119619616250377, 9850069454682037, 14775104182023056]

def main(out, N):
    w = out.write
    T = [0] * (N + 1)
    for x in range(1, N + 1): T[x] = T_cell(x)
    # sieve cross-check on small decades (histograms) is done in the controls; here self-consistency
    from collections import Counter
    Pc = Counter(); t0c = Counter(); law0 = law1 = 0; phi_ok = 0; phi_n = 0
    jointPF = Counter(); headgain = Counter()
    maxgap1 = Counter()
    for x in range(1, N + 1):
        taus, xs = past(x); p = len(taus); Pc[p] += 1
        if p >= 1:
            xm = xs[1]
            if taus[0] == 0:
                t0c[0] += 1
                if T[xm] == T[x] + 1: law0 += 1
            else:
                t0c[1] += 1
                Tx, wd = T_cell_word(x)
                pred = Phi_lt_34(wd, Tx - 1)   # predicted: T(x_-1) = T(x0) + 1 iff Phi_0(T-1) < 3/4
                got = (T[xm] == T[x] + 1)
                phi_n += 1; phi_ok += (pred == got)
                if T[xm] <= T[x] + 1: law1 += 1
                maxgap1[T[x] + 1 - T[xm]] += 1
            head = xs[-1]; headgain[min(T[head] - T[x] - p, 0) if False else (T[head] - T[x], p)] += 0
    w(f"== E1.2 census x0 in [1, {N}]\n")
    w(f"P(x0) distribution: {dict(sorted(Pc.items()))}\n")
    w(f"P >= 1 split by tau_0: tau_0 = 0: {t0c[0]}, tau_0 = 1: {t0c[1]}\n")
    w(f"tau_0 = 0 law  T(x_-1) = T(x0) + 1 exactly: holds {law0} of {t0c[0]}\n")
    w(f"tau_0 = 1: T(x_-1) <= T(x0) + 1 always: holds {law1} of {t0c[1]}; "
      f"criterion [T(x_-1) = T(x0)+1  <=>  Phi_0(T(x0)-1) < 3/4] agrees on {phi_ok} of {phi_n}\n")
    w(f"tau_0 = 1: deficit T(x0) + 1 - T(x_-1) distribution: {dict(sorted(maxgap1.items()))}\n")
    # past + future along the whole {0,1} past: T(x_-j) vs T(x0) + j
    stretch = Counter(); full = 0
    for x in range(1, N + 1):
        taus, xs = past(x); p = len(taus)
        if p == 0: continue
        gain = T[xs[-1]] - T[x]
        stretch[(p, gain)] += 1
        if gain == p: full += 1
    w(f"head x_-P vs x0: T(head) - T(x0) = P exactly (the whole stitched word lives) for {full} of {sum(stretch.values())} x0 with P >= 1\n")
    byp = {}
    for (p, g), c in stretch.items(): byp.setdefault(p, Counter())[g] += c
    for p in sorted(byp):
        w(f"  P = {p}: gain T(head) - T(x0) distribution {dict(sorted(byp[p].items()))}\n")
    # records
    rec = []; best = -1
    for x in range(1, N + 1):
        if T[x] > best: best = T[x]; rec.append(x)
    w(f"\nrecords (T(x0) > T(y) for all 1 <= y < x0) in [1, {N}]: {len(rec)}\n")
    viol = 0
    for x in rec:
        taus, xs = past(x); p = len(taus)
        if p == 0: kind = "P=0 (x0 = 1 mod 3)"
        elif taus[0] == 1: kind = f"tau0=1, T(x_-1) = {T[xs[1]]} <= T(x0) = {T[x]}" + ("" if T[xs[1]] <= T[x] else " VIOLATION")
        else: kind = "tau0=0 VIOLATION"
        if "VIOLATION" in kind: viol += 1
        Tx, wd = T_cell_word(x)
        w(f"  x0 = {x:8d}  T = {T[x]:3d}  P = {p}  {kind}  Phi_0(T-1) {'<' if Phi_lt_34(wd, Tx-1) else '>='} 3/4\n")
    w(f"record-law violations: {viol}\n")
    # decade / champion list
    w("\n== champions (decade least champions from 321/334)\n")
    for x in CHAMPS:
        Tx, wd = T_cell_word(x); taus, xs = past(x); p = len(taus)
        parts = [f"x0 = {x}", f"T = {Tx}", f"P = {p}", f"past taus (tau_0 first) {taus}"]
        if p >= 1:
            xm = xs[1]; Tm = T_cell(xm)
            parts.append(f"tau_0 = {taus[0]}, x_-1 = {xm}, T(x_-1) = {Tm}")
            same_dec = len(str(xm)) == len(str(x))
            parts.append(f"x_-1 in same decade: {same_dec}")
            parts.append(f"Phi_0(T-1) {'<' if Phi_lt_34(wd, Tx-1) else '>='} 3/4")
        else:
            parts.append("x0 = 1 mod 3: no integer parent")
        w("  " + "; ".join(parts) + "\n")

if __name__ == "__main__":
    main(open(sys.argv[1], "w"), int(sys.argv[2]))
