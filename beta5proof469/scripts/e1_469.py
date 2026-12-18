# Build 469 E1: where does 443's leftover 13-19% merge suppression come from?
# Level t -> t+1, slot k receives E = 2^-1 c (c in slot k) and O = 2^-1 (p c' + 1) (c' in slot k-1), all mod p^k.
# A merge at t+1 is exactly a pair (c, c') at level t with c == p c' + 1 (mod p^k).
# Part A (T up to 22, numpy, exact int64): birthday model resolved inside classes mod p, p^2, p^3 (same convention as 443),
#          plus the cousin check: E(O(g)) - O(E(g)) == -1/4 (mod p^k) for every grandparent g, so cousins never merge.
# Part B (T = 20, full history kept): kin depth. For every actual merge pair (c, c') and for a sample of near-miss pairs
#          (c == p c' + 1 mod p^2 but not a merge), walk both ancestries back until they share an ancestor; record that depth j.
# usage: e1_469.py PART T PLIST OUT     (PART = A or B)
import sys, math, random
sys.dont_write_bytecode = True
import numpy as np
PART = sys.argv[1]; T = int(sys.argv[2]); PL = [int(x) for x in sys.argv[3].split(',')]; OUT = sys.argv[4]
out = []
def say(s): out.append(s); print(s, flush=True)
G = 64
def order(a, m):
    o, x = 1, a % m
    while x != 1: x = x * a % m; o += 1
    return o
