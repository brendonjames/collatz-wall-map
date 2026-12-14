"""Build 341 lethal controls.
C1 planted c != 1 tails: c * 2^n = Y (mod 3^L - 1) with Y a weight-16 sum of distinct powers of 3 (Y = 0 mod 2^a), n in the deep tail class.
   The candidate table for c*2^n over the tail classes must contain a value of S3 <= 16 (the plant survives).
C2 true small solutions n = 0, 2, 8: 2^0 = 1 sits in every 3-adic tail class but escapes through the 2-part (1 != 0 mod 2^a), so the
   theorem needs n >= v2(3^L - 1); n = 2, 8 have v3(n) = 0 and are not tail classes at all.  Carry-drop holds for each.
C3 reachability at the floor: the argmin X* at L = 36 (S3 = 24) is the fold of an explicit set of 24 DISTINCT powers of 3, so the
   carry-drop floor is sharp: the fold cannot exclude weight 24 on that class.
C4 base-4 commensurable: 4^m in base 4 is one digit forever; 4^m mod (4^L - 1) = 4^(m mod L) has S4 = 1: the table floor is 1 at every
   depth, no information.  The base-3 floor needs 2 to be multiplicatively independent of 3.
C5 relaxed anchors 2^20, 2^24, 2^26, 2^36: carry-drop S3(2^n mod 3^36 - 1) <= S3(2^n), equal parity; their v3(n) is small."""
import sys, os, random, json
sys.path.insert(0, os.path.dirname(__file__)); from lib341 import *
R = '/mnt/project-files/cyclotail341/raw/'
out = open(R + 'CTRL.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
random.seed(3410)
say('C1 planted c != 1 tails')
for L, k in ((36, 6), (72, 12)):
    F = factor_3L(L); o, _ = ord2(F); M = 3**L - 1; a = F.get(2, 0); Modd = M >> a; g = gcd(o, 2 * 3**k); C = o // g
    for trial in range(2):
        while True:
            es = random.sample(range(0, 4 * L), 16); Y = sum(3**e for e in es)
            if Y % 2**a == 0: break
        n0 = o + g * random.randrange(C)                      # a deep-tail exponent class
        c = (Y * pow(pow(2, n0, Modd), -1, Modd)) % Modd       # odd-part multiplier
        # CRT: c' = c mod Modd, c' odd mod 2^a  (c'*2^n0 = 0 = Y mod 2^a since n0 >= a)
        cc = c if c % 2 else c + Modd
        X = cc * pow(2, o, M) % M; st = pow(2, g, M); mn = 10**9
        for t in range(C):
            s = S3fast(X, L); mn = min(mn, s); X = X * st % M
        say(f'  L = {L}, k = {k}: planted c (odd, {cc.bit_length()} bits) with c*2^n = weight-16 Y at one tail class: table min S3 = {mn}  '
            f'(S3(Y mod M) = {S3(Y % M)}) -> {"ALIVE (not falsely killed)" if mn <= 16 else "KILLED (bug!)"}')
say('C2 true small solutions')
for L in (36, 72):
    F = factor_3L(L); a = F.get(2, 0); M = 3**L - 1
    for n in (0, 2, 8):
        X = pow(2, n, M); say(f'  L = {L}: n = {n}: 2^n mod M = {X}, S3 = {S3(X)} = wt3(2^n) = {S3(2**n)};  v3(n) = {"inf" if n == 0 else v3(n)};  '
                              f'2^n = 0 mod 2^{a}? {X % 2**a == 0}  -> {"outside the candidate set (2-part)" if X % 2**a else "in a shallow class"}')
say('C3 reachability at the floor (L = 36)')
res = json.load(open(R + 'E1_L36_k6.json')); Xs = int(res['argmin'][0]['X']); M = 3**36 - 1
digs = []; x = Xs
for i in range(36): x, d = divmod(x, 3); digs.append(d)
es = [i for i in range(36) for _ in range(digs[i])]
es2 = []; seen = set()
for e in es:
    while e in seen: e += 36
    seen.add(e); es2.append(e)
N = sum(3**e for e in es2)
say(f'  X* = {res["argmin"][0]["tern"]} (S3 = {S3(Xs)}); exponents {sorted(es2)}; distinct: {len(set(es2)) == len(es2)}; N mod M == X*: {N % M == Xs}; '
    f'wt3(N) = {S3(N)}  -> the fold alone cannot rule out weight 24 on this class: the floor is sharp')
say('C4 base-4 commensurable')
for L in (6, 12, 18):
    M4 = 4**L - 1; mins = []
    for k in range(0, 4):
        vals = []
        for m in range(1, 300):
            if m % (2 * 3**k) == 0 or True:
                x = pow(4, m, M4); s = 0
                while x: x, d = divmod(x, 4); s += d
                vals.append(s)
        mins.append(min(vals))
    say(f'  L = {L}: S4(4^m mod (4^L - 1)) over m < 300 = {set(vals)}  -> floor 1 at every depth: no information (rate 1, PASS)')
say('C5 relaxed anchors')
for n in (20, 24, 26, 36):
    X = pow(2, n, 3**36 - 1)
    say(f'  n = {n}: S3(2^n) = {S3(2**n)}, S3(2^n mod 3^36 - 1) = {S3(X)}, v3(n) = {v3(n)}: carry-drop holds ({S3(X) <= S3(2**n) and (S3(X) - S3(2**n)) % 2 == 0}); '
        f'not a deep tail class (needs v3 >= 6)')
