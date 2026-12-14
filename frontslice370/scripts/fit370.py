"""Build 370 E1: front-lag fits on the extended s_min lines.  Model A: s_min - c_step m = a ln m + b (2 params).  Model B: s_min = a m + b (2 params).
Model C: s_min - c_step m = (3/2)/ln(1/rho_f) ln m + b (1 param, the no-coupling log lag)."""
import sys, math, json
import numpy as np
CS = {'B32': (0.521856994228, 0.210583890039), 'B5': (0.220055728877, 0.123630684649)}
def load(paths):
    s = {}
    for p in paths:
        for line in open(p):
            if line.startswith('smin'): f = line.split(); s[int(f[1])] = int(f[2])
    return s
def fits(mach, s, lo, hi):
    c, rf = CS[mach]; ms = np.array([m for m in sorted(s) if lo <= m <= hi]); y = np.array([s[m] for m in ms], float)
    out = {}
    A = np.vstack([np.log(ms), np.ones_like(ms, float)]).T; ca, *_ = np.linalg.lstsq(A, y - c * ms, rcond=None); ra = y - c * ms - A @ ca
    B = np.vstack([ms, np.ones_like(ms, float)]).T; cb, *_ = np.linalg.lstsq(B, y, rcond=None); rb = y - B @ cb
    k = 1.5 / math.log(1 / rf); bc = np.mean(y - c * ms - k * np.log(ms)); rc = y - c * ms - k * np.log(ms) - bc
    out['A'] = dict(a=ca[0], b=ca[1], rss=float(ra @ ra), maxres=float(abs(ra).max()))
    out['B'] = dict(a=cb[0], b=cb[1], rss=float(rb @ rb), maxres=float(abs(rb).max()))
    out['C'] = dict(a=k, b=bc, rss=float(rc @ rc), maxres=float(abs(rc).max()))
    return out
if __name__ == '__main__':
    mach = sys.argv[1]; lo = int(sys.argv[2]); s = load(sys.argv[3:]); hi = max(s)
    print(f'{mach}: s_min known for m = 1..{hi}; tail: ' + ' '.join(f'{m}:{s[m]}' for m in sorted(s) if m > hi - 25))
    for (l, h) in ((lo, hi), (30, hi), (50, hi)):
        r = fits(mach, s, l, h)
        print(f'  m = {l}..{h}:  A  coin slope + {r["A"]["a"]:.3f} ln m + {r["A"]["b"]:.2f}  RSS {r["A"]["rss"]:.1f} max {r["A"]["maxres"]:.2f}'
              f' |  B  {r["B"]["a"]:.4f} m + {r["B"]["b"]:.2f}  RSS {r["B"]["rss"]:.1f} max {r["B"]["maxres"]:.2f}'
              f' |  C  coin slope + {r["C"]["a"]:.3f} ln m + {r["C"]["b"]:.2f}  RSS {r["C"]["rss"]:.1f} max {r["C"]["maxres"]:.2f}')
