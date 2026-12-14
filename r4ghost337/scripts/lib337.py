"""Build 337 library: exact discrete logs in the two clocks the ghost lives on.
  dlog2_mod3k(target, K): the unique r in [0, 2*3^(K-1)) with 2^r = target mod 3^K   (2 is a generator mod 3^K)
  dlog3_mod2k(w, K)     : the unique T in [0, 2^(K-2)) with 3^T = w mod 2^K, or None  (3 generates the units = 1, 3 mod 8)
Both use the log series on the 'near 1' part (x = 1 + y, y small in the p-adic size), worked modulo p^(K+guard),
and both are VERIFIED by a direct pow() before being returned, so a wrong answer can only raise, never pass."""
_cache = {}
def _v(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
def _plog(x, p, W):
    """log(x) mod p^W for x = 1 + y with p | y (p odd) or 8 | y (p = 2); returns an integer mod p^W' (W' = W - 2*log_p(W) - 2)"""
    Mw = p ** W; y = (x - 1) % Mw; s = 0; yk = 1; k = 0
    vy = _v(y, p) if y else W
    while True:
        k += 1; yk = yk * y % Mw
        if vy * k - _v(k, p) >= W: break
        vk = _v(k, p); ko = k // p ** vk
        term = (yk // p ** vk) * pow(ko, -1, Mw) % Mw
        s = (s + term) % Mw if k % 2 else (s - term) % Mw
    return s
def dlog2_mod3k(target, K):
    M = 3 ** K; target %= M
    if target % 3 == 0: return None
    e = 0 if target % 3 == 1 else 1
    h = target * pow(2, -e, M) % M if e else target      # h = 4^m
    W = K + 2 * len(str(K)) + 6
    key = ('l4', W)
    if key not in _cache: _cache[key] = _plog(4, 3, W)
    L4 = _cache[key]; Lh = _plog(h, 3, W)
    # L4 = 3 * unit ; m = Lh / L4 mod 3^(K-1)
    assert L4 % 3 == 0 and L4 % 9 != 0 and Lh % 3 == 0
    Mk = 3 ** (K - 1)
    m = (Lh // 3) * pow(L4 // 3, -1, Mk) % Mk
    r = (e + 2 * m) % (2 * Mk)
    if r % 2 != e: r = (r + Mk) % (2 * Mk)               # fix parity (r is determined mod 2 and mod 3^(K-1))
    assert pow(2, r, M) == target, 'dlog2 verify failed'
    return r
def dlog3_mod2k(w, K):
    M = 1 << K; w %= M
    if w % 8 not in (1, 3): return None
    e = 0 if w % 8 == 1 else 1
    h = w * pow(3, -1, M) % M if e else w               # h = 9^t
    W = K + 2 * K.bit_length() + 8
    key = ('l9', W)
    if key not in _cache: _cache[key] = _plog(9, 2, W)
    L9 = _cache[key]; Lh = _plog(h, 2, W)
    assert L9 % 8 == 0 and L9 % 16 != 0 and Lh % 8 == 0
    Mk = 1 << (K - 3)
    t = (Lh >> 3) * pow(L9 >> 3, -1, Mk) % Mk
    T = e + 2 * t
    assert pow(3, T, M) == w, 'dlog3 verify failed'
    return T
if __name__ == '__main__':
    import random, time
    random.seed(1); t0 = time.time()
    for _ in range(300):
        K = random.randint(2, 300); r = random.randrange(2 * 3 ** (K - 1)); assert dlog2_mod3k(pow(2, r, 3 ** K), K) == r
        K = random.randint(3, 400); T = random.randrange(1 << (K - 2)); assert dlog3_mod2k(pow(3, T, 1 << K), K) == T
    print('selftest 600/600 ok', round(time.time() - t0, 2), 's')
