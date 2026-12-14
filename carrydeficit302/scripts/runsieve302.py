#!/usr/bin/env python3
"""Build 302: the run-count sieve.  2^n in C_3 with R maximal runs of 1-trits (runs [a_r, b_r), a_1 = 0) iff
      2^(n+1) + 1 = sum_{i=1}^{2R-1} (-1)^(i-1) 3^(e_i),   1 <= e_1 < ... < e_(2R-1) = D  (the boundaries b_1, a_2, b_2, ..., b_R).
Level k: the bottom trits 0..k (trit 0 = 1) fix the boundaries <= k with their signs, pin n mod 2*3^k, and leave f_+ positive and
f_- negative free boundaries > k.  Mod 2^J (n + 1 >= J) and mod lens primes l (ord_l(2) = 2^a 3^b, b <= k, ord_l(3) | L) the free part
must hit tau = 2^(n+1) + 1 - sum_E (+-)3^e.  Free residues mod L lift to strictly interlaced integers > k (add increasing multiples
of L in order), so 'tau not in S_+(f_+) - S_-(f_-)' kills the pattern.  Zero pairs +3^x - 3^x are INCLUDED (sound relaxation).
Base stage at L_b, survivors decoded and lifted e -> e + L_b v against extra lens primes with ord_l(3) | L_x."""
import sys, os, math, time, itertools, json
import numpy as np
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import harvest, mult_order, vp, dlog2_3adic

SIDE_CACHE = {}
def msums_idx(L, h):
    if h == 0: return np.zeros((1, 0), dtype=np.int64)
    return np.array(list(itertools.combinations_with_replacement(range(L), h)), dtype=np.int64)

def boundaries(bits):
    """bits[0..k] with bits[0] = 1 -> list of (e, sign): b (end of run, +) where 1->0, a (start of run, -) where 0->1."""
    out = []
    for j in range(1, len(bits)):
        if bits[j - 1] == 1 and bits[j] == 0: out.append((j, +1))
        elif bits[j - 1] == 0 and bits[j] == 1: out.append((j, -1))
    return out

def pick_primes(pool, L, k, J, cap_bits=60, must=()):
    cand = sorted([l for l, (o2, o3) in pool.items() if L % o3 == 0 and vp(o2, 3) <= k and l not in must], reverse=True)
    M = 2 ** J; out = []
    for l in must:
        if L % pool[l][1] == 0 and vp(pool[l][0], 3) <= k: out.append(l); M *= l
    for l in cand:
        if (M * l).bit_length() <= cap_bits: out.append(l); M *= l
    return sorted(out)

TWO_CACHE = {}
LIFT2 = [0]      # if > J: extra 2-adic lens modulus 2^LIFT2 in the lift stage
CMULT = [1]      # planted-control multiplier: sieve for c*2^n instead of 2^n

