#!/usr/bin/env python3
"""Build 438 P0: odd-core weights of the 34 decade champions (17 lower = 334/386 half-open ladder, 17 upper = 386 mirror).
k0 = 2^B u (u odd); T(k0) = B + T(3^B u) exactly (387 P0.2c: each zero digit maps the full cell onto a superset of itself).
Lower: K = popcount(3^B u).  Upper (k0 = -1 - m < 0): the core c = 3^B u is a negative odd integer, whose binary expansion
ends in infinitely many 1s; its sparse measure is the number of ZERO bits, K = popcount(-1 - c) (the mirror k -> -1 - k
commutes with ceil(3k/2) and flips every letter, so zero-weight is the upper tube's weight).
Compares T(core) with the sparse-weight saddle line 11.949 K and, for lower cores with K <= 22, with 387's exact H_max(K).
usage: p0_438.py"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/pastfuture385/scripts')
from pastfuture385 import T_cell
LOWER = [4, 53, 149, 8101, 12152, 690773, 9547742, 60983717, 396683704, 5328275054, 27255143437, 704731028141,
         8255931584461, 62715017180782, 119619616250377, 9850069454682037, 14775104182023056]
LOWER_T = [12, 25, 29, 39, 38, 47, 58, 60, 75, 77, 93, 99, 106, 109, 120, 137, 136]
UPPER_M = [7, 31, 107, 3250, 40081, 796747, 2747122, 22108321, 938821009, 1444101738, 11594441674, 521039458986,
           6634524549298, 71509897448950, 439517084040081, 6190973126888191, 79699774322057803]
UPPER_T = [12, 26, 23, 31, 40, 52, 62, 59, 70, 78, 90, 94, 97, 110, 115, 124, 137]
HMAX = [None, 4, 10, 22, 36, 47, 66, 74, 86, 96, 114, 117, 127, 134, 150, 165, 172, 187, 203, 218, 222, 233, 253]  # 387, K = 1..22 (cell depth)
EDGE = 11.949
def split(k):
    B = 0
    while k % 2 == 0: k //= 2; B += 1
    return B, k
rows = []
print("side d | k0 | T(k0) | B | T(core) | B + T(core) == T(k0) | K | 11.949 K | T(core) / K | below line | H_max(K) check")
ok_all = True
for side, ks, Ts in (('lower', LOWER, LOWER_T), ('upper', [-1 - m for m in UPPER_M], UPPER_T)):
    for d, (k0, Tk) in enumerate(zip(ks, Ts), 1):
        T0 = T_cell(k0); B, u = split(k0); core = 3 ** B * u; Tc = T_cell(core)
        K = bin(core).count('1') if core > 0 else bin(-1 - core).count('1')
        ident = (B + Tc == T0)
        hm = ''
        if core > 0 and K <= 22: hm = f"T(core) <= H_max({K}) = {HMAX[K]}: {Tc <= HMAX[K]}"; ok_all &= Tc <= HMAX[K]
        ok_all &= ident and T0 == Tk
        rows.append((side, d, k0, T0, B, Tc, K))
        print(f"{side} {d:2d} | {k0} | {T0} (ref {Tk}) | {B} | {Tc} | {ident} | {K} | {EDGE*K:.1f} | {Tc/K:.3f} | {Tc < EDGE*K} | {hm}")
below = sum(1 for r in rows if r[5] < EDGE * r[6])
print(f"\nall 34 champions: T(k0) reproduced and B + T(core) identity: {ok_all}")
print(f"champions strictly below the saddle line T = 11.949 K: {below} of {len(rows)}")
for side in ('lower', 'upper'):
    rr = [r for r in rows if r[0] == side]
    ratio = [r[5] / r[6] for r in rr]
    dens = [r[6] / max(1, (r[2] if r[2] > 0 else -1 - r[2]).bit_length()) for r in rr]
    print(f"{side}: T(core)/K min {min(ratio):.3f} max {max(ratio):.3f} mean {sum(ratio)/len(ratio):.3f}; even champions (B >= 1): "
          f"{sum(1 for r in rr if r[4] > 0)}; max B {max(r[4] for r in rr)}")
# how dense are champion cores vs the sparse frontier: weight fraction K / bitlength(core)
print("\nweight fraction of the core (K / bit length) vs the frontier density c* = 0.083687 and the fair-coin 1/2:")
for r in rows:
    c = r[2]; core = 3 ** r[4] * split(c)[1]; L = (core if core > 0 else -1 - core).bit_length()
    print(f"  {r[0]} d{r[1]:2d}: K = {r[6]:3d}, bits = {L:3d}, K/bits = {r[6]/L:.3f}, T(core) = {r[5]}")
