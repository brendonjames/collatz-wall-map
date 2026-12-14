"""Build 405 P0.2: unit test of the cold big-number routines against Python (50,000 random numbers up to 3^100 for the digit sum,
the same count of Montgomery products modulo odd parts of 3^L - 1, L in {40..120})."""
import random, subprocess, sys
random.seed(405)
def s3(x):
    s = 0
    while x: x, r = divmod(x, 3); s += r
    return s
lines = []
Ls = [40, 45, 48, 54, 60, 66, 72, 78, 84, 90, 96, 108, 120]
for i in range(50000):
    a = random.randrange(3**random.randint(1, 100)) if i % 5 else random.choice([3**100 - 1, 3**96 - 1, 3**78 - 1, 2**191 - 1, 3**40, 3**40 - 1, 1, 0]) if i < 40 else random.randrange(3**100)
    L = random.choice(Ls); M = 3**L - 1
    while M % 2 == 0: M //= 2
    a2 = a % M; b = random.randrange(M); p = a2 * b * pow(2**192, -1, M) % M
    lines.append(f'{a} {s3(a)} {b} {M} {p}' if a < 2**192 else '')
    if a >= M: lines[-1] = f'{a} {s3(a)} {b} {M} {a * b * pow(2**192, -1, M) % M}'
txt = '\n'.join(l for l in lines if l)
r = subprocess.run(['/tmp/x/s3test405'], input=txt, capture_output=True, text=True)
print(r.stdout.strip())
