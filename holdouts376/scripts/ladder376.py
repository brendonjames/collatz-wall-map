#!/usr/bin/env python3
"""Record ladder per octave of fresh cells [9k+4, 9k+5] vs the extreme-value law
P(max T <= t) = exp(-N*C/t)  (tail P(T>t) ~ C/t per cell).
Median of the max = N*C/ln2.  Reads sweep files given on the command line.
A later line for the same xi overrides an earlier one (pass-2 files).
Cells reported ALIVE at a cap give a LOWER bound on T (flagged with '>=').
Extra overrides: xi=T or xi=>=T via --set."""
import sys, math, re
cells = {}
args = sys.argv[1:]
sets = []
if '--set' in args:
    i = args.index('--set'); sets = args[i+1:]; args = args[:i]
for fn in args:
    for line in open(fn):
        tk = line.split()
        if len(tk) < 3 or tk[0].startswith('#'): continue
        if 'EXTINCT' in tk:
            j = tk.index('EXTINCT'); cells[int(tk[1])] = (int(tk[j+1]), True)
        elif 'ALIVE' in tk:
            j = tk.index('ALIVE'); cells[int(tk[1])] = (int(tk[j+1]), False)
for s in sets:
    a, b = s.split('=', 1)
    cells[int(a)] = (int(b.lstrip('>=')), not b.startswith('>='))
print("# octave (2^j,2^(j+1)]: N cells seen / expected, max T (cell), alive-at-cap, "
      "median prediction for C=34, percentile of observed max, implied C = max*ln2/N")
for j in range(3, 21):
    lo, hi = 2**j, 2**(j+1)
    xs = [x for x in cells if lo < x <= hi]
    if not xs: continue
    exp_n = len([x for x in range(lo+1, hi+1) if x % 9 == 4])
    N = len(xs)
    best = max(xs, key=lambda x: cells[x][0])
    T, exact = cells[best]
    alive = sum(1 for x in xs if not cells[x][1])
    med = 34*N/math.log(2)
    pct = math.exp(-N*34/T)
    Cimp = T*math.log(2)/N
    top = sorted(xs, key=lambda x: -cells[x][0])[:3]
    tops = ' '.join(f"{x}:{'' if cells[x][1] else '>='}{cells[x][0]}" for x in top)
    print(f"j={j:2d} N={N:6d}/{exp_n:6d} max={'' if exact else '>='}{T:>9d} at {best:>8d} "
          f"alive={alive:3d} med34={med:11.0f} pct={pct*100:6.1f}% Cimp={Cimp:7.2f}  top3 {tops}")

# exceedance table: empirical C(t) = t * #{T > t} / N, per octave and pooled j>=10
print("\n# exceedance: C(t) = t * #{T>t} / N  (cells alive at cap count as exceeding t only if cap >= t)")
ts = [1000, 3000, 10000, 30000, 100000, 200000, 400000, 1000000, 2000000]
print("j    N      " + ''.join(f"{t:>10d}" for t in ts))
pool = {t: 0 for t in ts}; pN = 0
for j in range(8, 21):
    lo, hi = 2**j, 2**(j+1)
    xs = [x for x in cells if lo < x <= hi]
    if not xs: continue
    row = []
    for t in ts:
        c = sum(1 for x in xs if cells[x][0] > t)
        row.append(t*c/len(xs))
        if j >= 10: pool[t] += c
    if j >= 10: pN += len(xs)
    print(f"{j:2d} {len(xs):6d}   " + ''.join(f"{v:10.2f}" for v in row))
print(f"pool j>=10 N={pN}: " + ''.join(f"{t*pool[t]/pN:10.2f}" for t in ts)
      + "   counts " + ' '.join(str(pool[t]) for t in ts))

# running records in xi order, with the extreme-value reading: the max over the first N cells has median 34 N / ln 2,
# and the percentile of a record value R at N cells is exp(-34 N / R).  After a record R at N0 cells, the number of
# further cells until it is beaten is geometric with mean ~ R/34; median wait = ln2 * R / 34 cells.
print("\n# running records (fresh cells in xi order)")
best = -1
for x in sorted(cells):
    T, ex = cells[x]
    if T > best:
        N = sum(1 for y in cells if y <= x)
        best = T
        print(f"record xi={x:>8d} T={'' if ex else '>='}{T:>9d}  N={N:6d}  med34(N)={34*N/math.log(2):10.0f}  "
              f"pct={math.exp(-34*N/T)*100:5.1f}%  median wait to beat = {math.log(2)*T/34:9.0f} cells "
              f"(xi ~ {x + 9*math.log(2)*T/34:10.0f})")
