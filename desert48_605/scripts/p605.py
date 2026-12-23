# Build 605 merger/analysis: sums the shard checkpoint raw/shards_R<R>.txt, the top levels raw/top_R<R>.txt and the weighted tallies raw/dump_R<R>.txt
# of desert605 (desert574 + free-run tallies), checks every shard's levels 14..44 against desert45_574's own shard file line by line, extends the
# all-size bound and tau_d*, and turns the tallies into the exact low-weight part of the relay partition function Z_d(x) at x = rho^2 = 16/49.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B desert48_605/scripts/p605.py   -> raw/B.txt, raw/B.json
import os, json, glob, re, math
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def fr(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
def shards(fn, R, FL):
    out = {}
    for ln in open(fn):
        p = ln.split()
        if not p or p[0] != 'S': continue
        nl = R - FL + 1; k = 9
        nd = list(map(int, p[k:k + nl])); k += nl + 1; Ms = list(map(int, p[k:k + nl])); k += nl + 1; ag = [int(v, 16) for v in p[k:k + nl]]; k += nl + 1
        out[int(p[1])] = dict(ovf=int(p[7]), nodes=nd, M=Ms, arg=ag, best=list(map(int, p[k:])))
    return out
R = int(re.search(r'R(\d+)', sorted(glob.glob(os.path.join(RAW, 'shards_R*.txt')))[-1]).group(1))
top = open(os.path.join(RAW, f'top_R{R}.txt')).read().split('\n'); head = top[0]; FL = int(head.split()[4]); NFRO = int(head.split()[6])
nodes = {}; M = {}; arg = {}; best = {}
for ln in top[1:]:
    p = ln.split()
    if p and p[0] == 'L': q = int(p[1]); nodes[q] = int(p[3]); M[q] = int(p[5]); arg[q] = int(p[7], 16)
    if p and p[0] == 'best':
        for d, v in enumerate(map(int, p[1:]), 1):
            if v >= 0: best[d] = min(best.get(d, 10**9), v)
S = shards(os.path.join(RAW, f'shards_R{R}.txt'), R, FL); ovf = 0
for i, s in S.items():
    ovf |= s['ovf']
    for j, q in enumerate(range(FL, R + 1)):
        nodes[q] = nodes.get(q, 0) + s['nodes'][j]
        if s['nodes'][j] and (s['M'][j] > M.get(q, -1) or (s['M'][j] == M.get(q, -1) and s['arg'][j] < arg[q])): M[q] = s['M'][j]; arg[q] = s['arg'][j]
    for d, v in enumerate(s['best'], 1):
        if v >= 0: best[d] = min(best.get(d, 10**9), v)
complete = len(S) == NFRO
rec(f'B1 BIT-DESERT TREE TO LEVEL R = {R} (weight {R + 2}) (COMPUTER-ASSISTED, exact 256-bit). {head}')
rec(f'   shards finished: {len(S)}/{NFRO} (frontier = level {FL}); overflow flag {ovf}; complete: {complete}')
# shard-by-shard overlap with Build 574 (R = 44): every shard's node counts, M and argmax on levels FL..44
O = shards(os.path.join(ROOT, 'desert45_574', 'raw', 'shards_R44.txt'), 44, FL); nl = min(R, 44) - FL + 1
same = sum(1 for i in S if i in O and S[i]['nodes'][:nl] == O[i]['nodes'][:nl] and S[i]['M'][:nl] == O[i]['M'][:nl] and S[i]['arg'][:nl] == O[i]['arg'][:nl])
rec(f'   shard-by-shard overlap with desert45_574 (levels {FL}..{min(R, 44)}: node counts, M, smallest argmax): {same} of {len(S)} finished shards identical')
Dm = 0; tab = {}
for q in range(R + 1):
    Dm = max(Dm, M[q]); tab[q] = dict(nodes=nodes[q], M=M[q], Dmax=Dm, arg=str(arg[q]))
    if q >= 40: rec(f'   level {q:2d} (weight {q + 2}): nodes {nodes[q]:>14,}  M(r) = {M[q]}  D_max = {Dm}  argmax T = {arg[q]} (weight {pop(arg[q])}, free run {fr(arg[q])})')
okarg = all(pop(arg[q]) == q + 2 and fr(arg[q]) == M[q] for q in range(R + 1))
rec(f'   every level\'s smallest argmax start has binary weight r + 2 and free run M(r) (big-integer re-check): {okarg}')
r44 = [nodes[q + 1] / nodes[q] for q in range(R - 4, R)]
rec(f'   last level-to-level growth ratios: ' + ', '.join(f'{x:.4f}' for x in r44))
tau = {d: best[d] + 2 for d in sorted(best)}
B574 = json.load(open(os.path.join(ROOT, 'desert45_574', 'raw', 'B.json')))['B1']; t574 = {int(k): v for k, v in B574['tau'].items()}
agree_tau = all(tau[d] == t574[d] for d in t574 if d in tau) and all(d in tau for d in t574 if t574[d] <= R + 2)
rec(f'   tau_d* re-derived from the tree alone, d = 1..{max(tau)}: d <= 75 equal to desert45_574: {agree_tau};  new: ' + ' '.join(f'{d}:{tau[d]}' for d in sorted(tau) if d > 75))
if complete and ovf == 0:
    rec(f'   ALL-SIZE BOUND (COMPUTER-ASSISTED, exact): no positive start of binary weight <= {R + 2} free-runs more than D_max = {Dm} steps, at any size.')
    rec(f'   Hence tau_d* >= {R + 3} for every d > {Dm}.')
OUT['B1'] = dict(R=R, FL=FL, shards=len(S), NF=NFRO, complete=complete, overflow=ovf, same574=same, levels=tab, tau=tau, agree_tau=agree_tau, Dmax=Dm, argok=okarg)
# B2 the weighted tallies: NF[r][d] = level-r nodes with free run >= d, NS[r][d] = those with T < 8^d as well
NFt = {}; NSt = {}; dsh = []
for fn in sorted(glob.glob(os.path.join(RAW, f'dump_R{R}_*.txt'))):        # one dump per run; runs cover disjoint shard sets and merge by addition
    D = open(fn).read().split('\n'); dsh += list(map(int, D[0].split('shards')[1].split()))
    for ln in D[1:]:
        p = ln.split()
        if p and p[0] in ('NF', 'NS'):
            t = NFt if p[0] == 'NF' else NSt; q = int(p[1]); v = [0] + list(map(int, p[2:]))
            t[q] = [a + b for a, b in zip(t[q], v)] if q in t else v
rec(f'   tally dumps merged: {len(glob.glob(os.path.join(RAW, f"dump_R{R}_*.txt")))}; shard ids listed {len(dsh)}, distinct {len(set(dsh))}')
dsh_ok = len(dsh) == len(set(dsh)); dsh = set(dsh)
ok1 = dsh_ok and dsh == set(S) and all(NFt[q][1] == nodes[q] for q in range(R + 1))
ok2 = all(NFt[q][M[q]] > 0 and (M[q] + 1 >= len(NFt[q]) or NFt[q][M[q] + 1] == 0) for q in range(R + 1))
ok3 = all(NSt[q][d] <= NFt[q][d] for q in range(R + 1) for d in range(1, len(NSt[q])))
rec(f'B2 WEIGHTED TALLIES (COMPUTER-ASSISTED). dump covers exactly the finished shards: {dsh == set(S)}; NF[r][1] = level size for every r: {ok1}; '
    f'NF[r][d] > 0 exactly up to d = M(r): {ok2}; NS <= NF everywhere: {ok3}')
OUT['B2'] = dict(ok=[ok1, ok2, ok3])
# B3 the relay partition function.  Z_d(x) = sum over starts 0 < y < 8^d with free run >= d of x^(binary weight of y).
# Identity (checked in B4 by a separate tree): the coefficient of x^S is NS[S - 2][d].  The tree knows weights S <= R + 2, so
# P_d(x) = sum_{S <= R+2} NS[S-2][d] x^S is the exact low-weight part of Z_d(x); for 3d <= R + 2 it is all of it (y < 8^d has weight <= 3d).
x = Fr(16, 49); Z = {}; dmax = max(d for d in range(1, 129) if any(NSt[q][d] for q in range(R + 1)))
rec(f'B3 Z_d(16/49) FROM THE DESERT (exact rationals). P_d = weight <= {R + 2} part of Z_d; complete (= Z_d) when 3d <= {R + 2}, i.e. d <= {(R + 2)//3}.')
for d in range(1, dmax + 1):
    P = sum(NSt[q][d] * x**(q + 2) for q in range(R + 1)); lo = min(q + 2 for q in range(R + 1) if NSt[q][d]); Z[d] = dict(P=str(P), Pf=float(P), full=3*d <= R + 2, Smin=lo)
    nl = math.log(float(P)) if P else None
    if d <= 20 or d % 5 == 0 or d >= dmax - 3:
        rec(f'   d = {d:2d}: lightest leaf weight {lo:2d}, P_d(16/49) = {float(P):.6e}' + ('  [= Z_d exactly]' if 3*d <= R + 2 else '  [lower bound for Z_d]') +
            f',  (1/d) log P_d = {nl/d:+.5f}')
eqt = all(Z[d]['Smin'] == tau[d] for d in Z)
rec(f'   the lightest leaf weight of Z_d equals tau_d* (least weight free-running d steps at ANY size) for every d = 1..{dmax}: {eqt}')
OUT['B3'] = Z; OUT['B3eq'] = eqt
open(os.path.join(RAW, 'B3_Zfull.txt'), 'w').write('\n'.join(f'{d} {Z[d]["P"]}' for d in range(1, dmax + 1) if Z[d]['full']) + '\n')
# B4 independent check of the identity: walk the relay tree directly (octal digit by octal digit, exact images) to depth DV and compare every
# coefficient of Z_d(x) with S <= R + 2 against NS.  Children of a depth-k node y with k-step image I: y + t 8^k, image I + t 9^k, kept when it is 3 mod 4.
DV = 21; ok = True; tree = [(0, 0)]; full = {}
for k in range(DV):
    nxt = []
    for y, I in tree:
        for t in range(8):
            J = I + t * 9**k
            if J % 4 == 3: nxt.append((y + t * 8**k, stepy(J)))
    tree = nxt; d = k + 1; cnt = {}
    for y, I in tree: cnt[pop(y)] = cnt.get(pop(y), 0) + 1
    full[d] = cnt
    ok &= all(cnt.get(q + 2, 0) == NSt[q][d] for q in range(R + 1)) and all(S2 >= 2 for S2 in cnt)
    if 3*d <= R + 2: ok &= sum(c * x**S2 for S2, c in cnt.items()) == Fr(Z[d]['P'])
share = {d: float(Fr(Z[d]['P']) / sum(c * x**S2 for S2, c in full[d].items())) for d in range(16, DV + 1)}
rec(f'B4 separate relay-tree walk to depth {DV} ({len(tree):,} leaves at depth {DV}): every coefficient x^S, S <= {R + 2}, equals NS[S - 2][d], and Z_d(16/49) agrees exactly for d <= {(R + 2)//3}: {ok}')
rec('   share of Z_d(16/49) carried by weight <= ' + str(R + 2) + ': ' + ', '.join(f'd={d}: {share[d]:.12f}' for d in share))
OUT['B4'] = dict(DV=DV, ok=ok, share=share)
json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n')
