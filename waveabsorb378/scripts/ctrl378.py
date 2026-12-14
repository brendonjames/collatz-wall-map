#!/usr/bin/env python3
"""Build 378 controls: top-monomial parity N_t mod 2 (t = 1..16) and wave death (x < 2^16, y = x + 1, merge within 64 steps)
for the 4/2 ring, floor and ceiling halving wires, the 3/2+ ring, 3x+1, 5x+1, 7x+1, 9x+1."""
import sys
maps = {
    '4/2 (x -> 2x)':        lambda x: 2 * x,
    'floor wire x//2':      lambda x: x >> 1,
    'ceiling wire (x+1)//2': lambda x: (x + 1) >> 1,
    '3/2+ ceil(3x/2)':      lambda x: (3 * x + 1) >> 1,
    '3x+1':                 lambda x: (3 * x + 1) >> 1 if x & 1 else x >> 1,
    '5x+1':                 lambda x: (5 * x + 1) >> 1 if x & 1 else x >> 1,
    '7x+1':                 lambda x: (7 * x + 1) >> 1 if x & 1 else x >> 1,
    '9x+1':                 lambda x: (9 * x + 1) >> 1 if x & 1 else x >> 1,
}
out = open(sys.argv[1], 'w')
for name, S in maps.items():
    par = []
    for t in range(1, 17):
        cnt = 0
        for x in range(1 << t):
            z = x
            for _ in range(t): z = S(z)
            cnt += z & 1
        par.append(cnt & 1)
    dead = 0
    for x in range(1 << 16):
        a, b = x, x + 1
        for s in range(64):
            a, b = S(a), S(b)
            if a == b: dead += 1; break
    print('%-22s N_t mod 2 (t=1..16): %s   waves dead within 64 steps: %d / 65536 = %.4f' %
          (name, ''.join(map(str, par)), dead, dead / 65536), file=out, flush=True)
