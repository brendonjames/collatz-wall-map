#!/usr/bin/env python3
"""Build 386 E1 anatomy: decade champions of the upper tube = negative lower-tube cells k0 = -1 - m.
Uses champ334.anatomy (exact big ints / Fractions, same rules as the C engines) directly on the negative k0, then reads
everything back in m's own (upper-tube) coordinates: eps_t(m) = 1 - eps_t(k0), delta(m) = 1 - delta(k0).
usage: anatomy386.py OUT RAWDIR"""
import sys, glob, re
sys.dont_write_bytecode = True
sys.path.insert(0, "/mnt/project-files/halftube334/scripts")
from champ334 import anatomy, run
from fractions import Fraction as F

def factor_count(word, pat):
    return sum(1 for i in range(len(word) - len(pat) + 1) if word[i:i + len(pat)] == pat)

def main(out, rawdir):
    w = out.write
    rows = []
    for side in ("upper", "lower"):
        for d in range(1, 18):
            try: txt = open(f"{rawdir}/E1_{side}_d{d}.txt").read()
            except FileNotFoundError: continue
            mT = re.search(r"Tmax (\d+)", txt); mc = re.search(r"champion (-?\d+)", txt); mo = re.search(r"overflow (\d+)", txt)
            if not mT: continue
            Tm, ch, ov = int(mT.group(1)), int(mc.group(1)), int(mo.group(1))
            if ov:   # exact big-int fallback for cells the u128 engine flagged (never counted by the engine)
                for line in open(f"{rawdir}/E1_{side}_d{d}_ovf.txt"):
                    if not line.startswith("OVF"): continue
                    m = int(line.split()[1]); k0 = -1 - m if side == "upper" else m
                    T = run(k0, False)[0]
                    if T > Tm or (T == Tm and m < ch): Tm, ch = T, m
            rows.append((side, d, Tm, ch, ov))
    w("side  d  Tmax  champion  overflow\n")
    for r in rows: w(f"{r[0]:5s} {r[1]:2d} {r[2]:4d}  {r[3]}  {r[4]}\n")
    w("\n== anatomy of the upper-tube decade champions (m = champion, k0 = -1 - m)\n")
    for side, d, Tm, m, ovf in rows:
        if side != "upper": continue
        k0 = -1 - m
        T, word_k, dens_k, (lo, hi), fatal_k, mt = anatomy(k0, False)
        assert T == Tm, (d, T, Tm)
        word_m = "".join("1" if c == "0" else "0" for c in word_k)
        lo_m, hi_m = 1 - (hi - k0), 1 - (lo - k0)          # m's offset: xi_m = -xi_k, cell of m
        w(f"d={d:2d}  m = {m}  k0 = {k0}  T = {T}\n")
        w(f"    m's word (upper tube) {word_m}\n")
        w(f"    1-density of m's word {word_m.count('1') / len(word_m):.4f}; '00' factors {factor_count(word_m, '00')}; "
          f"'11' factors in k0's word {factor_count(word_k, '11')}; fatal tail of m (incl. the killing step) ...{''.join('1' if c == '0' else '0' for c in fatal_k.replace('*', ''))}\n")
        w(f"    m's surviving offset at the last alive step: m + ({float(lo_m):.15f}, {float(hi_m):.15f}] (upper tube (1/2, 1])\n")
    w("\n== ladder comparison (upper = negative k0 = -1 - m, m in [10^(d-1), 10^d))\n")
    U = {d: T for sd, d, T, m, o in rows if sd == "upper"}
    Lw = {d: T for sd, d, T, m, o in rows if sd == "lower"}
    for d, T in ((16, 137), (17, 136)): Lw.setdefault(d, T)     # 334's u128 + big-int fallback values
    wins = {"upper": 0, "lower": 0, "tie": 0}
    for d in sorted(U):
        if d in Lw:
            k = "upper" if U[d] > Lw[d] else "lower" if U[d] < Lw[d] else "tie"; wins[k] += 1
            w(f"  d={d:2d}: upper {U[d]:3d}  lower {Lw[d]:3d}  -> {k}\n")
    w(f"  decades won: {wins}\n")
    import numpy as np
    for name, D in (("upper", U), ("lower", Lw)):
        ds = [d for d in sorted(D) if d >= 5 and d in U and d in Lw]
        sl, ic = np.polyfit(ds, [D[d] for d in ds], 1)
        w(f"  {name}: least-squares slope over d = {ds[0]}..{ds[-1]}: {sl:.3f} steps per decade (prediction log 10 / log(4/3) = {np.log(10) / np.log(4 / 3):.4f})\n")
    w("\n== the lower ladder from this binary vs 334's table\n")
    ref = {1: 12, 2: 25, 3: 29, 4: 39, 5: 38, 6: 47, 7: 58, 8: 60, 9: 75, 10: 77, 11: 93, 12: 99, 13: 106, 14: 109, 15: 120, 16: 137, 17: 136}
    for side, d, Tm, m, ovf in rows:
        if side == "lower": w(f"  d={d:2d}: Tmax {Tm} champion {m}; 321/334 value {ref.get(d)}: {'match' if ref.get(d) == Tm else 'MISMATCH'}\n")

if __name__ == "__main__":
    main(open(sys.argv[1], "w"), sys.argv[2])
