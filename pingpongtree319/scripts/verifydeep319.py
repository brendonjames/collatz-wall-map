# Rebuild seed X = sum b_m 8^m from a 'deep w ... digits' line, run the exact B_{3,2} relay
#   L : y = 3 mod 8 -> (9y+5)/8   (ghost -5: y+5 -> 9(y+5)/8)
#   l : y = 7 mod 8 -> (9y+9)/8   (ghost -9: y+9 -> 9(y+9)/8)
# and decompose it into ping-pong runs: at the start of a run, g = y+5 (L) or y+9 (l), v = v2(g), u = g / 2^v,
# run length = floor(v/3); a handoff into the other letter needs v = 2 mod 3 and u = 7 (L) / 1 (l) mod 8.
import sys, itertools
def v2(n):
    return (n & -n).bit_length() - 1
def relay(X):
    y = X; L = []; ys = [y]
    while y % 8 in (3, 7):
        L.append('L' if y % 8 == 3 else 'l'); y = (9*y + (5 if y % 8 == 3 else 9)) // 8; ys.append(y)
    return L, ys
def runs(X):
    L, ys = relay(X); out = []; i = 0
    for k, g in itertools.groupby(L):
        n = len(list(g)); y = ys[i]; G = y + (5 if k == 'L' else 9); v = v2(G); u = G >> v
        out.append((k, n, v, u % 8, G.bit_length() - v)); i += n
    return L, ys, out
def report(tag, d):
    X = sum(b * 8**i for i, b in enumerate(d)); L, ys, R = runs(X)
    h = sum(1 for a, b in zip(L, L[1:]) if a != b)
    print(f'{tag}: digits {len(d)}  X bits {X.bit_length()}  weight {bin(X).count("1")}  run {len(L)}  handoffs {h}  runs {len(R)}  exit y mod 8 = {ys[-1] % 8}')
    print('  X =', X)
    print('  letters', ''.join(L))
    ok = all((n == v // 3) for k, n, v, u, b in R)
    lawv = all(v % 3 == 2 for k, n, v, u, b in R[:-1])            # every run that hands off ends with remainder 2
    lawu = all(u == (7 if k == 'L' else 1) for k, n, v, u, b in R[:-2])  # a run whose successor also hands off has u = 7 (L) / 1 (l) mod 8
    print('  run length = floor(v/3) on every run:', ok, ' | v = 2 mod 3 on every handing-off run:', lawv, ' | u = 7 (L) / 1 (l) mod 8 on every run whose successor also hands off:', lawu)
    print('  run lengths', [n for k, n, v, u, b in R])
    print('  v values   ', [v for k, n, v, u, b in R])
    print('  u mod 8    ', [u for k, n, v, u, b in R])
    print('  cofactor bits', [b for k, n, v, u, b in R])
    from collections import Counter
    print('  run-length histogram', sorted(Counter(n for k, n, v, u, b in R).items()))
    print('  y bit length start/end', ys[0].bit_length(), ys[-1].bit_length())
    return X
if __name__ == '__main__':
    for path in sys.argv[1:]:
        for line in open(path):
            if line.startswith('deep w'):
                report(path.split('/')[-1], list(map(int, line.split()[4:])))
