# Build 469 E2b: weight the two-generation law by the measured Y mod 8 shares -> two-generation mean of splitting grandchildren per splitter.
# fair coins give 1 per generation (2 per two generations under the critical count, see build469.md); bias pushes it up or down.
# usage: e2b_469.py RAW OUT
import sys, re, ast
sys.dont_write_bytecode = True
raw = open(sys.argv[1]).read().split('\n'); out = []
def say(s): out.append(s); print(s, flush=True)
m = None; tab = {}; res = {}
for line in raw:
    g = re.match(r'm = (\d+) ', line)
    if g: m = int(g.group(1)); tab[m] = {}; res[m] = []; continue
    g = re.match(r'\s+\((\d), (\d)\): (\(.*\))$', line)
    if g: tab[m][(int(g.group(1)), int(g.group(2)))] = ast.literal_eval(g.group(3)); continue
    g = re.match(r'\s+depth (\d+)\.\.\d+, U (even|odd): splitters (\d+); Y mod 8 shares (.*)$', line)
    if g:
        sh = {int(a): float(b) for a, b in (x.split(':') for x in g.group(4).split())}
        res[m].append((int(g.group(1)), g.group(2), int(g.group(3)), sh))
for mm in tab:
    # m^U mod 8 for U even / odd
    mu = {'even': 1, 'odd': mm % 8}
    say(f'm = {mm}: splitting grandchildren per splitter, by Y mod 8 (U even | U odd): ' +
        ', '.join(f'{r}: {sum(s.count("S") for s in tab[mm][(r, mu["even"])])}|{sum(s.count("S") for s in tab[mm][(r, mu["odd"])])}' for r in (0, 2, 4, 6)))
    for (d, up, n, sh) in res[mm]:
        if n < 1000: continue
        g2 = sum(sh[r] * sum(s.count('S') for s in tab[mm][(r, mu[up])]) for r in (0, 2, 4, 6))
        say(f'   depth {d}+, U {up}: weighted two-generation splitting grandchildren {g2:.4f} (fair shares give {sum(0.25 * sum(s.count("S") for s in tab[mm][(r, mu[up])]) for r in (0, 2, 4, 6)):.4f})')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
