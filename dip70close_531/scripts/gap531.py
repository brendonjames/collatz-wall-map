#!/usr/bin/env python3
"""Build 531 P0 companion: the three-gap statement WITH multiplicities, checked in exact integers.
For alpha = P/Q (a deep truncation of a chosen expansion) and N = r q_k + q_(k-1) + s (1 <= r <= a_(k+1), 0 <= s < q_k), the hand proof says:
   the gap leaving i*alpha in direction sigma_k is  delta_k            for 0 <= i < N - q_k            (N - q_k points),
                                                    g = d_(k-1) - (r-1) d_k   for N - q_k <= i < r q_k + q_(k-1)   (q_k - s points),
                                                    g - d_k                    for r q_k + q_(k-1) <= i < N      (s points).
All distances are integers over Q.  Checked: every point's sigma_k-neighbour distance equals the predicted one (point by point, not just the multiset).
Lethal control: swapping the middle and last bands (i.e. predicting g - d_k on the band [N - q_k, r q_k + q_(k-1))) must fail.
usage: gap531.py NMAX OUT.txt"""
import sys, random
sys.dont_write_bytecode = True
NMAX = int(sys.argv[1]); out = []; say = lambda s: (print(s, flush=True), out.append(s))
def convergents(cf):
    p, q = [0, 1], [1, 0]   # p_-2, p_-1 ; q_-2, q_-1
    for a in cf: p.append(a * p[-1] + p[-2]); q.append(a * q[-1] + q[-2])
    return p[2:], q[2:]
random.seed(531)
exps = {'all 1s': [0] + [1] * 40, 'all 2s': [0] + [2] * 30, '1,2 alternating': [0] + [1, 2] * 18, 'log2(3)-1 start': [0, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, 15, 1, 9, 2, 5, 7],
        'spike 292': [0, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1, 1, 2, 2, 2, 2]}
for t in range(6): exps[f'random {t}'] = [0] + [random.randint(1, 9) for _ in range(22)]
tot = bad = ctrl_hit = ctrl_tot = 0
for name, cf in exps.items():
    p, q = convergents(cf); P, Q = p[-1], q[-1]
    dl = [abs(q[i] * P - p[i] * Q) for i in range(len(q))]          # delta_i * Q (exact integers)
    sig = [1 if (q[i] * P - p[i] * Q) > 0 else -1 for i in range(len(q))]
    cases = 0
    for k in range(1, len(q) - 3):
        a1 = cf[k + 1]
        for r in range(1, a1 + 1):
            if r * q[k] + q[k - 1] > NMAX: break
            for s in range(0, min(q[k], NMAX - r * q[k] - q[k - 1] + 1)):
                N = r * q[k] + q[k - 1] + s
                if N < 3 or N > NMAX or N >= q[-3]: continue
                pts = sorted((i * P % Q, i) for i in range(N)); pos = {i: x for x, i in pts}; xs = [x for x, _ in pts]
                g = dl[k - 1] - (r - 1) * dl[k]
                # neighbour distance in direction sigma_k for every point
                n = len(xs); ok = True
                for idx, (x, i) in enumerate(pts):
                    if sig[k] > 0: d = (xs[(idx + 1) % n] - x) % Q
                    else: d = (x - xs[(idx - 1) % n]) % Q
                    if i < N - q[k]: pred = dl[k]
                    elif i < r * q[k] + q[k - 1]: pred = g
                    else: pred = g - dl[k]
                    if d != pred: ok = False
                    if N - q[k] <= i < r * q[k] + q[k - 1] and s > 0:
                        ctrl_tot += 1; ctrl_hit += (d == g - dl[k])
                tot += 1; cases += 1; bad += (not ok)
    say(f'{name:18s}: {cases} (N, k) cases, Q = {Q}')
say(f'TOTAL {tot} cases (every point checked against its predicted sigma_k-gap): {bad} mismatches')
say(f'lethal control (predict g - delta_k on the middle band): matches on {ctrl_hit} of {ctrl_tot} middle-band points -> {"KILLED" if ctrl_hit == 0 else "NOT KILLED"}')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
