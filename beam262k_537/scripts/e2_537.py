#!/usr/bin/env python3
"""Build 537 E2 analysis: the exact B_{3,2} cone census at B = 67 (tree537 = tree497 unchanged, head run capped + tail run)
against the record equation  B ln2 = T ln(1/rho) + 1.5 ln T - ln C  (rho = 0.5106658211, C = 1.2256, the constants used by
497), with 497's table for B = 33..66 read as is.  Writes raw/E2_table.txt."""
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
def rec(fn):
    p = open(fn).read().split()
    g = lambda k, f=int: f(p[p.index(k) + 1])
    return dict(B=g('B'), T=g('Tmax'), X=g('champion'), tape=g('tape'), ring=g('ring'), nodes=g('nodes'), wall=g('wall', float),
                tasks=g('tasks'), first=g('first'), skipped=g('skipped'), status=g('status', str))
h = rec(os.path.join(RAW, 'E2_tree67_head.txt'))
out = open(os.path.join(RAW, 'E2_table.txt'), 'w')
def P(s): print(s); out.write(s + '\n')
P(f'head run: B 67, Tmax {h["T"]}, nodes {h["nodes"]}, wall {h["wall"]} s, tasks {h["tasks"]}, skipped {h["skipped"]}, status {h["status"]}')
if h['status'] == 'PARTIAL':
    t = rec(os.path.join(RAW, 'E2_tree67_tail.txt'))
    assert t['first'] == h['tasks'] - h['skipped'] and t['status'] == 'EXACT', 'tail does not cover the skipped frontier'
    P(f'tail run: first task {t["first"]} = tasks - skipped, Tmax {t["T"]}, nodes {t["nodes"]}, wall {t["wall"]} s, status {t["status"]}')
    win = h if (h['T'], -h['X']) >= (t['T'], -t['X']) else t
    comb = dict(win); comb['nodes'] = h['nodes'] + t['nodes']; comb['wall'] = h['wall'] + t['wall']; comb['status'] = 'EXACT(head+tail)'
else: comb = h
T67 = tstar(67)
P('B | Tmax | champion | tape/ring | ring/B | T* | Tmax - T* | nodes | wall s | status')
prev = [l for l in open('/mnt/project-files/streambeam497/raw/E2_table.txt') if l[:2].isdigit()]
for l in prev: out.write(l)
c = comb
P(f'67 | {c["T"]} | {c["X"]} | {c["tape"]}/{c["ring"]} | {c["ring"] / 67:.3f} | {T67:.2f} | {c["T"] - T67:+.2f} | {c["nodes"]} | {c["wall"]:.1f} | {c["status"]} | 537')
gaps = [float(l.split('|')[6]) for l in prev] + ([c['T'] - T67] if c['status'].startswith('EXACT') else [])
P(f'mean Tmax - T* over exact boxes B = 33..{66 + c["status"].startswith("EXACT")}: {sum(gaps) / len(gaps):+.3f}')
n66 = 96376726734
P(f'node growth 66 -> 67: {c["nodes"] / n66:.3f} (497 priced 1.518 per bit, ~1.46e+11 nodes)')
