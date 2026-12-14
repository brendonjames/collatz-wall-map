#!/usr/bin/env python3
"""xi of the last survivors from a LASTW line: x = p^s q^(BLK-s) H + M/2^(S age); xi = q * x * (q/p)^k where k is the
number of map applications; k is fixed by requiring xi to land in the starting cell [A, A+1] (exactly one of
k = t, t+1 does, since p/q > 1 moves it out otherwise)."""
import sys, re
sys.set_int_max_str_digits(0)
def run(fn, p, S, A, D=60):
    q = 1 << S; out = []
    for l in open(fn):
        if not l.startswith('LASTW'): continue
        m = re.match(r'LASTW t=(\d+) s=(\d+) H=([0-9a-f]+) L=([0-9a-f]+) (\d+) R=([0-9a-f]+) (\d+)', l)
        t, s, H, ML, aL, MR, aR = int(m[1]), int(m[2]), int(m[3], 16), int(m[4], 16), int(m[5]), int(m[6], 16), int(m[7])
        BLK = int(re.search(r'WINDOW BLK (\d+)', open(fn).read())[1])
        for k in (t, t + 1):
            res = []
            for M, a in ((ML, aL), (MR, aR)):
                num = (p ** s * q ** (BLK - s) * H << (S * a)) + M; e = S * a     # x = num/2^e
                v = (num * q * q ** k * 10 ** D) // (p ** k << e)
                res.append(v)
            if all(A * 10 ** D <= v <= (A + 1) * 10 ** D for v in res):
                f = lambda v: "%s.%s" % (str(v)[:-D], str(v)[-D:])
                out.append("t=%d  xi_L=%s  xi_R=%s" % (t, f(res[0]), f(res[1])))
    return out
if __name__ == "__main__":
    for o in run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])): print(o)
