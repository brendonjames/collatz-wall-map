"""Build 506: anatomy of every state that got through 23041 in stages C and D.
For each state (trit exponents e mod 135 * 2^16, free exponents x mod 480) take the free exponents at face value (x < 480),
form N = E + sum 2^x, and write N in base 3.  If N has ternary digit sum 3 with digits <= 2, the state is the shadow of an
exact integer identity E + sum 2^x = 3^e1 + 3^e2 + 3^e3 in which an exponent repeats (a digit 2) and/or a free bit sits
below 18.  Report how deep the state agrees with that identity: the largest v with e == e_true (mod 135 * 2^v) for some
matching of the three exponents, and the first refiner prime whose 3-clock carries more than 2^v.
usage: python3 -I -B ghosts506.py OUT STAGEFILE [STAGEFILE ...]"""
import sys, re, os, itertools
OUT = sys.argv[1]; L = []
def say(x=''): L.append(x); print(x)
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
def v2(n):
    n = abs(n); return 99 if n == 0 else (n & -n).bit_length() - 1
CENSUS = {111, 739, 741, 811, 813, 819, 2191, 2199, 2215, 2277, 2439, 2457, 6669, 7299, 8749, 8757, 8775, 65691, 66339, 196833, 533637, 4785157}
def kind(d, xs, N):
    rt, rf = max(d) == 2, len(set(xs)) < len(xs)
    if not rt and not rf: return 'GENUINE census solution ' + str(N) + (' (in the census)' if N in CENSUS else ' (NOT in the census!)') + ' seen with its top bits as free bits'
    return 'exact identity with ' + ' and '.join(x for x, f in (('a repeated trit (digit 2)', rt), ('a repeated free bit (2^x + 2^x = 2^(x+1))', rf)) if f)
tot = 0; explained = 0
for sf in sys.argv[2:]:
    for l in open(sf):
        m = re.match(r'\s*(F[\d_]+) STATE e=([\d,]+) modA=(\d+) x=([\d,]+) modX=(\d+)', l)
        if not m: continue
        tot += 1; fixed = list(map(int, m[1][1:].split('_'))); E = 1 + sum(1 << x for x in fixed)
        e = list(map(int, m[2].split(','))); MA = int(m[3]); xs = list(map(int, m[4].split(',')))
        N = E + sum(1 << x for x in xs); d = tern(N)
        tr = [t for t, x in enumerate(d) for _ in range(x)]
        ok = max(d) <= 2 and sum(d) == 3
        best = -1
        if ok:
            for perm in set(itertools.permutations(tr)):
                if all((a - b) % 135 == 0 for a, b in zip(e, perm)):
                    best = max(best, min(min(v2(a - b), 16) for a, b in zip(e, perm)))
        explained += ok and best >= 0
        rf = sf.replace('.txt', f'_{m[1]}_refine.txt'); kill = ''
        if os.path.exists(rf):
            ps = [int(p) for p in re.findall(r'prime (\d+) \(2-clock \d+, 3-clock (?:\d+)', open(rf).read())]
            cl = {int(a): int(b) for a, b in re.findall(r'prime (\d+) \(2-clock \d+, 3-clock (\d+)', open(rf).read())}
            dead_at = re.findall(r'prime (\d+) \(2-clock \d+, 3-clock (\d+);[^)]*\): states 1 -> 0', open(rf).read())
            kill = '; killed by ' + ', '.join(f'{p} (3-clock {c} = 2^{v2(int(c))} * {int(c) >> v2(int(c))})' for p, c in sorted(set(dead_at))) + \
                   '; earlier refiner primes carry 3-clock 2-parts ' + str(sorted(set(v2(c) for p, c in cl.items() if p not in {int(q) for q, _ in dead_at})))
        say(f'{os.path.basename(sf)} {m[1]} e={e} x={xs}: E + ' + ' + '.join(f'2^{x}' for x in xs) + f' = {N} = ' +
            (' + '.join(f'3^{t}' for t in tr) if ok else f'(ternary digits {d[::-1]})') +
            (f'  [{kind(d, xs, N)}; free bits below 18: {sorted(x for x in xs if x < 18)}; state agrees mod 135 * 2^{best}]' if ok else '  [no small identity]') + kill)
say(f'states {tot}; explained as shadows of exact repeated-exponent identities: {explained}')
open(OUT, 'w').write('\n'.join(L) + '\n')
