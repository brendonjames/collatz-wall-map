#!/usr/bin/env python3
"""Build 307 E1.3: time-lockstep. Reads per-step 'V t=.. W=..' lines (W = W_(t-1) to 10 digits) from agevar307 and
measures how much of the 50-step swing variance comes from correlation of Delta_t ACROSS steps."""
import sys, re, math
for fn in sys.argv[1:]:
    W = [float(re.search(r' W=(\S+)', l).group(1)) for l in open(fn)]
    D = [W[i] - W[i + 1] for i in range(len(W) - 1)]          # Delta_t
    S2 = sum(d * d for d in D)
    out = [fn.split('/')[-1]]
    for L in (1, 5, 10, 50, 200, 1000):
        B = [sum(D[i:i + L]) for i in range(0, len(D) - L + 1, L)]
        n = len(B) * L
        out.append(f'L={L}: R={sum(b * b for b in B) / sum(d * d for d in D[:n]):.3f}')
    # Build 289 statistic: std of (W_{t+50} - W_t)/sqrt(W_t)
    z = [(W[t + 50] - W[t]) / math.sqrt(W[t]) for t in range(0, len(W) - 50, 50) if W[t] > 0]
    sd = math.sqrt(sum(x * x for x in z) / len(z))
    ac = [sum(D[i] * D[i + k] for i in range(len(D) - k)) / S2 for k in (1, 2, 3, 8, 9, 10)]
    out.append(f'std50={sd:.3f}  lag-corr(1,2,3,8,9,10)=' + ','.join(f'{a:+.3f}' for a in ac))
    print('  ' + '  '.join(out))
