# E1: the slivering dictionary, levels k = 0..6, every count exact.
from itertools import product
def digits_ok(x, b, nd, allowed=(0, 1)):
    for _ in range(nd):
        if x % b not in allowed: return False
        x //= b
    return True
def tree406(b, order_unit, K=6):
    # n mod (order of 2 mod b^(k+1)) with 2^n mod b^(k+1) having its k+1 low base-b digits in {0,1}; plus per-node lift counts
    rows = []
    for k in range(K + 1):
        M = b ** (k + 1); per = order_unit * b ** k
        S = [n for n in range(per) if digits_ok(pow(2, n, M), b, k + 1)]
        lifts = None
        if k > 0:
            prevper = order_unit * b ** (k - 1); prevM = b ** k
            P = [n for n in range(prevper) if digits_ok(pow(2, n, prevM), b, k)]
            lifts = sorted({sum(1 for j in range(b) if (n + j * prevper) in set(S)) for n in P})
        rows.append((k, per, len(S), lifts))
    return rows
def collatz_backward(x0, K=6):
    # level-k exponent words (a_1..a_k), each a_i in 1..6 with 2^a_i x_(i-1) = 1 mod 3, x_i = (2^a_i x_(i-1) - 1)/3;
    # a word is alive if no x_i (i <= k) is a multiple of 3. Count alive words among all admissible words.
    alive = [(x0,)]; rows = [(0, 1, 1)]
    for k in range(1, K + 1):
        new = []; adm = 0
        for w in alive:
            x = w[-1]
            for a in range(1, 7):
                if (pow(2, a) * x) % 3 != 1: continue
                adm += 1; y = (2**a * x - 1) // 3
                if y % 3: new.append(w + (y,))
        rows.append((k, adm, len(new))); alive = new
    return rows
def relay_classes(lb, a, letters, K=6):
    # residues r < 2^(lb k) that run k relay steps (letters: list of (residue mod 2^lb, c)); counted by brute force for small k
    rows = []
    for k in range(0, K + 1):
        M = 1 << (lb * k); cnt = 0
        if M > 1 << 22: rows.append((k, M, None)); continue
        for r in range(M):
            y = r; ok = True
            for _ in range(k):
                hit = [c for (res, c) in letters if y % (1 << lb) == res]
                if not hit: ok = False; break
                y = (a * y + hit[0]) >> lb
            if ok: cnt += 1
        rows.append((k, M, cnt))
    return rows
if __name__ == '__main__':
    print('#406 base 3: k, period 2*3^k, surviving exponent classes, lifts surviving per node (of 3)')
    for r in tree406(3, 2): print('  ', r)
    print('#406 base 5 ({0,1} digits): k, period 4*5^k, survivors, lifts surviving per node (of 5)')
    for r in tree406(5, 4): print('  ', r)
    print('backward odd-step preimage words from x = 1: k, admissible words, alive words (no multiple of 3 on the way)')
    for r in collatz_backward(1): print('  ', r)
    print('same from x = 5 and x = 7:', collatz_backward(5)[-1], collatz_backward(7)[-1])
    print('B_{3,2} relay residues mod 8^k running k steps (L: 3 mod 8 -> (9y+5)/8, L\': 7 mod 8 -> (9y+9)/8):')
    for r in relay_classes(3, 9, [(3, 5), (7, 9)], 6): print('  ', r)
    print('B5 relay residues mod 4^k:'); [print('  ', r) for r in relay_classes(2, 5, [(3, 1), (1, 3)], 6)]
    print('critical (3,2) relay residues mod 2^k (u = 1 mod 4 -> (3u-1)/2, 3 mod 4 -> (3u+1)/2):')
    for r in relay_classes(1, 3, [(1, None)], 0): pass
    rows = []
    for k in range(0, 13):
        M = 1 << k; cnt = 0
        for r in range(M):
            y = r; ok = True
            for _ in range(k):
                if y % 2 == 0: ok = False; break
                y = (3 * y - 1) // 2 if y % 4 == 1 else (3 * y + 1) // 2
            if ok: cnt += 1
        rows.append((k, M, cnt))
    for r in rows: print('  ', r)
    print('base-4 control: n in [0, 200) with 2^n mod 4^(k+1) having base-4 digits in {0,1}, for k = 0..6:',
          [sum(1 for n in range(200) if digits_ok(pow(2, n, 4**(k+1)), 4, k + 1)) for k in range(7)], '(every even n always qualifies: 2^(2m) = 4^m)')
