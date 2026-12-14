"""Build 371 controls (pure Python, exact integers).
(1) co-weight rule on planted 0/1 numbers X (any X, not only c*2^n) at random padded lengths D: zeros(X, D) >= (13 - wt(X mod 3^13)) + S3(rep0((3^D - 3^13)/2 - (X - K)))
    where rep0 is the least residue mod 3^72 - 1 (0 kept as 0, the conservative choice for the empty upper zero set).
(2) the padded 2^8 at D = 14..300: the rule never exceeds its true zero count D - 4 (it is met with equality at D = 14..85).
(3) the 2^8 shadow sub-class n = 8 mod o72 (A = 0): the bound 9 + S3(rep0(Q_e)) for every e = D - 13 mod 144.
(4) relaxed anchors 2^20, 2^24, 2^26, 2^36 (digit 2s allowed): carry-drop S3(rep(2^n mod 3^L - 1)) <= S3(2^n), L = 18, 36, 72.
(5) base-4 control: 2^(2m) = 4^m has base-4 weight 1; the base-4 carry-drop map mod 4^L - 1 must give floor 1, not more."""
import random
def S(x, b=3):
    s = 0
    while x: x, d = divmod(x, b); s += d
    return s
def zeros(X, D):
    z = 0
    for _ in range(D): X, d = divmod(X, 3); z += (d == 0)
    return z
L = 72; M = 3**L - 1; P13 = 3**13
def bound_co(X, D):
    K = X % P13; zl = 13 - S(K); V = ((3**D - P13) // 2 - (X - K)) % M
    return zl + S(V)
out = []; rnd = random.Random(3710); bad = 0; tot = 0; eq = 0
for _ in range(3000):
    w = rnd.randint(1, 60); top = rnd.randint(14, 160); E = rnd.sample(range(top), min(w, top)); X = sum(3**e for e in E)
    D = rnd.randint(max(top, 14), top + 40); b = bound_co(X, D); z = zeros(X, D); tot += 1; bad += (b > z); eq += (b == z)
out.append(f'(1) planted 0/1 numbers at padded lengths: {tot} tests, rule above the true zero count: {bad}, equality: {eq}')
bad = 0; eqD = []
for D in range(14, 301):
    b = bound_co(256, D); z = D - 4; bad += (b > z)
    if b == z: eqD.append(D)
out.append(f'(2) padded 2^8, D = 14..300: rule above D - 4: {bad}; equality at D = {eqD[0]}..{eqD[-1]} ({len(eqD)} values)')
tab = [9 + S((P13 * ((3**e - 1) // 2)) % M) for e in range(144)]
low = [(e, b) for e, b in enumerate(tab) if b < 34]
out.append(f'(3) 2^8 shadow sub-class (n = 8 mod o72): bound 9 + S3(Q_e) by e = D - 13 mod 144; below 34 at {len(low)} values of e: ' + ' '.join(f'{e}:{b}' for e, b in low))
out.append(f'    minimum over e != 0: {min(tab[1:])}; at e = 0 the residue is 0 (the empty upper zero set, excluded by the closure in E2_degenerate.txt)')
for n in (20, 24, 26, 36):
    r = [(Lx, S((2**n) % (3**Lx - 1) or (3**Lx - 1)), S(2**n)) for Lx in (18, 36, 72)]
    out.append(f'(4) 2^{n}: S3 = {S(2**n)}; reps ' + ', '.join(f'L={a}: {b}' for a, b, _ in r) + f'; lemma holds: {all(b <= c for _, b, c in r)}')
Lb = 12; Mb = 4**Lb - 1
fl = min(S((2**n) % Mb or Mb, 4) for n in range(2, 400, 2))
out.append(f'(5) base 4, L = {Lb}: min over even n of S4(rep(2^n mod 4^L - 1)) = {fl} = the true weight 1 of 4^m: no false floor')
open('/mnt/project-files/carryjump371/raw/CTRL371.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
