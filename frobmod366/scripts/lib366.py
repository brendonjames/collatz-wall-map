# Build 366 shared helpers: orbits as rank-2 modifications, exact identities, radicals and the curve ratio.
import sys, os, math, random
sys.path.insert(0, '/mnt/project-files/radheight364/scripts')
from radlib364 import factor, rad_of, _lg

CHAMP_OCTAL = '3 7 3 3 1 5 4 0 5 1 0 0 2 1 0 0 7 0 1 0 2 0 0 0 4 1 0 2 0 0 0 4 2 0 0 0 1 1 1 0 0 0 0 0 1 0 0 2 5 1 5 1 4 0 0 0 0 4 2 2 0 0 0 0 0 0 5 0 4 0 0 0 0 4 0 2 0 0'
def champ_y0():
    return sum(int(b) * 8 ** i for i, b in enumerate(CHAMP_OCTAL.split()))

def big_odd(bits, k):
    r = random.Random(366 * 1000 + k)
    return r.getrandbits(bits) | (1 << (bits - 1)) | 1

# Every orbit is reported as a word of steps z -> (p z + d)/q  (d = h*sigma, the translation letter).
# step(z) returns d or None (None = no admissible letter: the orbit dies at that step).
def c2_step(u):                      # C2: u -> (3u + s)/2, s in {+1,-1} chosen so the output is odd
    if u % 2 == 0: return None
    return 1 if (3 * u + 1) % 4 == 2 else -1
def b32_step(z):                     # B32 centered: z -> (9z + 2s)/8 on z = 2 (s=-1) or 6 (s=+1) mod 8
    r = z % 8
    return -2 if r == 2 else (2 if r == 6 else None)
def contr23_step(z):                 # contractive control: z -> (2z - e)/3, e = 2z mod 3 in {-1,0,1}
    e = (2 * z) % 3
    e = e - 3 if e == 2 else e
    return -e
def b3c_step(z):                     # contractive control B3: z -> (3z + s)/4 on odd z
    if z % 2 == 0: return None
    return 1 if z % 4 == 1 else -1
def twin_step(z):                    # full-alphabet twin of B32 at the SAME ratio 9/8: d = -z mod 8 in {-3..4}
    d = (-z) % 8
    return d - 8 if d > 4 else d
MAPS = {'TWIN98': (9, 8, twin_step), 'C2': (3, 2, c2_step), 'B32': (9, 8, b32_step), 'CON23': (2, 3, contr23_step), 'B3C': (3, 4, b3c_step)}

def run_word(name, z0, T):
    """yields (t, z_t, C_t, d_{t-1}) with p^t z0 + C_t = q^t z_t, for the fixed-ratio maps"""
    p, q, st = MAPS[name]
    z, C = z0, 0
    for t in range(1, T + 1):
        d = st(z)
        if d is None: return
        num = p * z + d
        assert num % q == 0, (name, z0, t)
        C = p * C + d * q ** (t - 1); z = num // q
        assert p ** t * z0 + C == q ** t * z
        yield t, z, C, d

def run_pxplus1(p, x0, T):
    """px+1 then halve to odd. yields (t, U, K, x_t, C_t) with p^U x0 + C = 2^K x_t"""
    x, K, C, U = x0, 0, 0, 0
    while x % 2 == 0: x //= 2; K += 1
    for t in range(1, T + 1):
        y = p * x + 1; C = p * C + 2 ** K; U += 1
        while y % 2 == 0: y //= 2; K += 1
        x = y
        yield t, U, K, x, C

def triple(a, b, c):
    """signed a + b = c -> positive coprime A + B = C (divided by gcd), plus the gcd"""
    assert a + b == c
    terms = [a, b, -c]
    pos = sorted(x for x in terms if x > 0); neg = sorted(-x for x in terms if x < 0)
    if len(pos) == 2: A, B, C = pos[0], pos[1], neg[0]
    else: A, B, C = neg[0], neg[1], pos[0]
    g = math.gcd(math.gcd(A, B), C)
    return A // g, B // g, C // g, g

def curve_stats(A, B, C, secs, cache=None):
    """for A + B = C positive coprime: the trajectory curve Y^2 = X(X - A)(X + B) has discriminant 16(ABC)^2.
    returns dict with quality q = log C/log rad, raw ratio log(16(ABC)^2)/log rad, and the
    2-adically reduced ratio log((ABC)^2/256)/log rad when the even term has 2-adic depth >= 4
    (then the reduced model has conductor exactly rad(ABC)); None if a factorization timed out."""
    f = {}
    for x in (A, B, C):
        g = None
        if cache is not None and x in cache: g = cache[x]
        else:
            g = factor(x, secs)
            if cache is not None and g is not None: cache[x] = g
        if g is None: return None
        f.update(g)
    r = rad_of(f); lr = _lg(r)
    L = _lg(A) + _lg(B) + _lg(C)
    ev = [x for x in (A, B, C) if x % 2 == 0][0]
    v2 = (ev & -ev).bit_length() - 1
    out = {'q': _lg(C) / lr, 'rho_raw': (2 * L + 4 * math.log(2)) / lr, 'v2_even': v2,
           'rad_share': lr / L}
    out['rho_red'] = (2 * L - 8 * math.log(2)) / lr if v2 >= 4 else None
    return out

def ceiling(p, q_, kappa=None):
    """near-squarefree ceilings: quality 1/(2 - kappa), curve ratio 6/(2 - kappa), kappa = K log q/(U log p)"""
    if kappa is None: kappa = math.log(q_) / math.log(p)
    return 1 / (2 - kappa), 6 / (2 - kappa)
