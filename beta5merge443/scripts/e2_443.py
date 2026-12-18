# Build 443 E2: pricing the same-step merges (pb + 1, b) with a birthday model.
# Level t -> t+1, slot k receives two internally-distinct streams: E (even children of slot k) and O (odd children of slot k-1).
# A duplicate between them is exactly a merge point: the even value x = p b + 1 meets the odd value b at the same step.
# A. one-step test: actual E/O matches vs a cell-resolved birthday prediction sum_cells nE nO / slots (slots = admissible values).
# B. pure recursion: n_{t+1}(k) = nE + nO - nE nO / N_k (N_k = admissible values below p^k), no dynamics at all.
# Both against 402's static null (all C(t, k) prefixes thrown at once into N_k slots).
# usage: e2_443.py T PLIST OUT
import sys, math
sys.dont_write_bytecode = True
T = int(sys.argv[1]); PL = [int(x) for x in sys.argv[2].split(',')]; OUT = sys.argv[3]
out = []
def say(s): out.append(s); print(s, flush=True)
G = 64
def order(a, m):
    o, x = 1, a % m
    while x != 1: x = x * a % m; o += 1
    return o
for p in PL:
    pf = 3 if p == 9 else p
    dens = (6 / 9) if p == 9 else order(2, p) / p
    def Nk(k): return 1 if k == 0 else dens * p ** k
    S = {0: [0]}; act = {}; pred = {}; predR = {}; predR2 = {}
    for t in range(T):
        new = {}
        for k in range(0, t + 2):
            E = []; O = []
            if k in S:
                pk = p ** k
                E = sorted((c // 2) if c % 2 == 0 else (c + pk) // 2 for c in S[k])
            if k - 1 in S:
                pk1 = p ** (k - 1)
                O = sorted((p * c + 1) // 2 if c % 2 == 1 else (p * (c + pk1) + 1) // 2 for c in S[k - 1])
            sE = set(E); m = sum(1 for o in O if o in sE)
            if E and O and k >= 1:
                W = p ** k; cE = [0] * G; cO = [0] * G
                for v in E: cE[v * G // W] += 1
                for v in O: cO[v * G // W] += 1
                pr = sum(cE[i] * cO[i] / (dens * W / G) for i in range(G))
                # residue-resolved: slots of one residue class mod p^j in a cell = W / (G p^j)
                prr = []
                for mod in (p, p * p):
                    if W < G * mod * 4: prr.append(pr); continue
                    dE = {}; dO = {}
                    for v in E: key = (v * G // W, v % mod); dE[key] = dE.get(key, 0) + 1
                    for v in O: key = (v * G // W, v % mod); dO[key] = dO.get(key, 0) + 1
                    prr.append(sum(cnt * dE.get(key, 0) for key, cnt in dO.items()) / (W / (G * mod)))
            else: pr = 0.0; prr = [0.0, 0.0]
            act[(t + 1, k)] = m; pred[(t + 1, k)] = pr; predR[(t + 1, k)] = prr[0]; predR2[(t + 1, k)] = prr[1]
            new[k] = sorted(sE | set(O)) if (E or O) else []
        S = {k: v for k, v in new.items() if v}
    # A: one-step test aggregated over steps, per k at the last 6 levels
    say(f'p = {p} (admissible density {dens:.4f}), depth {T}: U = {sum(len(v) for v in S.values())}')
    rows = []
    for k in range(2, T + 1):
        a = sum(act.get((t, k), 0) for t in range(T - 5, T + 1)); b = sum(pred.get((t, k), 0) for t in range(T - 5, T + 1))
        if a + b > 50: rows.append(f'k={k}: {a}/{b:.0f} = {a / b:.3f}')
    say('   A. same-step merges, levels t = %d..%d, actual / cell-birthday prediction: ' % (T - 5, T) + ', '.join(rows))
    tota = sum(act.values()); totp = sum(pred.values())
    say(f'      all levels, all k: actual {tota}, predicted {totp:.0f}, ratio {tota / totp:.4f}')
    tr = sum(predR.values()); tr2 = sum(predR2.values())
    say(f'      residue-resolved birthday (E and O matched inside each class mod p): predicted {tr:.0f}, actual/predicted {tota / tr:.4f}; inside each class mod p^2: predicted {tr2:.0f}, actual/predicted {tota / tr2:.4f}')
    oc = {}
    for v in O: oc[v % p] = oc.get(v % p, 0) + 1
    say(f'      (last slot) O-stream residues mod p: {oc} -- every odd child is 1/2 mod p, since 2 v = p b + 1')
    # B: pure recursion (lam = 1), and C: the same recursion with the measured step-merge efficiency lam = actual / cell prediction
    def recur(lam):
        n = {0: 1.0}
        for t in range(T):
            m = {}
            for k in range(0, t + 2):
                nE = n.get(k, 0.0); nO = n.get(k - 1, 0.0)
                m[k] = nE + nO - (lam * nE * nO / Nk(k) if k >= 1 else 0.0)
            n = m
        return n
    n = recur(1.0); lam = tota / totp; nc = recur(lam)
    say('   B/C. per-k at depth %d: observed U(t,k) | recursion lam=1 | recursion lam=%.3f | static null N(1 - e^(-C/N)) | observed/static | lam=1/static | lam/static' % (T, lam))
    for k in range(1, T + 1):
        obs = len(S.get(k, [])); C = math.comb(T, k); N = Nk(k)
        st = N * (1 - math.exp(-C / N)) if N > 0 else 1
        if C >= 200:
            say(f'      k={k}: {obs} | {n[k]:.0f} | {nc[k]:.0f} | {st:.0f} | {obs / st:.3f} | {n[k] / st:.3f} | {nc[k] / st:.3f}')
    tot = sum(len(v) for v in S.values())
    say(f'      totals: observed {tot}, recursion lam=1 {sum(n.values()):.0f} ({sum(n.values()) / tot:.4f}), recursion lam={lam:.3f} {sum(nc.values()):.0f} ({sum(nc.values()) / tot:.4f})')
open(OUT, 'w').write('\n'.join(out) + '\n')
