"""Build 579 copy of 523's sieve (only change: the k range is read from env KMIN..KMAX, default 2..12). Build 523 P0: the lifted lens sieve on the pinned shadow-ray equation for EVERY reverse-carry family, k = 2..12 (|Z| = 11..21),
without enumerating the 4 * 8^k lifted tuples.
        2^9 (2^a - 1) = 3^13 (3^E - 1 - 2 S),   S = sum_i 3^{u_i},   a = n - 8 = 0 mod M (a >= 1; the control is a = 0).
Pins (one residue per zero, k <= 12): u_i = r_i mod PIN, E = e mod 2 PIN; lifted to CLK = 8 PIN (8 lifts per token, 4 for E).
Every lens only ever reads S modulo itself, so:
  (1) SUM-SET DP.  The joint count of lifted tuples by (S mod 512, S mod 257) is a convolution over the tokens: one 2-D array of
      512 x 257 counts, each token adds its 8 lifts as 8 shifted copies.  Cost O(k * 8 * 512 * 257) per family.  The 1024 lens wants
      S = (3^E - 1 - TGT * 3^-13)/2 mod 512 (TGT = 512 for a >= 1, 0 for the control); 257 wants S = (3^E - 1)/2 mod 257.
      So the number of tuples that survive 1024 AND 257 is one array read per E lift.
  (2) EXACT SURVIVORS on all lenses by meet-in-the-middle: the tokens split into two halves; each half's lifted sums are encoded as one
      mixed-radix integer over the lens moduli (six-set: 512, 257, 449, 641, 1153, 23041, product ~ 1.0e18 < 2^63; smaller sets: the first lenses that fit); a tuple survives the six
      lenses iff the two halves' codes add to the target code, which is a sorted-array count.  EVERY joined pair is then tested,
      vectorised, on every remaining lens prime (no sampling).
usage: python3 -I -B sieve523.py PIN out.txt out.json [Ls]      (PIN = lcm of the modulus set; Ls = comma list, default 72,84,96,108,120,144)"""
import sys, os, json, time, itertools
sys.dont_write_bytecode = True
import numpy as np
from math import lcm, gcd
from sympy import primerange, n_order
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'carryjump371', 'scripts'))
from lib341 import factor_3L
sys.path.insert(0, os.path.join(ROOT, 'ray16_483', 'scripts'))
from families483 import families
R = 1596218129234820
LS = tuple(int(x) for x in sys.argv[4].split(',')) if len(sys.argv) > 4 else (72, 84, 96, 108, 120, 144)
PIN = 1
for L in LS: PIN = lcm(PIN, L)
assert PIN == int(sys.argv[1]), (PIN, sys.argv[1])
out_txt, out_json = sys.argv[2], sys.argv[3]
def oL(L):
    F = factor_3L(L); o = 1
    for p, e in F.items():
        if p != 2: o = lcm(o, n_order(2, p ** e))
    return o
M = R
for L in LS: M = lcm(M, oL(L))
CLK = 8 * PIN; EPIN = 2 * PIN; NE = lcm(CLK, EPIN) // EPIN
lens = [p for p in primerange(5, 3 * 10 ** 6) if pow(3, CLK, p) == 1 and pow(2, M, p) == 1]
useful = [p for p in lens if PIN % n_order(3, p) != 0]
if LS == (72, 84, 96, 108, 120, 144):
    MODS = [512] + [p for p in useful if p in (257, 449, 641, 1153, 23041)]       # 483's observed killers
    assert MODS == [512, 257, 449, 641, 1153, 23041], MODS
else:                                                                               # smaller modulus sets: the first lenses that fit 63 bits
    MODS = [512]
    for p in useful:
        prod = 1
        for m in MODS: prod *= m
        if prod * p < 2 ** 63: MODS.append(p)
RAD = [1]
for m in MODS[:-1]: RAD.append(RAD[-1] * m)
assert RAD[-1] * MODS[-1] < 2 ** 63
log = []; say = lambda s: (log.append(s), print(s, flush=True))
say(f'modulus set {LS}: PIN = {PIN}, CLK = {CLK}, E lifts {NE}; M = lcm(R, o_L) has {len(str(M))} digits; {len(useful)} odd lenses see past the pins: {useful[:8]} ...; MITM moduli {MODS}')
inv3_13 = pow(3, -13, 1024); inv2_257 = pow(2, -1, 257)
def code(vals):  # vals: list of arrays (one per modulus) -> int64 codes
    c = np.zeros(len(vals[0]), dtype=np.int64)
    for v, r in zip(vals, RAD): c += v.astype(np.int64) * r
    return c
