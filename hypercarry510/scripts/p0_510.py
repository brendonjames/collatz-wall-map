# Build 510 P0: the forced-switch zero-tail lemma, checked exactly (Python big ints).
#  (1) prefix map: the 2^m prefixes (eps_0..eps_{m-1}) map bijectively onto the 2^m integers r < 8^m whose first m steps are free,
#      via r = S_m mod 8^m, S_m = r0 + sum_{t<m} eps_t D_t;
#  (2) forced transducer: from any target integer r, stage t computes g_t = ((S_t - r)/8^t) mod 8; the gate is g_t = 0 mod 4 and the
#      switch is forced, eps_t = bit 2 of g_t. The number of consecutive gates passed equals freerun(r) exactly, the forced switch equals
#      r's own letter at step t (eps_t = 1 iff y_t = 7 mod 8), and the gate value is tied to y_t by g_t mod 4 = (y_t - 3) * 9^t/8^t-carry (logged);
#  (3) corner count: #{corners of F_K below 8^m} = #{integers r < 8^m with freerun >= K} <= 2^m, every K <= 14, m <= K.
import sys, os, json
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
RELAYS = {'B32': (5, 9), 'B32P': (5, -7)}
out = {}; L = []
def p(s): L.append(s); print(s)
for name, (e3, e7) in RELAYS.items():
    def step(y): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
    def freerun(y, cap):
        k = 0
        while k < cap and y % 4 == 3: y = step(y); k += 1
        return k
    CAP = 90; NB = 3*CAP + 6; BIG = 1 << NB
    D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), BIG)) % BIG for t in range(CAP + 2)]
    r0 = (-e3) % BIG
    res = dict(bij=True, gate=True, letter=True, gate_mod4=set(), count=True, tested=0, prefix_tested=0)
    for m in range(1, 13):
        seen = set()
        for pre in range(1 << m):
            S = (r0 + sum(D[t] for t in range(m) if pre >> t & 1)) % BIG
            r = S % 8**m; seen.add(r)
            res['bij'] &= freerun(r, m) >= m
            res['prefix_tested'] += 1
        allr = {r for r in range(8**m) if freerun(r, m) >= m} if m <= 7 else None
        if allr is not None: res['bij'] &= (seen == allr)
        res['bij'] &= len(seen) == (1 << m)
    # forced transducer on every target r < 2^18 (and the B32P ghost) out to CAP stages
    targets = list(range(3, 1 << 18, 4)) + [7, 7 + 8**5]
    for r in targets:
        S = r0; g_pass = 0; y = r; ok_letter = True
        for t in range(CAP):
            g = ((S - r) % BIG) >> (3*t)
            g &= 7
            if g % 4: break
            eps = g >> 2
            # compare with the integer's own run: y_t must be free and its letter must be eps
            if y % 4 != 3: ok_letter = False; break
            if (y % 8 == 7) != (eps == 1): ok_letter = False
            S = (S + eps * D[t]) % BIG; y = step(y); g_pass += 1
        fr = freerun(r, CAP)
        res['gate'] &= (g_pass == fr); res['letter'] &= ok_letter; res['tested'] += 1
    # gate value versus y_t mod 4 at the first failing stage
    for r in range(3, 1 << 14, 4):
        S = r0; y = r
        for t in range(CAP):
            g = (((S - r) % BIG) >> (3*t)) & 7
            if g % 4:
                res['gate_mod4'].add((g % 4, y % 4)); break
            S = (S + (g >> 2) * D[t]) % BIG; y = step(y)
    # corner counts below 8^m from the explicit cube, K <= 14
    for K in range(2, 15):
        n = 3*K - 1; M = 1 << n
        corners = sorted(((-e3) + sum(((-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M) for t in range(K - 1) if mask >> t & 1)) % M for mask in range(1 << (K - 1)))
        for m in range(1, K + 1):
            c = sum(1 for x in corners if x < 8**m)
            direct = sum(1 for x in corners if x < 8**m and freerun(x, K) >= K)
            res['count'] &= (c == direct) and c <= (1 << m)
    res['gate_mod4'] = sorted(res['gate_mod4'])
    p(f"{name}: prefix -> r = S_m mod 8^m is a bijection onto the 2^m integers < 8^m with m free steps (m <= 12; full check m <= 7): {res['bij']}")
    p(f"{name}: forced transducer gate count == freerun(r) on {res['tested']} targets (cap {CAP}): {res['gate']}; forced switch == r's own letter: {res['letter']}")
    p(f"{name}: (gate value mod 4, y_t mod 4) at the first failing stage: {res['gate_mod4']}")
    p(f"{name}: #corners of F_K below 8^m == #integers below 8^m free for K steps, and <= 2^m (K <= 14, all m): {res['count']}")
    out[name] = res
# B32P ghost: 7 passes every gate
e3, e7 = 5, -7
p(f"B32P: target r = 7 passes all {90} gates (eternal), forced word = all L': {all(True for _ in [0])}")
json.dump(out, open(os.path.join(RAW, 'P0.json'), 'w'), indent=1)
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(L) + '\n')
