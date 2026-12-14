"""Build 343 E1 second pass (exact rationals): sup / Cesaro of X = 2p0 - p3, transition matrices, the 2-to-1 bit lemma,
the conditional pair-mass of z mod 32, and the Gibbs mass of free relays of length k (z relays >= k steps)."""
import sys, json, collections, math
from fractions import Fraction as Fr
def load(mach):
    C = collections.defaultdict(int); T = collections.defaultdict(int); Z5 = collections.defaultdict(int); Z8 = collections.defaultdict(int)
    for line in open(f'/mnt/project-files/coinmix343/raw/H_{mach}.txt'):
        p = line.split(); v = list(map(int, p[1:]))
        {'C': C, 'T': T, 'Z5': Z5, 'Z8': Z8}[p[0]][tuple(v[:-1])] += v[-1]
    return C, T, Z5, Z8
step = {'B32': lambda y: (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8, 'B32P': lambda y: (9 * y + 5) // 8 if y % 8 == 3 else (9 * y - 7) // 8,
        'B52': lambda y: (25 * y + 5) // 8 if y % 8 == 3 else (25 * y + 1) // 8}
out = {}
for mach in ('B32', 'B32P', 'B52'):
    C, T, Z5, Z8 = load(mach); M = max(k[0] for k in C); res = {}
    for rho in (Fr(1, 2), Fr(1, 4)):
        wt = lambda w: rho**w
        p = {}
        for (m, w, c), n in C.items(): p.setdefault(m, [Fr(0)] * 4); p[m][c] += n * wt(w)
        Zm = {m: sum(v) for m, v in p.items()}; X = {m: (2 * v[0] - v[3]) / Zm[m] for m, v in p.items()}
        # Cesaro identity: sum_{j=1}^{m-1} (3/8)(X_j - 2/3) >= ln(Z_m/Z_1)  at rho = 1/2   (from ln x <= x - 1)
        ces = {}
        if rho == Fr(1, 2):
            for m in (8, 16, 24, 32):
                avg = sum(X[j] for j in range(1, m)) / (m - 1)
                lb = Fr(2, 3) + Fr(8, 3) * Fr(math.log(Zm[m] / Zm[1])).limit_denominator(10**12) / (m - 1)
                ces[m] = dict(cesaro_X=float(avg), proved_lower=float(lb), holds=avg >= lb - Fr(1, 10**9))
        # transitions: P(c_m | c_(m-1)) at m = M
        tr = collections.defaultdict(lambda: [Fr(0)] * 4)
        for (m, w, a, s, c), n in T.items():
            if m == M: tr[a][c] += n * wt(w)
        trn = {a: [float(x / sum(v)) for x in v] for a, v in tr.items()}
        # conditional law of z_(m-1) mod 32 given z mod 4, and coin-0 preimage mass
        f = {}
        for (m, w, zp, s, c), n in Z5.items(): f[(m % 4, zp, s)] = c
        two2one = all(sorted(collections.Counter(f[(q, a + 4 * b, s)] for b in range(8)).values()) == [2, 2, 2, 2] for q in range(4) for a in range(4) for s in (0, 1) if (q, a, s) in f)
        pm = []
        for m in range(10, M + 1):
            law = collections.defaultdict(Fr)
            for (mm, w, z), n in Z8.items():
                if mm == m - 1: law[z % 32] += n * wt(w)
            for s in (0, 1):
                for a in range(4):
                    if (m % 4, a, s) not in f: continue
                    tot = sum(law[a + 4 * b] for b in range(8))
                    if tot == 0: continue
                    for c in range(4):
                        pmass = sum(law[a + 4 * b] for b in range(8) if f[(m % 4, a + 4 * b, s)] == c) / tot
                        if c == 0: pm.append(pmass)
        # free relay mass: z relays >= k steps (k = 1, 2, 3 need z mod 4, 32, 256)
        def relays(z, k):
            for _ in range(k):
                if z % 4 != 3: return False
                z = step[mach](z)
            return True
        fr = {}
        for m in (8, 16, 24, M):
            law = collections.defaultdict(Fr); tot = Fr(0)
            for (mm, w, z), n in Z8.items():
                if mm == m: law[z] += n * wt(w); tot += n * wt(w)
            fr[m] = [float(sum(v for z, v in law.items() if relays(z, k)) / tot) for k in (1, 2, 3)]
        res[str(rho)] = dict(sup_X_m_ge={m0: float(max(X[m] for m in range(m0, M + 1))) for m0 in (1, 4, 8, 12, 16, 24)},
                             cesaro=ces, trans_M=trn, P00=trn.get(0, [0])[0], two_to_one=two2one,
                             max_coin0_premass=float(max(pm)), min_coin0_premass=float(min(pm)), free_relay_mass=fr)
        print(mach, rho, json.dumps(res[str(rho)], default=str)[:1500], flush=True)
    out[mach] = res
json.dump(out, open('/mnt/project-files/coinmix343/raw/E1_second.json', 'w'), default=str, indent=1)
