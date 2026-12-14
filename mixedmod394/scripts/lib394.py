#!/usr/bin/env python3
"""lib394.py -- shared helpers for Build 394 (exact integers only)."""
import sys
sys.dont_write_bytecode = True

def trits(x, L=None):
    d = []
    while x: d.append(x % 3); x //= 3
    if L is not None: d += [0] * (L - len(d))
    return d

def S3(x): return sum(trits(x))

def in_C3(x): return all(t < 2 for t in trits(x))

def v2(x):
    v = 0
    while x % 2 == 0: x //= 2; v += 1
    return v

def rep(x, M):
    """representative of x mod M in [1, M]"""
    r = x % M
    return M if r == 0 else r

def lift_N(X, L):
    """the brief's N(X): digits 1 kept at i, digit 2 split as 3^i + 3^(i+L)"""
    d = trits(X, L); N = 0
    for i, t in enumerate(d):
        if t >= 1: N += 3 ** i
        if t == 2: N += 3 ** (i + L)
    return N

def shadow(c, L):
    """residue of 2^n mod 3^L - 1 for n >= v, n = c mod ord_odd(2): CRT(0 mod 2^v, 2^c mod N_odd)"""
    M = 3 ** L - 1; v = v2(M); No = M >> v
    # X = 2^c mod No, X = 0 mod 2^v
    a = pow(2, c, No); k = ((-a) * pow(No, -1, 2 ** v)) % (2 ** v)
    X = a + No * k
    assert X % (2 ** v) == 0 and X % No == a
    return X % M
