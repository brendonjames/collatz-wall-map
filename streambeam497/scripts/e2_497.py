#!/usr/bin/env python3
"""Build 497 E2 analysis: the exact B_{3,2} census Tmax(B) (468's table for B <= 64, this build's engine for B = 16..60
regression and B = 65, 66) against 433's record equation  B ln2 = T ln(1/rho) + 1.5 ln T - ln C  (rho = 0.5106658211,
C = 1.2256), and the price of B = 67..72 from the node growth.  Writes raw/E2_table.txt."""
import sys, os, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
rho, C = 0.5106658211, 1.2256
def tstar(B):
    lo, hi = 1e-6, 10 * B + 10
    f = lambda T: T * math.log(1 / rho) + 1.5 * math.log(T) - math.log(C) - B * math.log(2)
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) > 0: hi = m
        else: lo = m
    return (lo + hi) / 2
def parse(fn, key='B'):
    d = {}
    for l in open(fn):
        p = l.split()
        if not p or p[0] != 'B': continue
        if 'HMAX' in p and p[p.index('HMAX') + 1] != '-1': continue
        B = int(p[1]); d[B] = {'T': int(p[p.index('Tmax') + 1]), 'X': int(p[p.index('champion') + 1]), 'tape': int(p[p.index('tape') + 1]),
                               'ring': int(p[p.index('ring') + 1]), 'nodes': int(p[p.index('nodes') + 1]), 'wall': float(p[p.index('wall') + 1]),
                               'status': p[p.index('status') + 1] if 'status' in p else 'EXACT'}
    return d
old = parse('/mnt/project-files/diversebeam468/raw/E2_tree_exact.txt')
new = parse(os.path.join(RAW, 'E2_regress_16_60.txt'))
for fn in ('E2_tree65.txt', 'E2_tree66.txt'):
    if os.path.exists(os.path.join(RAW, fn)): new.update(parse(os.path.join(RAW, fn)))
# B = 66: the capped head run skipped exactly the tail of the frontier (dynamic schedule hands tasks out in increasing order
# and the cap is checked only before a task starts); the tail run covers tasks i >= first.  Combine.
h = open(os.path.join(RAW, 'E2_tree66.txt')).read().split(); t = open(os.path.join(RAW, 'E2_tree66_tail.txt')).read().split()
nF, skipped, first = int(h[h.index('tasks') + 1]), int(h[h.index('skipped') + 1]), int(t[t.index('first') + 1])
assert nF - skipped == first and t[t.index('status') + 1] == 'EXACT'
th = parse(os.path.join(RAW, 'E2_tree66_tail.txt'))[66]; hh = new[66]
win = hh if (hh['T'], -hh['X']) >= (th['T'], -th['X']) else th
new[66] = dict(win); new[66]['nodes'] = hh['nodes'] + th['nodes']; new[66]['wall'] = hh['wall'] + th['wall']; new[66]['status'] = 'EXACT(head+tail)'
out = open(os.path.join(RAW, 'E2_table.txt'), 'w')
def P(s): print(s); out.write(s + '\n')
reg = [B for B in range(16, 61) if B in new and B in old]
same = all(new[B]['T'] == old[B]['T'] and new[B]['X'] == old[B]['X'] and new[B]['nodes'] == old[B]['nodes'] for B in reg)
P(f'regression B = 16..60 against 468 (Tmax, champion, node count): {same} on {len(reg)} boxes')
sp = [old[B]['wall'] / new[B]['wall'] for B in reg if B >= 52 and new[B]['wall'] > 0]
P(f'speed-up over 468 at B = 52..60 (same 4 threads): ' + ', '.join(f'{s:.1f}x' for s in sp))
P('B | Tmax | champion | tape/ring | ring/B | T* (433 equation) | Tmax - T* | nodes | wall s | status | source')
tab = {}
for B in range(33, 67):
    src = new if B in new else old
    if B not in src: continue
    r = src[B]; ts = tstar(B); tab[B] = (r['T'], ts)
    P(f'{B} | {r["T"]} | {r["X"]} | {r["tape"]}/{r["ring"]} | {r["ring"] / B:.3f} | {ts:.2f} | {r["T"] - ts:+.2f} | {r["nodes"]} | {r["wall"]:.1f} | {r["status"]} | {"497" if src is new else "468"}')
ex = [B for B in tab if new.get(B, old.get(B))['status'].startswith('EXACT')]
P(f'mean Tmax - T* over exact boxes B = 33..{max(ex)}: {sum(tab[B][0] - tab[B][1] for B in ex) / len(ex):+.3f}')
g = [old[B + 1]['nodes'] / old[B]['nodes'] for B in range(56, 64)]
gm = math.exp(sum(map(math.log, g)) / len(g))
P(f'node growth per bit, B = 56..64: geometric mean {gm:.3f}')
base = max(B for B in new if new[B]['status'].startswith('EXACT'))
w0, n0 = new[base]['wall'], new[base]['nodes']
for B in range(base + 1, 73):
    P(f'price B = {B}: ~{n0 * gm ** (B - base):.2e} nodes, ~{w0 * gm ** (B - base) / 60:.0f} min on 4 threads; T* = {tstar(B):.2f}')
