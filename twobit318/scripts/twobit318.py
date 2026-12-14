"""Build 318 P0: direct census of 2^i + 2^j in C_3 for 0 <= i < j <= JM, parity-class bookkeeping, and the S_3 <= 4 anchor scan.
usage: twobit318.py P0 JM"""
import sys
def tern(x):
    d = []
    while x: d.append(x % 3); x //= 3
    return d
def P0(JM):
    sols = []
    for j in range(1, JM + 1):
        for i in range(j):
            d = tern(2 ** i + 2 ** j)
            if max(d) <= 1:
                ex = [k for k, t in enumerate(d) if t]; o = sum(1 for e in ex if e % 2)
                sols.append((i, j, 2 ** i + 2 ** j, ''.join(map(str, reversed(d))), len(ex), ex, o))
    print(f'2^i + 2^j in C_3, 0 <= i < j <= {JM}: {len(sols)} solutions')
    print('  i  j  value  base3  weight  exponents  o(#odd exponents)')
    for s in sols: print('  ', *s)
    for i, j, v, b, w, ex, o in sols:
        if w % 2: assert i == 0 and ex[0] >= 1, s
        if w == 4: assert (o == 2) == (i >= 3) and (o != 2) == (i in (1, 2)), (i, j, o)
    print('  asserted: odd weight -> i = 0 and smallest exponent >= 1;  weight 4: o != 2 <-> i in {1,2}, o = 2 <-> i >= 3')
    # the o-class lemma, exhaustively mod 8
    import itertools
    for o in range(5):
        s = (3 * o + (4 - o)) % 8
        print(f'  o = {o}: sum of four 3-powers = {3*o + 4 - o} = {s} mod 8 -> v2 = ' + ('>= 3 (i >= 3)' if s == 0 else str((s & -s).bit_length() - 1)))
    # anchors with repeats: S_3 (ternary digit sum) <= 4, 10 <= i < j <= 30
    anc = [(i, j, ''.join(map(str, reversed(tern(2 ** i + 2 ** j))))) for j in range(11, 31) for i in range(10, j) if sum(tern(2 ** i + 2 ** j)) <= 4]
    print('S_3(2^i + 2^j) <= 4 with 10 <= i < j <= 30 (sums of <= 4 powers of 3 WITH repeats):', anc if anc else 'NONE')
    anc2 = [(i, j, sum(tern(2 ** i + 2 ** j))) for j in range(1, 31) for i in range(j) if sum(tern(2 ** i + 2 ** j)) <= 4]
    print('all (i, j) with j <= 30 and S_3 <= 4:', anc2)
if __name__ == '__main__':
    if sys.argv[1] == 'P0': P0(int(sys.argv[2]))