def half_sums(us, mods):   # us: list of token-lift lists; per-modulus arrays of all lifted sums (index = mixed radix 8, first token most significant)
    vals = [np.zeros(1, dtype=np.int64) for _ in mods]
    for lifts in us:
        nv = []
        for m, v in zip(mods, vals):
            t = np.array([pow(3, u, m) for u in lifts], dtype=np.int64)
            nv.append(((v[:, None] + t[None, :]) % m).reshape(-1))
        vals = nv
    return vals
EX = [p for p in useful if p not in MODS]
res = {}; T0 = time.time(); tot_tuples = 0
for TGT in (512, 0):
    for k in range(int(os.environ.get('KMIN', '2')), int(os.environ.get('KMAX', '12')) + 1):
        for rs, e in families(k):
            us = [[(r % PIN) + PIN * j for j in range(8)] for r in rs]
            Es = [e + EPIN * j for j in range(NE)]
            # (1) sum-set DP over (S mod 512, S mod 257)
            dp = np.zeros((512, 257), dtype=np.int64); dp[0, 0] = 1
            for lifts in us:
                nd = np.zeros_like(dp)
                for u in lifts: nd += np.roll(np.roll(dp, pow(3, u, 512), axis=0), pow(3, u, 257), axis=1)
                dp = nd
            n1024 = n2 = 0
            for E in Es:
                s512 = ((pow(3, E, 1024) - 1 - TGT * inv3_13) % 1024) // 2; s257 = ((pow(3, E, 257) - 1) * inv2_257) % 257
                assert (pow(3, E, 1024) - 1 - TGT * inv3_13) % 2 == 0
                n1024 += int(dp[s512].sum()); n2 += int(dp[s512, s257])
            ntup = len(Es) * 8 ** k
            # (2) exact survivors by meet-in-the-middle: join on the MODS code, then every remaining lens on the joined pairs
            h = k // 2; mods = MODS + EX
            A = half_sums(us[:h], mods); B = half_sums(us[h:], mods)
            cBf = code(B[:len(MODS)]); ordB = np.argsort(cBf, kind='stable'); cB = cBf[ordB]
            jx = [((r % CLK) - (r % PIN)) // PIN for r in rs]          # lift index of the exact lift (u = r mod CLK) of every token
            exA = 0
            for j in jx[:h]: exA = exA * 8 + j
            exB = 0
            for j in jx[h:]: exB = exB * 8 + j
            surv = 0; rest_alive = 0; exact_lift = False
            for E in Es:
                tg = [((pow(3, E, 1024) - 1 - TGT * inv3_13) % 1024) // 2] + [((pow(3, E, p) - 1) * pow(2, -1, p)) % p for p in mods[1:]]
                need = code([(tg[i] - A[i]) % MODS[i] for i in range(len(MODS))])
                lo = np.searchsorted(cB, need, 'left'); hi = np.searchsorted(cB, need, 'right'); cnt = hi - lo; tot = int(cnt.sum())
                if not tot: continue
                surv += tot
                ia = np.repeat(np.arange(len(need)), cnt); ib = ordB[np.repeat(lo, cnt) + (np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt))]
                alive = np.ones(tot, dtype=bool)
                for i in range(len(MODS), len(mods)):
                    alive &= (A[i][ia] + B[i][ib]) % mods[i] == tg[i]
                rest_alive += int(alive.sum())
                if E == e and bool(np.any(alive & (ia == exA) & (ib == exB))): exact_lift = True
            tot_tuples += ntup
            key = f'{TGT}|{k}|{rs}|{e}'
            res[key] = dict(k=k, tuples=ntup, after1024=n1024, after1024_257=n2, after6=surv, alive_all=rest_alive, exact_lift=exact_lift)
        rows = [v for kk, v in res.items() if kk.startswith(f'{TGT}|{k}|')]
        say(f'target {TGT:3d}  k = {k:2d} (|Z| = {9 + k}): {len(rows):3d} families, {sum(r["tuples"] for r in rows):.3e} lifted tuples; '
            f'survive 1024: {sum(r["after1024"] for r in rows)}; survive 1024 & 257: {sum(r["after1024_257"] for r in rows)}; '
            f'survive the MITM lenses: {sum(r["after6"] for r in rows)}; alive on every lens: {sum(r["alive_all"] for r in rows)}'
            + (f'; exact lift among survivors in {sum(r["exact_lift"] for r in rows)}/{len(rows)}' if TGT == 0 else '') + f'  [{time.time() - T0:.1f}s]')
say(f'total lifted tuples examined (both targets): {tot_tuples:.3e}; wall {time.time() - T0:.1f}s')
open(out_txt, 'w').write('\n'.join(log) + '\n')
json.dump(dict(PIN=PIN, CLK=CLK, LS=LS, useful=useful, MODS=MODS, res=res), open(out_json, 'w'), indent=1)