def step(S, t, p):
    """S: dict k -> sorted int64 array at level t. returns (new S, E dict, O dict)."""
    new = {}; Ed = {}; Od = {}
    for k in range(0, t + 2):
        pk = p ** k
        E = O = None
        if k in S:
            c = S[k]; E = np.where(c % 2 == 0, c // 2, (c + pk) // 2); E.sort()
        if k - 1 in S and k >= 1:
            c = S[k - 1]; pk1 = p ** (k - 1)
            O = np.where(c % 2 == 1, (p * c + 1) // 2, (p * (c + pk1) + 1) // 2); O.sort()
        Ed[k] = E; Od[k] = O
        parts = [x for x in (E, O) if x is not None]
        if parts:
            u = np.unique(np.concatenate(parts))
            if len(u): new[k] = u
    return new, Ed, Od

for p in PL:
    dens = order(2, p) / p
    if PART == 'A':
        S = {0: np.array([0], dtype=np.int64)}
        tot = {'act': 0, 'cell': 0.0, 'r1': 0.0, 'r2': 0.0, 'r3': 0.0, 'cous_pairs': 0, 'cous_merge': 0}
        perlev = []
        for t in range(T):
            new, Ed, Od = step(S, t, p)
            la = 0; lc = 0.0; l3 = 0.0; l2 = 0.0
            for k in range(1, t + 2):
                E = Ed.get(k); O = Od.get(k)
                if E is None or O is None or not len(E) or not len(O): continue
                W = p ** k
                m = len(np.intersect1d(E, O, assume_unique=True))
                ce = np.minimum((E.astype(np.float64) * G / W).astype(np.int64), G - 1)
                co = np.minimum((O.astype(np.float64) * G / W).astype(np.int64), G - 1)
                bE = np.bincount(ce, minlength=G); bO = np.bincount(co, minlength=G)
                pr = float((bE * bO).sum()) / (dens * W / G)
                rr = []
                for mod in (p, p * p, p ** 3):
                    if W < G * mod * 4: rr.append(rr[-1] if rr else pr); continue  # too few slots: keep the finest lens that fits
                    kE = ce * mod + E % mod; kO = co * mod + O % mod
                    BE = np.bincount(kE, minlength=G * mod); BO = np.bincount(kO, minlength=G * mod)
                    rr.append(float((BE * BO).sum()) / (W / (G * mod)))
                tot['act'] += m; tot['cell'] += pr; tot['r1'] += rr[0]; tot['r2'] += rr[1]; tot['r3'] += rr[2]
                la += m; lc += pr; l2 += rr[1]; l3 += rr[2]
            # cousins: grandparent g in slot k-1 at level t-1 (here: g in S at level t, children at t+1, grandchildren at t+2 checked next step)
            # direct check of the algebra on this level: for each g in slot j, E(O(g)) vs O(E(g)) in slot j+1 mod p^(j+1)
            for j, g in S.items():
                pk = p ** (j + 1); pj = p ** j
                o = np.where(g % 2 == 1, (p * g + 1) // 2, (p * (g + pj) + 1) // 2) % pk if j + 1 <= 22 else None
                if o is None: continue
                eo = np.where(o % 2 == 0, o // 2, (o + pk) // 2)
                e = np.where(g % 2 == 0, g // 2, (g + pj) // 2)
                oe = np.where(e % 2 == 1, (p * e + 1) // 2, (p * (e + pj) + 1) // 2)
                tot['cous_pairs'] += len(g); tot['cous_merge'] += int((eo == oe).sum())
                inv4 = pow(4, -1, pk)
                assert np.all((eo - oe) % pk == (-inv4) % pk), 'cousin algebra fails'
            perlev.append((t + 1, la, lc, l2, l3))
            S = new
        U = sum(len(v) for v in S.values())
        say(f'p = {p}, depth {T}: U = {U}, admissible density {dens:.4f}')
        say(f'   all levels: actual merges {tot["act"]}; cell birthday {tot["cell"]:.0f} (ratio {tot["act"] / tot["cell"]:.4f}); '
            f'inside classes mod p {tot["r1"]:.0f} ({tot["act"] / tot["r1"]:.4f}); mod p^2 {tot["r2"]:.0f} ({tot["act"] / tot["r2"]:.4f}); '
            f'mod p^3 {tot["r3"]:.0f} ({tot["act"] / tot["r3"]:.4f})')
        say(f'   cousin pairs checked {tot["cous_pairs"]}: merges among them {tot["cous_merge"]} (algebra: E(O(g)) - O(E(g)) = -1/4 mod p^k, asserted on every one)')
        for (t1, la, lc, l2, l3) in perlev[-6:]:
            say(f'      level {t1}: actual {la}, cell {lc:.0f} ({la / max(lc, 1e-9):.3f}), mod p^2 {l2:.0f} ({la / max(l2, 1e-9):.3f}), mod p^3 {l3:.0f} ({la / max(l3, 1e-9):.3f})')
    else:
        # Part B: full history (python sets), kin depth of merge pairs vs near-miss pairs at the last step T-1 -> T
        rng = random.Random(469 + p)
        S = {0: np.array([0], dtype=np.int64)}
        hist = [{0: {0}}]
        for t in range(T - 1):
            S, _, _ = step(S, t, p)
            hist.append({k: set(v.tolist()) for k, v in S.items()})
        inv2 = {}
        def parents(lev, k, v):
            """parents of (k, v) at level lev (v lives at level lev), as (k', v') at level lev-1."""
            res = []
            pk = p ** k
            if k in hist[lev - 1]:
                c = (2 * v) % pk
                if c in hist[lev - 1][k]: res.append((k, c))
            if k >= 1 and (k - 1) in hist[lev - 1] and (2 * v - 1) % p == 0:
                pk1 = p ** (k - 1)
                c = ((2 * v - 1) // p) % pk1 if (2 * v - 1) >= 0 else ((2 * v - 1 + pk) // p) % pk1
                if c in hist[lev - 1][k - 1]: res.append((k - 1, c))
            return res
        CAP = 4000
        WALL = {}
        def kin_depth(a, b, lev):
            A = {a}; B = {b}; j = 0
            while True:
                if A & B: return (j, max(x[0] for x in (A & B)))
                if lev - j == 0: return None
                if len(A) > CAP or len(B) > CAP: return -j  # gave up deeper than j
                A = {q for x in A for q in parents(lev - j, *x)}
                B = {q for x in B for q in parents(lev - j, *x)}
                j += 1
        lev = T - 1
        Sl = hist[lev]
        merges = []; near = []
        for k in range(1, lev + 2):
            if k not in Sl or (k - 1) not in Sl: continue
            pk = p ** k; ck = Sl[k]
            for c1 in Sl[k - 1]:
                target = (p * c1 + 1) % pk
                if target in ck: merges.append((k, target, c1))
            # near misses: c == p c' + 1 mod p^2, not a merge; sample
            if pk > p * p:
                byres = {}
                for c in ck: byres.setdefault(c % (p * p), []).append(c)
                cand = list(Sl[k - 1])
                for _ in range(min(300, len(cand))):
                    c1 = rng.choice(cand); r = (p * c1 + 1) % (p * p)
                    if r in byres:
                        c = rng.choice(byres[r])
                        if c != (p * c1 + 1) % pk: near.append((k, c, c1))
        def dist(pairs):
            h = {}
            for (k, c, c1) in pairs:
                d = kin_depth((k, c), (k - 1, c1), lev)
                if isinstance(d, tuple):
                    j, i = d; key = j
                    marg = (j + 1) - (i + 1) * math.log2(p)   # kin wall: margin <= 0 means only an exact integer identity can merge
                    mb = 'behind' if marg <= 0 else ('0-4' if marg <= 4 else ('4-8' if marg <= 8 else '>8'))
                    WALL.setdefault(id(pairs), {}); WALL[id(pairs)][mb] = WALL[id(pairs)].get(mb, 0) + 1
                else: key = 'root/none' if d is None else f'>{-d}'
                h[key] = h.get(key, 0) + 1
            return h
        rng.shuffle(near); near = near[:3000]
        ms = merges if len(merges) <= 3000 else rng.sample(merges, 3000)
        hm = dist(ms); hn = dist(near)
        say(f'p = {p}, step {lev} -> {lev + 1}: merges {len(merges)} (kin-depth on {len(ms)}), near-miss pairs sampled {len(near)}')
        keys = sorted(set(hm) | set(hn), key=lambda x: (isinstance(x, str), x if not isinstance(x, str) else 0, str(x)))
        say('   kin depth j | merge pairs | near-miss pairs')
        for kk in keys: say(f'      {kk} | {hm.get(kk, 0)} | {hn.get(kk, 0)}')
        sh_m = sum(v for kk, v in hm.items() if isinstance(kk, int) and kk <= 6) / max(1, len(ms))
        sh_n = sum(v for kk, v in hn.items() if isinstance(kk, int) and kk <= 6) / max(1, len(near))
        wm = WALL.get(id(ms), {}); wn = WALL.get(id(near), {})
        say('   kin-wall margin (j+1) - (i+1) log2 p, i = slot of the shared ancestor | merge pairs | near-miss pairs')
        for mb in ('behind', '0-4', '4-8', '>8'): say(f'      {mb} | {wm.get(mb, 0)} | {wn.get(mb, 0)}')
        say(f'   share with a common ancestor within 6 steps: merges {sh_m:.4f}, near-miss {sh_n:.4f}')
open(OUT, 'w').write('\n'.join(out) + '\n')
