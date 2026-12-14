"""p0_345.py: P0.1 checks for the JUMP12 slack guard.
(a) affine jump identity T^12(4096 q + r) = 3^u12(r) q + T^12(r), checked on random q for every r;
(b) superadditivity FL[a+b] >= FL[a] + FL[b] for all a, b <= 3000 (exact, FL[u] = bitlen(3^u) - 1);
(c) guard soundness, exhaustively: for every r < 4096, every U < 12087 (grouped by the offset pattern FL[U+k]-FL[U]) and every time tt with
    tt <= FL[U] and FL[U] - tt >= REQ[r], all 12 inner steps satisfy tt + s <= FL[U + u_s];
(d) guard tightness: how often the guard refuses a jump that would in fact have stayed inside."""
import random
def T(y): return (3 * y + 1) >> 1 if y & 1 else y >> 1
N = 12100
FL = []; p = 1
for u in range(N): FL.append(p.bit_length() - 1); p *= 3
tab = []
for r in range(4096):
    y = r; u = 0; us = []
    for s in range(12):
        u += y & 1; y = T(y); us.append(u)
    req = max(s + 1 - FL[us[s]] for s in range(12))
    tab.append((y, u, us, req))
# (a)
rng = random.Random(345); bad = 0
for r in range(4096):
    for _ in range(8):
        q = rng.getrandbits(200); y = 4096 * q + r
        for s in range(12): y = T(y)
        if y != 3 ** tab[r][1] * q + tab[r][0]: bad += 1
print('(a) affine jump identity: 4096 residues x 8 random q (200 bits): failures', bad)
# (b)
bad = sum(1 for a in range(3001) for b in range(3001 - a) if FL[a + b] < FL[a] + FL[b])
print('(b) superadditivity FL[a+b] >= FL[a]+FL[b], a+b <= 3000: failures', bad)
# (c),(d)
# the inside test only depends on the offsets D_U(k) = FL[U+k] - FL[U], k = 0..12, so group U by that tuple
pats = {}
for U in range(N - 13): pats.setdefault(tuple(FL[U + k] - FL[U] for k in range(13)), U)
print('    distinct offset patterns D_U(0..12) over U < %d: %d' % (N - 13, len(pats)))
viol = checked = refused_ok = refused = 0
for D in pats:
    for r in range(4096):
        y, u, us, req = tab[r]
        for slack in range(0, 12):        # slack = FL[U] - tt; time tt + s + 1 <= FL[U + u_s]  <=>  s + 1 - slack <= D[u_s]
            inside = all(s + 1 - slack <= D[us[s]] for s in range(12))
            if slack >= req:
                checked += 1
                if not inside: viol += 1
            else:
                refused += 1; refused_ok += inside
print('(c) guard soundness over every offset pattern, all r, slack 0..11: guarded jumps checked', checked, 'violations', viol)
print('(d) guard refusals', refused, 'of which the 12 steps would have stayed inside anyway', refused_ok,
      '(%.2f%%: these fall back to exact single steps, so nothing is lost)' % (100 * refused_ok / refused))
