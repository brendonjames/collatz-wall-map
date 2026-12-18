# Build 519 E2: slope fits of log2 m_K / K over K = 20..54 for the five (+,+) shift classes, plus exact replays of every rung.
import os, math, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
CL = [((21, 1), -20), ((13, 1), -12), ((5, 1), -4), ((5, 9), +4), ((5, 17), +12)]
out = ['Build 519 E2: exact ladders m_K (least positive start free-running >= K steps) on the five (+,+) shift-class representatives', '']
res = {}
for (e3, e7), gap in CL:
    R = {}
    for ln in open(os.path.join(RAW, f'E1_ladder_{e3}_{e7}.txt')):
        if ln.startswith('K '): p = ln.split(); R[int(p[1])] = (int(p[3]), int(p[17]))
    # replay: m_K free-runs >= K, and nothing below it does (spot: the previous rung's m is <= m_K)
    ok = True
    for K, (m, fr) in R.items():
        y = m; k = 0
        while k < K + 200 and y % 4 == 3: y = (9*y + (e7 if y % 8 == 7 else e3)) // 8; k += 1
        ok &= (k >= K and k == fr)
    mono = all(R[K][0] <= R[K + 1][0] for K in R if K + 1 in R)
    Ks = [K for K in sorted(R) if 20 <= K <= 54]
    slope_fit = np.polyfit(Ks, [math.log2(R[K][0]) for K in Ks], 1)[0] if len(Ks) > 5 else float('nan')
    ratio = [math.log2(R[K][0]) / K for K in Ks]
    res[f'{e3},{e7}'] = dict(gap=gap, Kmax=max(R), replay=ok, mono=mono, slope=float(slope_fit), mean_ratio=float(np.mean(ratio)) if ratio else None,
                             minr=min(ratio) if ratio else None, maxr=max(ratio) if ratio else None, m54=R.get(54, (None,))[0])
    out.append(f'({e3:+d}, {e7:+d})  gap e7 - e3 = {gap:+d}:  rungs K = 1..{max(R)};  replay ok {ok};  monotone {mono};  fitted slope d log2 m_K / dK over K = 20..{max(Ks) if Ks else "-"} = {slope_fit:.4f};  '
               f'log2 m_K / K in [{min(ratio):.3f}, {max(ratio):.3f}], mean {np.mean(ratio):.4f}')
allr = [v['slope'] for v in res.values()]
out.append(f'\nall five classes: fitted slopes {", ".join(f"{s:.3f}" for s in allr)};  spread {max(allr) - min(allr):.3f}')
open(os.path.join(RAW, 'E2.txt'), 'w').write('\n'.join(out) + '\n'); json.dump(res, open(os.path.join(RAW, 'E2.json'), 'w'), indent=1); print('\n'.join(out))
