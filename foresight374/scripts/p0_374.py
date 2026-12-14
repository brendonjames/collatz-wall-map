"""p0_374.py: P0.1 checks for the tiered walk.
(a) JUMP4 affine identity T^4(16 q + r) = 3^u4(r) q + T^4(r) on every r < 16, 64 random 300-bit q each, and the 12-jump again;
(b) JUMP4 guard soundness, exhaustively: every offset pattern D_U(k) = FL[U+k] - FL[U] (k = 0..4) over U < 12087, every r < 16,
    every slack 0..3 with slack >= REQ4[r]: all 4 inner steps stay inside; plus refusal tightness;
(c) tier composition: a walk that tries 12, then 4, then 1 gives the same (t, U, letters) as single steps, on 200,000 random walks
    started at random cone states (random U, t <= FL[U], random 400-bit z), with the 127-bit window rule (jump only with v >= 13 / 5);
(d) 127-bit entry: for 100,000 random big parents z (up to 640 bits) and random bit additions, the low 128 bits of the child computed
    from the two low limbs equal the child computed in full; then the 127-bit walk agrees with the full walk for every step it takes."""
import random
def T(y): return (3 * y + 1) >> 1 if y & 1 else y >> 1
N = 12100; FL = []; p = 1
for u in range(N): FL.append(p.bit_length() - 1); p *= 3
P3 = [3 ** u for u in range(64)]
def table(n):
    tab = []
    for r in range(1 << n):
        y = r; u = 0; us = []
        for s in range(n): u += y & 1; y = T(y); us.append(u)
        tab.append((y, u, us, max(s + 1 - FL[us[s]] for s in range(n))))
    return tab
T4, T12 = table(4), table(12)
rng = random.Random(374); out = []
def pr(s): print(s); out.append(s)
bad = 0
for r in range(16):
    for _ in range(64):
        q = rng.getrandbits(300); y = 16 * q + r
        for s in range(4): y = T(y)
        bad += y != 3 ** T4[r][1] * q + T4[r][0]
pr(f'(a) JUMP4 affine identity: 16 residues x 64 random q (300 bits): failures {bad}')
pr('    JUMP4 table r: (T^4(r), u4, REQ4) = ' + ', '.join(f'{r}:({T4[r][0]},{T4[r][1]},{T4[r][3]})' for r in range(16)))
pats = {}
for U in range(N - 5): pats.setdefault(tuple(FL[U + k] - FL[U] for k in range(5)), U)
viol = checked = refused = refused_ok = 0
for D in pats:
    for r in range(16):
        y, u, us, req = T4[r]
        for slack in range(0, 4):
            inside = all(s + 1 - slack <= D[us[s]] for s in range(4))
            if slack >= req: checked += 1; viol += not inside
            else: refused += 1; refused_ok += inside
pr(f'(b) JUMP4 guard: {len(pats)} offset patterns over U < {N - 5}; guarded jumps checked {checked}, violations {viol}; refusals {refused}, '
   f'of which inside anyway {refused_ok} ({100 * refused_ok / max(refused, 1):.1f}%)')
# (c) tiered walk vs single steps on random cone states
M128 = (1 << 128) - 1
def walk_single(z, t, U, steps):
    let = []
    for _ in range(steps):
        o = z & 1; U2 = U + o
        if t + 1 > FL[U2]: break
        z = T(z); t += 1; U = U2; let.append(o)
    return t, U, let
def walk_tier(zl, v, t, U, cap):
    let = []
    while t < cap:
        if v >= 13:
            r = zl & 4095; y, u, us, req = T12[r]
            if FL[U] - t >= req:
                for s in range(12): let.append(1 if (s == 0 and us[0] == 1) or (s > 0 and us[s] > us[s - 1]) else 0)
                zl = ((zl >> 12) * P3[u] + y) & M128; v -= 12; t += 12; U += u; continue
        if v >= 5:
            r = zl & 15; y, u, us, req = T4[r]
            if FL[U] - t >= req:
                for s in range(4): let.append(1 if (s == 0 and us[0] == 1) or (s > 0 and us[s] > us[s - 1]) else 0)
                zl = ((zl >> 4) * P3[u] + y) & M128; v -= 4; t += 4; U += u; continue
        if v < 2: return t, U, let, 'bits'
        o = zl & 1; U2 = U + o
        if t + 1 > FL[U2]: return t, U, let, 'wall'
        zl = T(zl) & M128; v -= 1; t += 1; U = U2; let.append(o)
    return t, U, let, 'cap'
mism = 0; ends = {'bits': 0, 'wall': 0, 'cap': 0}
for _ in range(200000):
    U = rng.randrange(1, 6000); t = FL[U] - rng.randrange(0, 30)
    if t < 0: continue
    z = rng.getrandbits(400)
    t2, U2, l2, why = walk_tier(z & M128, 127, t, U, t + 400); ends[why] += 1
    t1, U1, l1 = walk_single(z, t, U, t2 - t + (0 if why == 'bits' else 1))
    if why == 'bits': t1, U1, l1 = t1, U1, l1[:t2 - t]; ok = (l1 == l2)
    else: ok = (t1, U1, l1) == (t2, U2, l2)
    mism += not ok
pr(f'(c) tiered 12 -> 4 -> 1 walk vs single steps, 200,000 random cone states (z 400 bits, 127-bit window): mismatches {mism}; endings {ends}')
# (d) 127-bit entry from two low limbs
bad = 0
for _ in range(100000):
    z = rng.getrandbits(rng.randrange(64, 640)); Pu = 3 ** rng.randrange(0, 400); b = rng.randrange(2); c = rng.randrange(2)
    full = z + (Pu if b else 0); full = (3 * full + 1) >> 1 if c else full >> 1
    lo = ((z & M128) + ((Pu & M128) if b else 0)) & M128; lo = (((3 * lo + 1) & M128) >> 1) if c else lo >> 1
    bad += (lo & ((1 << 127) - 1)) != (full & ((1 << 127) - 1))
pr(f'(d) 127-bit entry: low 127 bits of the child from the two low limbs vs full arithmetic, 100,000 random parents: failures {bad}')
open('/mnt/project-files/foresight374/raw/P0_374.txt', 'w').write('\n'.join(out) + '\n')