class Engine:
    def __init__(self, Lb, J, bp, Lx, xp, pool):
        self.Lb, self.J, self.bp, self.Lx, self.xp, self.pool = Lb, J, bp, Lx, xp, pool
        self.Mb = 2 ** J
        for l in bp: self.Mb *= l
        self.Mx = 1
        for l in xp: self.Mx *= l
        assert self.Mb < 2 ** 62 and self.Mx < 2 ** 62 and Lx % Lb == 0
        for l in bp: assert Lb % pool[l][1] == 0
        for l in xp: assert Lx % pool[l][1] == 0
        assert J <= 2 or Lb % 2 ** (J - 2) == 0
        self.A = max([vp(pool[l][0], 2) for l in bp + xp] + [1])
        self.p3 = np.array([pow(3, e, self.Mb) for e in range(Lb)], dtype=np.int64)
        self.cache = {}
    def tau(self, primes, J, Es, cls):
        t2, n3 = cls
        KE = 1 - sum(s * 3 ** e for e, s in Es)          # tau = 2^(n+1) + KE
        r_, m = 0, 1
        for l in primes:
            o2 = self.pool[l][0]; a, b = vp(o2, 2), vp(o2, 3)
            key = (l, t2 % (2 ** a), n3 % (3 ** b))
            if key not in TWO_CACHE:
                A2, B3 = 2 ** a, 3 ** b      # CRT: x = t2 mod 2^a, x = n3 mod 3^b (o2 = 2^a 3^b here)
                x = (key[1] * B3 * pow(B3, -1, A2) + key[2] * A2 * pow(A2, -1, B3)) % (A2 * B3) if A2 > 1 and B3 > 1 else (key[1] if B3 == 1 else key[2]) % (A2 * B3)
                TWO_CACHE[key] = 2 * CMULT[0] * pow(2, x, l) % l
            tl = (TWO_CACHE[key] + KE) % l
            r_ = r_ + m * ((tl - r_) * pow(m, -1, l) % l); m *= l
        if J:
            q = 2 ** J; tq = KE % q
            r_ = r_ + m * ((tq - r_) * pow(m, -1, q) % q); m *= q
        return r_ % m
    def classes(self, bits, k):
        T = sum(3 ** j for j in range(k + 1) if bits[j]) % 3 ** (k + 1)
        T = T * pow(CMULT[0], -1, 3 ** (k + 1)) % 3 ** (k + 1)
        n3 = dlog2_3adic(T, k + 1)
        return [(t2, n3) for t2 in range(2 ** self.A) if t2 % 2 == n3 % 2]
    def msums_vals(self, h):
        """values of all h-multisets of p3 (mod Mb), iterative suffix construction, no index storage."""
        M = self.Mb; L = self.Lb; p3 = self.p3
        if h == 0: return np.zeros(1, dtype=np.int64)
        prev = [np.array([p3[i]], dtype=np.int64) for i in range(L)]
        for d in range(2, h + 1):
            suf = [None] * (L + 1); suf[L] = np.zeros(0, dtype=np.int64)
            for j in range(L - 1, -1, -1): suf[j] = np.concatenate([prev[j], suf[j + 1]])
            prev = [(suf[i] + p3[i]) % M for i in range(L)]
            del suf
        return np.concatenate(prev)
    def decode(self, h, v, lo=0):
        """all non-decreasing index tuples (>= lo) of length h with sum of p3 = v mod Mb."""
        M = self.Mb
        if not hasattr(self, 'pos'):
            self.pos = {}
            for i, x in enumerate(self.p3.tolist()): self.pos.setdefault(x, []).append(i)
        if h == 0: return [()] if v % M == 0 else []
        if h == 1: return [(i,) for i in self.pos.get(v % M, []) if i >= lo]
        out = []
        for x in range(lo, self.Lb):
            for rest in self.decode(h - 1, (v - int(self.p3[x])) % M, x): out.append((x,) + rest)
        return out
    def sides(self, fp, fm):
        key = (self.Mb, self.Lb, fp, fm)
        if key in SIDE_CACHE: return SIDE_CACHE[key]
        M = self.Mb; L = self.Lb
        best = None
        for a in range(0, fp + 1):
            s1 = math.comb(L + a - 1, a) if a else 1
            s2 = (math.comb(L + fp - a - 1, fp - a) if fp - a else 1) * (math.comb(L + fm - 1, fm) if fm else 1)
            if best is None or max(s1, s2) < best[0]: best = (max(s1, s2), a)
        a = best[1]
        V1s = np.unique(self.msums_vals(a))
        Vp = np.unique(self.msums_vals(fp - a)); Vm = np.unique(self.msums_vals(fm))
        SIDE_CACHE[key] = (a, V1s, Vp, Vm)
        return SIDE_CACHE[key]
    def base_survivors(self, Es, fp, fm, cls, cap=100000):
        a, V1s, Vp, Vm = self.sides(fp, fm)
        t = self.tau(self.bp, self.J, Es, cls); M = self.Mb
        out = []
        V2 = ((Vm[:, None] - Vp[None, :]) % M).ravel()
        q = (t + V2) % M
        i = np.searchsorted(V1s, q); i[i >= len(V1s)] = 0
        for ri in np.nonzero(V1s[i] == q)[0]:
            im, ip = divmod(int(ri), len(Vp))
            vm = int(Vm[im]); vp_ = int(Vp[ip]); v1 = int(q[ri])
            for A1 in self.decode(a, v1):
                for Ap in self.decode(fp - a, vp_):
                    for Am in self.decode(fm, vm):
                        out.append((tuple(sorted(A1 + Ap)), Am))
                        if len(out) > cap: return out, True
        return out, False
    def lift_alive(self, Es, cls, plus, minus):
        """each extra lens prime separately: exponents matter mod lcm(Lb, ord_l(3)); e -> e + Lb v, v < f_l.
        Dead as soon as one prime has no lift (a necessary condition, so sound). Power tables cached; cheap primes first."""
        if not hasattr(self, '_lt'):
            self._lt = {}
            for l in self.xp:
                o3 = self.pool[l][1]; f = (self.Lb * o3 // math.gcd(self.Lb, o3)) // self.Lb
                g = pow(3, self.Lb, l)
                step = np.array([pow(g, j, l) for j in range(f)], dtype=np.int64)
                self._lt[l] = (f, step)
            self._order = sorted(self.xp, key=lambda l: self._lt[l][0])
            if LIFT2[0] > self.J:          # extra 2-adic lens 2^J2 (valid for n + 1 >= J2): 3 has order 2^(J2-2) mod 2^J2
                q = 2 ** LIFT2[0]; o3 = 2 ** (LIFT2[0] - 2); f = (self.Lb * o3 // math.gcd(self.Lb, o3)) // self.Lb
                g = pow(3, self.Lb, q); self._lt[q] = (f, np.array([pow(g, j, q) for j in range(f)], dtype=np.int64))
                self._order = [q] + self._order
        items = [(+1, e) for e in plus] + [(-1, e) for e in minus]
        for l in self._order:
            f, step = self._lt[l]
            t = (1 - sum(sg * 3 ** e for e, sg in Es)) % l if l & (l - 1) == 0 else self.tau([l], 0, Es, cls)
            if not items:
                if t % l: return False
                continue
            def opts(sg, e):
                v = (step * pow(3, e, l)) % l
                return v if sg > 0 else (-v) % l
            half = len(items) // 2
            def comb(its):
                acc = np.zeros(1, dtype=np.int64)
                for sg, e in its: acc = np.unique(((acc[:, None] + opts(sg, e)[None, :]) % l).ravel())
                return acc
            A1 = comb(items[:half]); A2 = comb(items[half:])
            qq = (t - A2) % l
            i = np.searchsorted(A1, qq); i[i >= len(A1)] = 0
            if not (A1[i] == qq).any(): return False
        return True

def runs_of(n):
    x = 1 << n; tr = []
    while x: tr.append(x % 3); x //= 3
    if 2 in tr: return None
    return len(boundaries(tr + [0])) // 2 + 0, tr

def small_solutions(R, nmax):
    out = []
    for n in range(nmax + 1):
        r = runs_of(n)
        if r is None: continue
        tr = r[1]; bd = boundaries(tr + [0])
        if (len(bd) + 1) // 2 == R: out.append(n)
    return out

def walk(R, k0, kmax, Lb, Jmax, Lx, xprimes_fn, pool, log=print, budget=1e9, cap=100000, shard=(0, 1)):
    """refine bottom-trit patterns from level k0 until dead; returns stats and open leaves."""
    t0 = time.time(); engines = {}
    def eng(k):
        if k not in engines:
            J = min(Jmax, 2 + vp(Lb, 2), math.floor(k * math.log2(3)) + 1)
            bp = pick_primes(pool, Lb, k, J)
            xp = xprimes_fn(k)
            engines[k] = Engine(Lb, J, bp, Lx, xp, pool)
            e = engines[k]
            log(f'   [level {k}: Lb = {Lb}, J = {J}, base primes {bp} ({e.Mb.bit_length()} bits), lift Lx = {Lx}, lens {xp}, n-classes {2 ** (e.A - 1)}]')
        return engines[k]
    stats = dict(nodes=0, dead_count=0, dead_sieve=0, small=0, open=[], survivors=0, lifted=0)
    stack = [(k0, (1,) + bits) for bits in itertools.product((0, 1), repeat=k0)][shard[0]::shard[1]]
    while stack:
        if time.time() - t0 > budget:
            stats['open'] += [('budget', s) for s in stack]; break
        k, bits = stack.pop(); stats['nodes'] += 1
        if stats['nodes'] % 200 == 0: log(f'     .. {stats["nodes"]} nodes, stack {len(stack)}, level {k}, {time.time() - t0:.0f}s')
        Es = boundaries(list(bits)); c = len(Es)
        if c > 2 * R - 1: stats['dead_count'] += 1; continue
        if c == 2 * R - 1:
            stats['small'] += 1; continue          # D <= k: 2^n < 3^k, covered by the direct small-n list
        f = 2 * R - 1 - c
        fp = (f + 1) // 2 if c % 2 == 0 else f // 2; fm = f - fp
        e = eng(k); alive = False
        for cls in e.classes(bits, k):
            surv, over = e.base_survivors(Es, fp, fm, cls, cap)
            stats['survivors'] += len(surv)
            if over: alive = True; break
            for plus, minus in surv:
                if e.lift_alive(Es, cls, plus, minus):
                    alive = True; stats['lifted'] += 1; break
            if alive: break
        if not alive: stats['dead_sieve'] += 1; continue
        if k < kmax:
            stack.append((k + 1, bits + (0,))); stack.append((k + 1, bits + (1,)))
        else:
            stats['open'].append((k, bits))
    stats['time'] = time.time() - t0
    return stats
