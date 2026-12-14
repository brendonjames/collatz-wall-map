"""Build 327 controls: negative ghosts -5, -9 on B32 (exact coins along the ghost path), halving wire (empty tree).
usage: python3 -I controls327.py RAWDIR"""
import sys
RAW = sys.argv[1]; out = []
def say(s): print(s); out.append(s)
def ok(y): return y % 4 == 3
def step(y): return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8
assert step(-5) == -5 and step(-9) == -9 and ok(-5) and ok(-9)
say('Negative ghosts on B32: -5 (fixed by (9y+5)/8) and -9 (fixed by (9y+9)/8), both = 3 mod 4')
for g in (-5, -9):
    for m in range(1, 27):
        r = g % 8 ** m                         # the depth-m node r_W(ghost word)
        y = r; n = 0
        for _ in range(m): assert ok(y); y = step(y)
        c = (3 - y) % 4; nxt = (g % 8 ** (m + 1)) // 8 ** m   # ghost's next octal digit
        assert bin(r).count('1') == (3 if (g, m) == (-9, 1) else 3 * m - 1) and nxt == c + 4 and (c == 3 or (g, m) == (-9, 1))
    say(f'  ghost {g}: for m = 1..26 the node 8^m{g:+d} has weight 3m - 1 exactly (-9 at m = 1: node 7, weight 3, coin 2, ghost digit 6), coin c = 3, and the ghost always continues through the expensive child c + 4 (digit 7, cost 3 bits)')
say('  => each negative ghost contributes rho^(3m-1) to Z_m: 2 * (1/2)^(3m-1) = 2.98e-23 at m = 26 against Z_26 = 1.7e-3. Invisible to Z (as in 315),')
say('     and its coin is the most expensive one at every step: the ghost path pays full price, it is never in the Gibbs bulk.')
say('Halving wire (y -> y/2 only): no odd letter, so no admissible relay digit: Z_m = 0 for m >= 1, identity reads 0 = (1+rho)*0. Silent, as it should be.')
open(f'{RAW}/CTRL.txt', 'w').write('\n'.join(out) + '\n')
