"""verify345.py: exact-integer certificate for every beam champion.
For each line 'K k L l ... bits [...]' of a steer345 output: x = sum 2^b, check popcount(x) = K, and walk T exactly:
every t <= L has true 3^U_t >= 2^t and T^t(x) >= x (so the census holds a weight-<=K node at depth L, Emax(K) >= L);
then report the first t with T^t(x) < x (the true drop time of x)."""
import sys, ast
def T(y): return (3 * y + 1) >> 1 if y & 1 else y >> 1
ok_all = True; rows = []
for line in open(sys.argv[1]):
    if not line.startswith('K '): continue
    p = line.split(); K = int(p[1]); L = int(p[3]); bits = ast.literal_eval(line[line.index('bits') + 5:].strip())
    x = sum(1 << b for b in bits); assert bin(x).count('1') == K == len(bits)
    y = x; U = 0; p3 = 1; p2 = 1; ok = True
    for t in range(1, L + 1):
        if y & 1: U += 1; p3 *= 3
        y = T(y); p2 <<= 1
        if not (p3 >= p2 and y >= x): ok = False; break
    # step L+1 must leave the floor cone (that is what makes L the cone life)
    U2 = U + (y & 1); leaves = 3 ** U2 < 2 ** (L + 1)
    t = L; z = y
    while z >= x: z = T(z); t += 1
    rows.append((K, L, ok, leaves, t, x.bit_length())); ok_all &= ok and leaves
    print('K %3d  L %6d  exact prefixes ok %s  step L+1 leaves cone %s  true drop at step %6d  (x has %d bits, x >= 2^38: %s)' % (K, L, ok, leaves, t, x.bit_length(), x.bit_length() > 38), flush=True)
print('ALL OK' if ok_all else 'FAILURES')
