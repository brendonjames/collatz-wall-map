"""Build 282 shared tools: digits, borrow chains, carries, the B_{3,2} return map. Exact integers only."""
from fractions import Fraction

def digits(v, b):
    assert v >= 0
    d = []
    while v: d.append(v % b); v //= b
    return d                      # LSB first

def S(v, b): return sum(digits(v, b))

def borrow_chain(v, b):
    """run b*v - v column by column; returns (e digits, borrow list b_0..b_{D+2})"""
    d = digits(v, b); D = len(d) - 1
    dd = lambda j: d[j] if 0 <= j <= D else 0
    bor = [0]; e = []
    for j in range(D + 2):
        x = dd(j - 1) - dd(j) - bor[j]
        nb = 1 if x < 0 else 0
        e.append(x + b * nb); bor.append(nb)
    return e, bor

def B(v, b):
    e, bor = borrow_chain(v, b)
    return sum(bor)

def B_compare(v, b):
    """borrow out of column j  <=>  b*(v mod b^j) < (v mod b^(j+1))"""
    n = len(digits(v, b)) + 2
    return sum(1 for j in range(n) if b * (v % b**j) < v % b**(j + 1))

def B_plateau(v, b):
    """positions 0..D+1 of the padded string 0,d_0..d_D,0 whose plateau was entered from below by a step UP"""
    d = [0] + digits(v, b) + [0]
    cnt = 0; up = False
    for i in range(1, len(d)):
        if d[i] > d[i - 1]: up = True
        elif d[i] < d[i - 1]: up = False
        cnt += up
    return cnt

def B_carries(v, b):
    """digit sum minus total carry mass of the column multiplication (b-1)*v"""
    c = 0; tot = 0
    for dj in digits(v, b) + [0, 0]:
        s = (b - 1) * dj + c; c = s // b; tot += c
    return S(v, b) - tot

def v_p(x, p):
    if x == 0: return 10**9
    c = 0
    while x % p == 0: x //= p; c += 1
    return c

def R32(y):
    """B_{3,2} return map to state 0 (Build 236/281): returns (next, letter)"""
    r = y % 8
    if r % 2 == 0: return y // 2, 'H'
    if r in (1, 5): return (3 * y + 1) // 4, 'S'
    if r == 3: return (9 * y + 5) // 8, 'L'
    return (9 * y + 9) // 8, "L'"

def S2(v): return bin(v).count('1')
