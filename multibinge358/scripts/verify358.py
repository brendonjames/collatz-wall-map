#!/usr/bin/env python3
"""Re-run every reported cone record witness on the real B_{3,2} (or B_5) integer map.
For each word W (letters H S L l on B32; H L l on B5): rebuild the least residue r_W by the block rule, check S2(r_W) = claimed weight,
then run the TRUE map on X = r_W and on X' = r_W + 2^max(Kb, 40) (>= 2^32, weight + 1): the letter sequence must equal W, every
prefix must satisfy P^U >= 2^Kb (pure cone) and y_t >= X at every step (stay-above, checked directly on the integers).
usage: verify358.py B32|B5 file-with-LW/BWW-lines [weights...]"""
import sys
mac, fn = sys.argv[1], sys.argv[2]; want = set(int(x) for x in sys.argv[3:])
if mac == 'B32':
    LET = {'H': (1, 0, 1, 0, 0), 'S': (2, 1, 3, 1, 1), 'L': (3, 3, 9, 5, 2), 'l': (3, 7, 9, 9, 2)}; P = 3
    def step(y):
        if y % 2 == 0: return 'H', y // 2
        if y % 4 == 1: return 'S', (3 * y + 1) // 4
        if y % 8 == 3: return 'L', (9 * y + 5) // 8
        return 'l', (9 * y + 9) // 8
else:
    LET = {'H': (1, 0, 1, 0, 0), 'L': (2, 3, 5, 1, 1), 'l': (2, 1, 5, 3, 1)}; P = 5
    def step(y):
        if y % 2 == 0: return 'H', y // 2
        if y % 4 == 3: return 'L', (5 * y + 1) // 4
        return 'l', (5 * y + 3) // 4
def S2(n): return bin(n).count('1')
def rebuild(word):
    r = 0; Kb = 0; z = 0; U = 0
    for c in word:
        k, e, m, cc, dU = LET[c]; mod = 1 << k
        b = next(b for b in range(mod) if (z + P ** U * b) % mod == e)
        r += b << Kb; t = z + P ** U * b; z = (m * t + cc) // mod; Kb += k; U += dU
    return r, Kb
def run(X, word):
    y = X; U = 0; Kb = 0; okc = oka = True
    for c in word:
        c2, y = step(y)
        if c2 != c: return False, False, False
        U += LET[c][4]; Kb += LET[c][0]
        okc &= P ** U >= 2 ** Kb; oka &= y >= X
    return True, okc, oka
allok = True
for line in open(fn):
    p = line.split()
    if not p or p[0] not in ('LW', 'BWW'): continue
    w = int(p[1]); m = int(p[3]); word = p[4] if len(p) > 4 else ''
    if want and w not in want: continue
    if m > 10 ** 6 or not word: continue
    r, Kb = rebuild(word)
    nl = sum(c in 'Ll' for c in word); runs = [len(x) for x in ''.join(c if c in 'Ll' else ' ' for c in word).split()]
    a = run(r, word); X2 = r + (1 << max(Kb, 40)); b = run(X2, word)
    ok = S2(r) == w and all(a) and all(b)
    allok &= ok
    print(f"{p[0]:>3} w={w:>2} depth {m:>3} long {nl:>3} binges {len(runs):>2} r_W bits {r.bit_length():>3} weight {S2(r):>2} | real letters={a[0]} cone={a[1]} y_t>=X={a[2]} | X'=r+2^{max(Kb,40)} (weight {S2(X2)}): letters={b[0]} cone={b[1]} stay-above={b[2]}  {'OK' if ok else 'FAIL'}")
    print(f"      word {word}")
    print(f"      binge lengths {runs}")
print("ALL OK" if allok else "SOME FAILED")
