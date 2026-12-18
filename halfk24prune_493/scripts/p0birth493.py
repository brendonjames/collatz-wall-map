"""Build 493 P0: the on-chain birth law, proved by closure, and checked three ways.
Cell dynamics (bottom pinned at 0, top x): letter 0 -> min(3x, 1)/2; letter 1 -> (3x - 1)/2, legal iff 3x > 1 (else death).
Chain: g_0 = 1/2, a_j = [3 g_j > 1], g_(j+1) = (3 g_j - a_j)/2.
Closure: from g_j, letter 0 gives g_0 if a_j = 1 (3g_j > 1 caps at 1) and g_(j+1) if a_j = 0; letter 1 gives g_(j+1) if a_j = 1, death if a_j = 0.
So every state reachable from 1/2 is a chain point, and a paid child (opposite letter at the birth step, from the parent's chain
state g_j) is born at g_0 (child letter 0, a_j = 1), at g_(j+1) (child letter 0 with a_j = 0 -- the parent's fatal step --
or child letter 1 with a_j = 1), or dead (child letter 1, a_j = 0).
usage: python3 -I -B p0birth493.py BIRTHS464 KTREE OUT"""
import sys
from fractions import Fraction as Fr
from collections import Counter
def chain(J):
    g = [Fr(1, 2)]; a = []
    for j in range(J):
        x = g[-1]; aj = 1 if 3 * x > 1 else 0; a.append(aj); g.append((3 * x - aj) / 2)
    return g, a
def step(x, e):
    if e: return (3 * x - 1) / 2 if 3 * x > 1 else None
    return min(3 * x, Fr(1)) / 2
def main(bfile, K, out):
    L = []; say = lambda s: (L.append(s), print(s, flush=True))
    g, a = chain(600); pos = {x: j for j, x in enumerate(g)}
    say(f'chain g_0..g_9: {", ".join(map(str, g[:10]))}; digits a_0..a_39: {"".join(map(str, a[:40]))}')
    # 1. closure, exactly, for every j < 600
    ok = True
    for j in range(599):
        x = g[j]; s0 = step(x, 0); s1 = step(x, 1)
        exp0 = g[0] if a[j] else g[j + 1]; exp1 = g[j + 1] if a[j] else None
        ok &= (s0 == exp0) and (s1 == exp1)
    say(f'closure lemma checked exactly for j = 0..598: {ok}')
    say(f'chain points distinct (denominator of g_j is 2^(j+1)): {all(g[j].denominator == 2 ** (j + 1) for j in range(600))}')
    # 2. 464's census of births to weight 19 (K0 = 18), states as X = x 2^300
    rows = [l.split() for l in open(bfile) if l.startswith('B ')]
    tot = 0; off = 0; deep = 0; per_w = Counter(); per_wj = Counter()
    for _, w, c, X in rows:
        x = Fr(int(X, 16), 1 << 300); c = int(c); tot += c; per_w[int(w)] += c; per_wj[(int(w), pos.get(x))] += c
        if x not in pos: off += c
        else: deep = max(deep, pos[x])
    say(f'464 birth census (weights 2..19): {len(rows)} distinct (weight, state) rows, {tot} births, off-chain {off}, deepest room {deep}')
    # 3. an independent exact tree to weight K: every node, every paid child, the predicted room versus the actual one
    births = Counter(); mism = 0; dead_pred_ok = 0; nodes = 0
    def walk(k, x, t0):
        t = t0; states = {}
        while True:
            states[t] = (k, x)
            e = k & 1; nx = step(x, e)
            if nx is None: return t + 1, states            # dies at step t: T = t + 1 (steps 0..t taken, last fatal)
            x = nx; k = (3 * k + e) // 2; t += 1
            if t > 400: raise SystemExit('runaway')
    def dfs(r, w, tb, k0, x0, t0):
        nonlocal mism, nodes
        T, st = walk(k0, x0, t0)
        if w >= K: return
        for m in range(tb + 1, T):
            nodes += 1
            k, x = st[m]; j = pos[x]; parent_letter = k & 1
            kc = k + 3 ** m; e = kc & 1                      # flip lemma: the child's k at step m is k + 3^m (opposite parity)
            nx = step(x, e)
            c = 1 - parent_letter                            # the paid child takes the opposite letter
            pred = (0 if a[j] else j + 1) if c == 0 else (j + 1 if a[j] else 'dead')
            got = 'dead' if nx is None else pos.get(nx, 'OFF')
            mism += (pred != got)
            if nx is None: continue
            births[(w + 1, got)] += 1
            dfs(r + (1 << m), w + 1, m, (3 * kc + e) // 2, nx, m + 1)
    dfs(1, 1, 0, 1, Fr(1, 2), 0)
    say(f'independent exact tree to weight {K}: {nodes} paid children examined; predicted-room mismatches {mism}')
    for w in range(2, K + 1):
        c = Counter({j: n for (ww, j), n in births.items() if ww == w}); n = sum(c.values())
        say(f'  weight {w}: {n} births; rooms ' + ', '.join(f'{j}:{c[j]}' for j in sorted(c)[:8]) + (' ...' if len(c) > 8 else ''))
    same = all(births[(w, j)] == per_wj[(w, j)] for w in range(2, K + 1) for j in set(jj for ww, jj in per_wj if ww == w) | set(jj for ww, jj in births if ww == w))
    say(f'room-by-room birth counts equal 464\'s census for every weight 2..{K}: {same}')
    open(out, 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3])
