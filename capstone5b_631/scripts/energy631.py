# Build 631 Stage B2: exact window energies E_k = 8 sum (v(q)/W)^2 - 1 for the k-step joint (top digit, weight) law,
# (i) the monotone theorem check  E_k(parent) <= max(E_(k-1)(child0), E_(k-1)(child1))  on random states,
# (ii) explicit high-energy states past the one-digit wall (k >= 7 on B32, k >= 3 on B32P) by an exact backward beam:
#     parents of the best level-(k-1) states, other child's window walked leaf by leaf with exact integers.
# Every printed energy is an exact Fraction (printed to 12 digits); every state is re-walked from scratch before printing.
# usage: energy631.py MACH KSTART KEND BEAM SEED OUTJSON
import sys, json, random
from fractions import Fraction as F
mach = int(sys.argv[1]); K0 = int(sys.argv[2]); K1 = int(sys.argv[3]); BEAM = int(sys.argv[4]); rng = random.Random(int(sys.argv[5]))
POP = [bin(i).count('1') for i in range(8)]; W1 = [16 ** p * 49 ** (3 - p) for p in range(4)]
def step(B, c, e, md):
    if mach == 0: Q = (-B - e) % 8; nb = (9 * B + e + c * Q) % md
    else: Q = (3 * e - B) % 8; nb = (9 * B - 3 * e + c * Q) % md
    return Q, (nb // 8) % (md // 8)
def vec(B, P, k):
    """exact v_k(q) * 49^(3k): walk all 2^k leaves from (B mod 8^(k+1), P mod 8^(k+1))"""
    v = [0] * 8; md0 = 8 ** (k + 1)
    stack = [(B % md0, P % md0, md0, 0, 1)]
    while stack:
        b, c, md, j, w = stack.pop()
        if j == k: v[(-b) % 8] += w; continue
        for e in (0, 1):
            Q, nb = step(b, c, e, md); stack.append((nb, (c * 9) % (md // 8), md // 8, j + 1, w * W1[POP[Q]]))
    return v
def energy(v):
    W = sum(v); return F(8 * sum(t * t for t in v), W * W) - 1
def onedigit(K):
    def child(B, P, e, md): return step(B, P, e, md)[1]
    S = {}
    for P in range(1, 64, 8):
        for B in range(64):
            a, b = (-child(B, P, 0, 64)) % 8, (-child(B, P, 1, 64)) % 8
            if a == b: S[(B, P)] = a
    for k in range(2, K + 1):
        md = 8 ** (k + 1); inv9 = pow(9, -1, md); T = {}
        for (Bc, Pc), q in S.items():
            for P, B, e in parents(Bc, Pc, k):
                if S.get((child(B, P, 1 - e, md), (9 * P) % (8 ** k))) == q: T[(B, P)] = q
        S = T
    return S
def parents(Bc, Pc, k):
    """all (P, B, e) mod 8^(k+1) whose e-child is (Bc mod 8^k, Pc = 9P mod 8^k)"""
    md = 8 ** (k + 1); inv9 = pow(9, -1, md); out = []
    for t in range(8):
        P = (inv9 * Pc + t * 8 ** k) % md
        for e in (0, 1):
            for r in range(8):
                Q = ((-r - e) % 8) if mach == 0 else ((3 * e - r) % 8)
                num = (8 * Bc - e - P * Q) if mach == 0 else (8 * Bc + 3 * e - P * Q)
                B = (inv9 * num) % md
                if B % 8 == r and step(B, P, e, md)[1] == Bc: out.append((P, B, e))
    return out
out = {'mach': mach, 'monotone': {}, 'beam': {}}
# (i) monotone check on random states, k = 2..7
bad = 0; n = 0
for k in range(2, 8):
    md = 8 ** (k + 1)
    for _ in range(150):
        B = rng.randrange(md); P = pow(9, rng.randrange(2 ** (3 * k)), md)
        E = energy(vec(B, P, k)); ch = [energy(vec(step(B, P, e, md)[1], (9 * P) % (md // 8), k - 1)) for e in (0, 1)]
        n += 1; bad += E > max(ch)
out['monotone'] = dict(checked=n, violations=bad)
print(f'monotone theorem E_k(parent) <= max over the two children of E_(k-1): {n} random states k = 2..7, violations {bad}', flush=True)
# (ii) beam
k = K0 - 1
if mach == 0 and K0 == 7: start = onedigit(6)                       # level 6: one-digit states (E = 7 exactly)
else: start = onedigit(K0 - 1) if K0 - 1 <= 2 else None
if not start:
    # fall back: best states from the C energy run are passed via exhaustive level K0-1 at a few phases is not needed here; use
    # the one-digit level 2 and climb
    k = 2; start = onedigit(2)
cur = [(F(7), B, P) for (B, P), q in start.items()]
rng.shuffle(cur); cur = cur[:max(BEAM * 40, 2000)]
while k < K1:
    k += 1; md = 8 ** (k + 1); cand = {}
    for E0, Bc, Pc in cur:
        for P, B, e in parents(Bc, Pc, k):
            if (B, P) in cand: continue
            cand[(B, P)] = energy(vec(B, P, k))
    best = sorted(cand.items(), key=lambda t: -t[1])[:BEAM]
    cur = [(E, B, P) for (B, P), E in best]
    (B, P), E = best[0]
    assert energy(vec(B, P, k)) == E
    out['beam'][k] = dict(E=str(E), Ef=float(E), B=B, P=P, parents_scored=len(cand))
    if k >= K0: print(f'k = {k}: best exact window energy found E_k = {float(E):.12f} at (P = {P}, B = {B}) mod 8^{k+1}; {len(cand)} parent states scored', flush=True)
json.dump(out, open(sys.argv[6], 'w'), indent=1)
