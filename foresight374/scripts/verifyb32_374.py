"""verifyb32_374.py: exact certificate for B_{3,2} beam champions: popcount = K; every return t <= L keeps 3^U_t >= 2^Kb_t
(tested with exact integer powers) and R^t(x) >= x; return L+1 leaves the cone; report the true first return below x and x >= 2^32."""
import sys, ast
def R(y):
    if y & 1 == 0: return y >> 1, 1, 0
    if y & 3 == 1: return (3 * y + 1) >> 2, 2, 1
    return ((9 * y + 5) >> 3, 3, 2) if y & 7 == 3 else ((9 * y + 9) >> 3, 3, 2)
allok = True
for l in open(sys.argv[1]):
    if not l.startswith('K '): continue
    p = l.split(); K = int(p[1]); L = int(p[3]); bits = ast.literal_eval(l[l.index('bits') + 5:].strip()); x = sum(1 << b for b in bits)
    ok = bin(x).count('1') == K; y = x; U = Kb = 0
    for t in range(1, L + 1):
        y, sh, dU = R(y); U += dU; Kb += sh
        if not (3 ** U >= 2 ** Kb and y >= x): ok = False; break
    _, sh, dU = R(y); leaves = 3 ** (U + dU) < 2 ** (Kb + sh)
    z = y; t = L
    while z >= x: z = R(z)[0]; t += 1
    allok &= ok and leaves
    print(f'K {K:3d} L {L:4d} prefixes ok {ok} return L+1 leaves cone {leaves} true first return below x: {t} x >= 2^32: {x.bit_length() > 32}')
print('ALL OK' if allok else 'FAILURES')
