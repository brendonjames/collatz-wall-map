# Build 320 P0: every arithmetic fact the hand proofs use, checked exactly; plus a brute census of both equations.
from sympy import n_order, isprime
def val(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
out = []
def chk(label, cond): out.append(('OK  ' if cond else 'FAIL') + '  ' + label); assert cond, label
# --- pins
chk('3^c mod 8 is 1 (c even) or 3 (c odd), so v2(1+3^c) = 1 (c even) / 2 (c odd)', all((1 + 3**c) % 4 == (2 if c % 2 == 0 else 0) and (1 + 3**c) % 8 != 0 for c in range(1, 200)))
chk('1 + 3^c is never divisible by 3 (c >= 1)', all((1 + 3**c) % 3 == 1 for c in range(1, 200)))
chk('5^c mod 8 is 1 or 5, so v2(1+5^c) = 1 always', all((1 + 5**c) % 4 == 2 for c in range(0, 200)))
# --- base 3, a >= 3
chk('ord_27(2) = 18 and 2^9 = -1 mod 27', n_order(2, 27) == 18 and pow(2, 9, 27) == 26)
chk('2^9 + 1 = 513 = 27 * 19', 2**9 + 1 == 513 == 27 * 19)
chk('3^9 = -1 mod 19 and ord_19(3) = 18', pow(3, 9, 19) == 18 and n_order(3, 19) == 18)
chk('3^9 + 1 = 19684 = 4 * 7 * 19 * 37', 3**9 + 1 == 19684 == 4 * 7 * 19 * 37)
chk('2^k mod 7 is in {1, 2, 4}, never 6', {pow(2, k, 7) for k in range(30)} == {1, 2, 4})
# --- base 3, a = 2, i = 1  (2^j - 9^c = 7, anchor (4,1))
chk('16 - 9 = 7 (anchor (j, c) = (4, 1)); 8 - 1 = 7 (anchor (3, 0))', 16 - 9 == 7 and 8 - 1 == 7)
chk('v3(2^n - 1) = 1 + v3(n) for even n (n < 600)', all(val(2**n - 1, 3) == 1 + val(n, 3) for n in range(2, 600, 2)))
chk('v2(9^x - 1) = 3 + v2(x) (x < 600)', all(val(9**x - 1, 2) == 3 + val(x, 2) for x in range(1, 600)))
chk('2^6 - 1 = 63 = 9 * 7 and ord_7(9) = 3', 2**6 - 1 == 63 and n_order(9, 7) == 3)
chk('9^3 + 1 = 730 = 2 * 5 * 73', 9**3 + 1 == 730 == 2 * 5 * 73)
chk('2^9 = 512 = 7 * 73 + 1, 2^3 = 8 != 1 mod 73, so ord_73(2) = 9', 2**9 == 7 * 73 + 1 and n_order(2, 73) == 9)
# --- base 3, a = 2, i = 2  (2^j - 3^b = 5, anchor (5,3))
chk('32 - 27 = 5 (anchor (j, b) = (5, 3))', 32 - 27 == 5)
chk('v2(3^v - 1) = 2 + v2(v) for even v (v < 600)', all(val(3**v - 1, 2) == 2 + val(v, 2) for v in range(2, 600, 2)))
chk('2^18 - 1 is divisible by 19', (2**18 - 1) % 19 == 0)
chk('3^9 - 1 = 19682 = 2 * 13 * 757, 757 prime', 3**9 - 1 == 19682 == 2 * 13 * 757 and isprime(757))
chk('ord_757(2) = 756 = 4 * 27 * 7; in particular 2^252 != 1 mod 757 (so 27 | ord)', n_order(2, 757) == 756 and pow(2, 252, 757) != 1)
# --- base 5
chk('ord_25(2) = 20 and 2^10 = -1 mod 25', n_order(2, 25) == 20 and pow(2, 10, 25) == 24)
chk('2^10 + 1 = 1025 = 25 * 41', 2**10 + 1 == 1025 == 25 * 41)
chk('5^10 = -1 mod 41, ord_41(5) = 20', pow(5, 10, 41) == 40 and n_order(5, 41) == 20)
chk('5^10 + 1 = 2 * 13 * 41 * 9161', 5**10 + 1 == 2 * 13 * 41 * 9161)
chk('2^6 = -1 mod 13, ord_13(2) = 12', pow(2, 6, 13) == 12 and n_order(2, 13) == 12)
chk('2^30 + 1 = 5^2 * 13 * 41 * 61 * 1321', 2**30 + 1 == 25 * 13 * 41 * 61 * 1321)
chk('ord_61(5) = 30, 5^15 = -1 mod 61 (so 61 | 5^c + 1 forces c odd)', n_order(5, 61) == 30 and pow(5, 15, 61) == 60)
chk('128 - 125 = 3 and 8 - 5 = 3 (anchors of 2^j - 5^b = 3)', 128 - 125 == 3 and 8 - 5 == 3)
# --- census
def census(base, J=2000):
    S = {}
    pw = [base**k for k in range(int(J / 1.58) + 5)]
    for a in range(len(pw)):
        for b in range(a + 1, len(pw)): S[pw[a] + pw[b]] = (a, b)
    return [(i, j) + S[(1 << i) + (1 << j)] for j in range(1, J + 1) for i in range(j) if (1 << i) + (1 << j) in S]
c3 = census(3); c5 = census(5)
chk(f'census 2^i+2^j = 3^a+3^b, j <= 2000: {c3}', c3 == [(1, 3, 0, 2), (2, 3, 1, 2), (2, 5, 2, 3)])
chk(f'census 2^i+2^j = 5^a+5^b, j <= 2000: {c5}', c5 == [(1, 2, 0, 1), (1, 7, 1, 3)])
open('/mnt/project-files/milestone320/raw/P0.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
