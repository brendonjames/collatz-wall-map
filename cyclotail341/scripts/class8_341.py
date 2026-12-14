"""Build 341 E2: inside 2^8's depth-13 class (n = 8 mod 2*3^12), the bound per sub-class n mod ord72."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__)); from lib341 import *
L = 72; M = 3**L - 1; o, _ = ord2(factor_3L(L)); g = 2 * 3**12; C = o // g
for c in (8, 2):
    K = pow(2, c, 3**13); wk = S3(K); X = pow(2, c + o, M); st = pow(2, g, M); vals = []
    for t in range(C):
        Y = (X - K) % M; vals.append((wk + (0 if Y == 0 else S3fast(Y, L)), (c + o + g * t) % o)); X = X * st % M
    vals.sort(); h = {}
    for v, _ in vals: h[v] = h.get(v, 0) + 1
    print(f'class c = {c}: K = {tern(K,13)} wt {wk}; smallest bounds {vals[:5]}; histogram low end {dict(sorted(h.items())[:6])}')
