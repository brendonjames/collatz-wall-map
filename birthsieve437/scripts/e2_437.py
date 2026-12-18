#!/usr/bin/env python3
"""Build 437 E2: iterated past-gluing survival G_j = P(T(h) = T(F^j h) + j), F(k) = ceil(3k/2), h with uniform parity bits.
Mechanics (derived in build437.md): T depends only on the parity word; T(h) = T(F^j h) + j  <=>  R < H_j, where
  H_j = headroom of the past letters eps_0..eps_{j-1}:  H_1 = (3/2)(3/2 - eps_0),  H_{j+1} = (3/2)(min(H_j, 3/2) - eps_j)  (alive iff > 0)
  R   = Phi of the downstream word at its own last live step  (independent of the past letters).
So G_j = sum over past-chain states p(H) * P(R < H).  The R law is computed exactly by glue437 to depth NF (unresolved mass reported).
usage: e2_437.py GLUEBIN NF OUT [brute_samples]"""
import sys, subprocess, random
from fractions import Fraction as Fr
from collections import defaultdict
sys.path.insert(0, '/mnt/project-files/pastfuture385/scripts')
from pastfuture385 import T_cell
GLUE, NF, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
NB = int(sys.argv[4]) if len(sys.argv) > 4 else 0
C_OPEN = Fr('1.5510451884476980917398850568327420638330696181178858210882586373804522')
JMAX = 25
o = open(OUT, 'w')
def w(s): o.write(s + '\n'); o.flush(); print(s, flush=True)
# past chain
chain = []; st = {None: Fr(1)}
for j in range(1, JMAX + 1):
    ns = defaultdict(Fr)
    for u, p in st.items():
        m = Fr(3, 2) if u is None else min(u, Fr(3, 2))
        for e in (0, 1):
            h = Fr(3, 2) * (m - e)
            if h > 0: ns[h] += p / 2
    st = dict(ns); chain.append(st)
# 385-style chain: same states (past letters are the parities of the parents), needed up to p = 40
chain385 = list(chain); st = chain[-1]
for j in range(JMAX + 1, 41):
    ns = defaultdict(Fr)
    for u, p in st.items():
        m = min(u, Fr(3, 2))
        for e in (0, 1):
            h = Fr(3, 2) * (m - e)
            if h > 0: ns[h] += p / 2
    st = dict(ns); chain385.append(st)
Hs = sorted({h for s in chain385 for h in s if h < Fr(3, 2)})
qs = []
for h in Hs:
    d = h.denominator; jq = d.bit_length() - 2           # d = 2^(jq+1)
    assert d == 1 << (jq + 1) or d == 1, h
    if d == 1: qs.append((h.numerator * 2, 0))
    else: qs.append((h.numerator, jq))
inp = ''.join(f"{m} {jq}\n" for m, jq in qs)
out = subprocess.run([GLUE, str(NF)], input=inp, capture_output=True, text=True).stdout.split('\n')
alive = Fr(int(out[0].split()[-1]), 2 ** NF)
F = {}
for ln, h in zip(out[1:], Hs):
    f = ln.split(); assert Fr(int(f[0]), 2 ** (int(f[1]) + 1)) == h
    F[h] = Fr(int(f[2]), 2 ** NF)
def FR(h): return Fr(1) if h >= Fr(3, 2) else F[h]   # lower bound; true value in [FR, FR + alive] for h < 3/2
w(f"== E2: R law resolved to depth NF = {NF}; unresolved mass {float(alive):.3e} (error bar on every P(R < H) with H < 3/2)")
w(f"distinct headroom values queried: {len(Hs)}; P(R < 3/4) = {float(F[Fr(3,4)]):.10f} (+{float(alive):.1e})  <- the one-step tau=1 glue rate")
w("\n j | states | S_j = P(T(h) > j) | S_j (4/3)^j | G_j (lo .. hi) | G_j (4/3)^j | g_j = G_j / S_j")
GL = {}
for j, s in enumerate(chain, 1):
    S = sum(s.values()); lo = sum(p * FR(h) for h, p in s.items()); hi = lo + sum(p for h, p in s.items() if h < Fr(3, 2)) * alive
    k = Fr(4, 3) ** j; GL[j] = (lo, hi, S)
    w(f"{j:2d} | {len(s):3d} | {float(S):.10f} | {float(S*k):.8f} | {float(lo):.10f} .. {float(hi):.10f} | {float(lo*k):.8f} | {float(lo/S):.8f}")
lo, hi, S = GL[JMAX]
w(f"\nj = {JMAX}: g = G/S in [{float(lo/S):.8f}, {float(hi/S):.8f}];  G (4/3)^j = {float(lo*Fr(4,3)**JMAX):.8f};  c_open * g = {float(C_OPEN*lo/S):.8f}")
# one-step check against the fresh-birth rate: G_1 = 1/2 + 1/2 P(R < 3/4)
w(f"check G_1 = 1/2 + (1/2) P(R < 3/4): {float(GL[1][0]):.10f} vs {float(Fr(1,2) + F[Fr(3,4)]/2):.10f}")
# 385 weighting: P = p with prob (1/3)(2/3)^(p-1) given P >= 1; past letters uniform; full glue iff head alive and R < H_p
tot = sum(Fr(1, 3) * Fr(2, 3) ** (p - 1) * sum(q * FR(h) for h, q in chain385[p - 1].items()) for p in range(1, 41))
w(f"\n385-style number (P geometric, whole past glues): {float(tot):.6f}  vs 385 census 309820/666666 = {309820/666666:.6f}"
  f"  (P <= 40 truncation, tail mass {float(Fr(2,3)**40):.1e})")
if NB:
    random.seed(437); w(f"\n== brute: {NB} random 80-bit h, exact cell walk T(h) vs T(F^j h) + j")
    cnt = [0] * (JMAX + 1); surv = [0] * (JMAX + 1)
    for _ in range(NB):
        h = random.getrandbits(80) | (1 << 79); Th = T_cell(h); k = h
        for j in range(1, JMAX + 1):
            k = (3 * k + 1) // 2 if k & 1 else 3 * k // 2
            if Th > j: surv[j] += 1
            else: break
            if Th == T_cell(k) + j: cnt[j] += 1
    for j in range(1, 16):
        lo_, hi_, S_ = GL[j]
        w(f" j={j:2d}: brute G {cnt[j]/NB:.5f} (S {surv[j]/NB:.5f}) | exact G {float(lo_):.5f} (S {float(S_):.5f})")
