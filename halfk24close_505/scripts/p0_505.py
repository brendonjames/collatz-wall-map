"""Build 505 P0: exact partition of the 4,255 weight-8 roots, and the K = 18 regression of k24close505.c.
usage: python3 -I -B p0_505.py SLICE493 FULL464 HALFOPEN387 REGRESS_K18 OUT_LIST OUT_REPORT"""
import sys, re
from fractions import Fraction as Fr
s493, f464, h387, rk18, outlist, outrep = sys.argv[1:7]
L = []
def say(x): L.append(x); print(x)
S = open(s493).read().splitlines()
skipped = [tuple(map(int, l.split()[1:])) for l in S if l.startswith('SKIPPED ')]
done = [tuple(map(int, l.split()[1:])) for l in S if l.startswith('DONE438 ')]
pri = (0, 2, 4, 5, 24, 37, 61, 70)
m = re.search(r'tasks (\d+) completed (\d+) priority\(438-skipped\) (\d+) priority_completed (\d+)', open(s493).read())
say(f'493 header: tasks {m[1]} completed {m[2]} priority {m[3]} priority_completed {m[4]}')
completed = done + [pri]                 # the priority (stem) task completed (header: priority_completed 1); it is not printed as DONE438
say(f'493 completed roots (DONE438 lines + the stem task) {len(completed)}, distinct {len(set(completed))}')
say(f'493 skipped roots {len(skipped)}, distinct {len(set(skipped))}')
R = open(rk18).read().splitlines()
allroots = [tuple(map(int, l.split()[1:])) for l in R if l.startswith('DONE ')]
say(f'independent census of weight-8 roots (k24close505 at K = 18, every task run): {len(allroots)}, distinct {len(set(allroots))}')
A, C, Sk = set(allroots), set(completed), set(skipped)
say(f'completed & skipped = {len(C & Sk)} (overlap)')
say(f'all - (completed | skipped) = {len(A - (C | Sk))} (missing)')
say(f'(completed | skipped) - all = {len(C | Sk) - len((C | Sk) & A)} (foreign)')
say(f'duplicates: completed {len(completed) - len(C)}, skipped {len(skipped) - len(Sk)}')
part = len(C & Sk) == 0 and A == C | Sk and len(completed) == len(C) and len(skipped) == len(Sk) and len(A) == 4255 and len(C) == 1818 and len(Sk) == 2437
say(f'PARTITION 1818 + 2437 = 4255, disjoint, 0 missing, 0 duplicates: {part}')
assert all(r[0] == 0 and len(r) == 8 and list(r) == sorted(set(r)) for r in A)
open(outlist, 'w').write(''.join('SKIPPED ' + ' '.join(map(str, r)) + '\n' for r in skipped))
# regression: rows w <= 18 at K = 18 against 464's complete K = 23 run (ints, nodes, H, champion, T histogram) and 387's half-open K = 22 run
def rows(path, kmax):
    t = open(path).read(); out = {}
    for mm in re.finditer(r'^w (\d+) ints (\d+) nodes (\d+) Hcell (\d+) champ_bits([ 0-9]+)', t, re.M):
        w = int(mm[1])
        if w <= kmax: out[w] = (int(mm[2]), int(mm[3]), int(mm[4]), tuple(map(int, mm[5].split())))
    return out
def hists(path, kmax):
    t = open(path).read(); out = {}
    for mm in re.finditer(r'^hist w (\d+):([ 0-9]+)$', t, re.M):
        w = int(mm[1])
        if w <= kmax: out[w] = tuple(map(int, mm[2].split()))
    return out
a, b, c = rows(rk18, 18), rows(f464, 18), rows(h387, 18)
say(f'K18 rows: {len(a)}; equal to 464 (ints, nodes, H, least champion) for w = 1..18: {a == b}; equal to 387 half-open K22: {a == c}')
ha, hb = hists(rk18, 18), hists(f464, 18)
say(f'K18 T-histograms equal to 464 for w = 1..18: {ha == hb}')
# per-task conservation at K = 18: sum of TASK ints_18 equals the w 18 row
tk = [l for l in R if l.startswith('TASK ')]
s17 = sum(int(l.split('|')[1].split()[0]) for l in tk); s18 = sum(int(l.split('|')[1].split()[1]) for l in tk)
say(f'K18 per-task sums: ints17 {s17} (row {a[17][0]}), ints18 {s18} (row {a[18][0]}): {s17 == a[17][0] and s18 == a[18][0]}')
say(f'P0 VERDICT: {part and a == b and a == c and ha == hb and s18 == a[18][0]}')
open(outrep, 'w').write('\n'.join(L) + '\n')
