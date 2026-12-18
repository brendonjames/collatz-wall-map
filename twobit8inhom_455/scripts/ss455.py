#!/usr/bin/env python3
"""Build 455: 5-lifted variant (fixed-i only) of Build 454's port of twobit8_389 splitsieve389.py to two-bit weight 10 (states from twobit10_423, period L = 124416).
Changes vs 389: (1) KMAX = max lifted-copy count |Y| tested (larger splits reported SKIP, never counted dead); (2) the state period is read
from the levels list (389 already did this); (3) a per-family representative mode (REP) and a json ledger. Engine logic untouched.

State: m == m0, i == i0 (mod 31104), a1, exact low set E, free residues F (mod 31104).  Every real solution splits
each free slot into EXACT (exponent = residue, < 31104) or LIFTED (exponent y = r + 31104 t, t >= 1).
Equation:  (1 + 2^m) 2^i = 3^a1 (A + sum_Y 3^y),  A = 1 + sum_{E u X} 3^x.

Unknowns kept, all exact residues:
  t_k mod T for each lifted slot (T = 2^S * 3): 3^y mod 2^(S+9) and mod every prime below is a function of t mod T.
  m bits 7, 8 and m trits 5 (and 6 when a1 = 1); i bits 7, 8 (class mode); i trit 5 is then PINNED by the 3-adic
  equation Q 2^i == A (mod 3^7) (lifted exponents are >= 31104 so they vanish 3-adically).
Tests:
  2-adic, mod 2^(S+9):  class mode (i >= S+9):  A + sum 3^y == 0;   fixed mode i = I0 (m >= S+9):  3^a1 (A + sum 3^y) == 2^I0
  primes p (2-clock | 2^9 3^6, 3-clock | 2^S' 3^6, S' <= S + 7): (1 + 2^m) 2^i == 3^a1 (A + sum 3^y)  (mod p)
Meet in the middle over the lifted slots; key = CRT of the 2-adic residue and the first primes (fits 63 bits); the rest
are checked on each match.  Distinctness: equal residues can't both be exact.  `noDistinct` turns that rule off.
usage: python3 -I splitsieve454.py STATES.json S MODE OUT [noDistinct] [kmax=K]     MODE = class | fixed:I0
"""
import sys, json, itertools, time
import numpy as np

L7 = 31104
MAXROWS = 6 * 10 ** 7
FIRST = True   # stop at the first surviving tuple of a split (a split is ALIVE or DEAD)
CAND = [257, 65537, 1459, 2917, 746497, 5038849, 139969, 18433, 1492993, 414721, 23041]   # Build 455: + two primes with 5 in their clocks
F5 = 5   # Build 455: m is also enumerated mod 5 and t mod 2^S * 3 * 5 (fixed-i mode only)

def ordmod(g, p):
    n = p - 1; o = n; t = n; q = 2; f = []
    while q * q <= t:
        if t % q == 0:
            f.append(q)
            while t % q == 0: t //= q
        q += 1
    if t > 1: f.append(t)
    for q in f:
        while o % q == 0 and pow(g, o // q, p) == 1: o //= q
    return o

def v(n, q):
    k = 0
    while n % q == 0: n //= q; k += 1
    return k

def setup(S):
    global L7
    T = 2 ** S * 3 * F5
    prs = []
    for p in CAND:
        o2, o3 = ordmod(2, p), ordmod(3, p)
        if (2 ** 9 * 729 * F5) % o2: continue
        # 3^y with y = r + 31104 t needs t mod o3 / gcd(o3, 31104)
        need = o3 // int(np.gcd(o3, L7))
        if T % need: continue
        prs.append((p, o2, o3, int(need)))
    return T, prs

def splits(F, distinct=True):
    n = len(F); seen = set()
    for mask in range(1 << n):
        X = tuple(sorted(F[k] for k in range(n) if mask >> k & 1)); Y = tuple(sorted(F[k] for k in range(n) if not mask >> k & 1))
        if (X, Y) in seen: continue
        seen.add((X, Y))
        if distinct and len(set(X)) < len(X): continue
        if any(x < 5 for x in X): continue          # free exponents are >= 5: a residue below 5 can only be lifted
        yield X, Y

def dlog2_mod3k(val, k):
    """i mod 2*3^(k-1) with 2^i == val (mod 3^k); None if val == 0 mod 3"""
    M = 3 ** k
    if val % 3 == 0: return None
    # brute force over the cyclic group (k <= 7: order 2*3^(k-1) <= 1458)
    x = 1
    for e in range(2 * 3 ** (k - 1)):
        if x == val % M: return e
        x = x * 2 % M
    return None

def globals_(state, A, mode):
    """yield (m mod 2^9 3^(6+a1), i mod 2^9 3^7) choices consistent with the state class and the 3-adic pin
    Q 2^i == A (mod 3^7).  Q mod 3^7 needs 2^m mod 3^(7+a1), i.e. m mod 2*3^(6+a1)."""
    (_, a1, m0, Mm), E, i0, F = state
    a0m, b0m = v(Mm, 2), v(Mm, 3)
    B3 = 6 + max(a1, 1)
    MODm = 2 ** 9 * 3 ** B3
    k2, k3 = 2 ** min(a0m, 9), 3 ** min(b0m, B3)
    for mb in range(2 ** 9 // k2):
        m2 = m0 % k2 + k2 * mb
        for mt in range(3 ** B3 // k3):
            m3 = m0 % k3 + k3 * mt
            mm = (m2 * pow(3 ** B3, -1, 2 ** 9) * 3 ** B3 + m3 * pow(2 ** 9, -1, 3 ** B3) * 2 ** 9) % MODm
            mrep = mm if mm > 0 else MODm
            if a1 == 0 and mrep % 2: continue
            if a1 >= 1 and (mrep % 2 == 0 or v(mrep, 3) != a1 - 1): continue
            x = (1 + pow(2, mrep, 3 ** (7 + a1))) % 3 ** (7 + a1)
            if x % 3 ** a1 or (x // 3 ** a1) % 3 == 0: continue
            Q7 = x // 3 ** a1 % 3 ** 7
            if mode[0] == 'fixed':
                if (Q7 * pow(2, mode[1], 3 ** 7) - A) % 3 ** 7: continue
                for m5 in range(F5):          # Build 455: lift m to mod MODm * 5 (CRT)
                    yield (mm * F5 * pow(F5, -1, MODm) + m5 * MODm * pow(MODm, -1, F5)) % (MODm * F5), mode[1]
                continue
            e = dlog2_mod3k(A * pow(Q7, -1, 3 ** 7) % 3 ** 7, 7)
            if e is None or (e - i0) % 486: continue
            A0 = v(L7, 2); K0 = 2 ** min(A0, 9)
            for ib in range(2 ** 9 // K0):
                i2 = (i0 % K0) + K0 * ib
                if (i2 - e) % 2: continue
                ii = (i2 * pow(3 ** 7, -1, 2 ** 9) * 3 ** 7 + (e % 3 ** 7) * pow(2 ** 9, -1, 3 ** 7) * 2 ** 9) % (2 ** 9 * 3 ** 7)
                yield mm, ii

def run_split(state, X, Y, S, T, prs, mode, plant=None, cap=10 ** 7):
    (_, a1, m0, _), E, i0, F = state
    A = 1 + sum(3 ** x for x in list(E) + list(X))
    K2 = S + v(L7, 2) + 2; N2 = 2 ** K2
    keyp = [p for p, _, _, _ in prs][:4]
    R = N2
    for p in keyp: R *= p
    while R >= 2 ** 62:
        keyp = keyp[:-1]; R = N2
        for p in keyp: R *= p
    ver = [p for p, _, _, _ in prs if p not in keyp]
    # per-slot residue tables for 3^y mod (R) and mod each verify prime, y = r + 31104 t
    def tab(r, mod):
        base = pow(3, r, mod); step = pow(3, L7, mod)
        out = np.empty(T, dtype=object if mod >= 2 ** 62 else np.int64)
        cur = base
        for t in range(T): out[t] = cur; cur = cur * step % mod
        return out
    k = len(Y)
    survivors = 0; sample = None
    gl = [(0, 0)] if plant is not None else globals_(state, A, mode)
    for mm, ii in gl:
        # targets: sum_Y 3^y == tgt (mod each modulus)
        tg = {}
        if mode[0] == 'class': tg[N2] = (-A) % N2
        else: tg[N2] = (2 ** mode[1] * pow(3, -a1, N2) - A) % N2
        for p, o2, o3, need in prs:
            lhs = sum(pow(3, x, p) for x in plant) * pow(3, a1, p) % p if plant is not None else (1 + pow(2, mm % o2, p)) * pow(2, ii % o2, p) % p
            tg[p] = (lhs * pow(pow(3, a1, p), -1, p) - A) % p
        if k == 0:
            if all(tg[q] == 0 for q in tg):
                survivors += 1; sample = ((), mm, ii)
                if FIRST: return survivors, sample
            continue
        t = 0
        for q in [N2] + keyp:
            Mq = R // q; t = (t + tg[q] * Mq * pow(Mq, -1, q)) % R
        tabsR = [tab(r, R) for r in Y]
        h = k // 2
        def half(idx):
            if not idx: return np.zeros(1, dtype=np.int64), [()]
            s = np.zeros(1, dtype=np.int64); rows = [()]
            for j in idx:
                tj = tabsR[j]
                s = ((s[:, None] + tj[None, :]) % R).reshape(-1)
                rows = None
            return s, None
        idxA, idxB = list(range(h)), list(range(h, k))
        if T ** len(idxB) > MAXROWS: return 'CAP', None
        sA, _ = half(idxA); sB, _ = half(idxB)
        oA = np.argsort(sA, kind='stable'); sAs = sA[oA]
        keys = (t - sB) % R
        lo = np.searchsorted(sAs, keys, 'left'); hi = np.searchsorted(sAs, keys, 'right')
        hb = np.nonzero(hi > lo)[0]
        for b in hb:
            for a in oA[lo[b]:hi[b]]:
                # decode slot residues
                ta = np.unravel_index(int(a), (T,) * len(idxA)) if idxA else ()
                tb = np.unravel_index(int(b), (T,) * len(idxB)) if idxB else ()
                tt = list(ta) + list(tb)
                ok = True
                for p in ver:
                    s = sum(pow(3, Y[j] + L7 * int(tt[j]), p) for j in range(k)) % p
                    if s != tg[p]: ok = False; break
                if ok:
                    survivors += 1
                    if sample is None: sample = (tuple(int(x) for x in tt), mm, ii)
                    break
            if survivors: break
        if survivors and FIRST: return survivors, sample
    return survivors, sample

def main():
    fn, S, mode, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    global ONLY
    distinct = 'noDistinct' not in sys.argv[5:]
    ONLY = [int(a.split('=')[1]) for a in sys.argv[5:] if a.startswith('m=')]
    global KMAX
    KMAX = max([int(a.split('=')[1]) for a in sys.argv[5:] if a.startswith('kmax=')] or [99])
    mode = ('class',) if mode == 'class' else ('fixed', int(mode.split(':')[1]))
    global L7
    d = json.load(open(fn)); o = open(outp, 'w'); w = o.write
    if 'levels' in d: L7 = d['levels'][-1][0]
    T, prs = setup(S)
    w(f"== split sieve, state period L = {L7}, S = {S}: t mod {T}; 2-adic mod 2^{S + v(L7, 2) + 2}; mode {mode}; distinctness {'ON' if distinct else 'OFF'}\n")
    w("primes (p, 2-clock, 3-clock, t-period): " + ", ".join(str(x) for x in prs) + "\n")
    grand = 0
    for st in d['states']:
        state = (tuple(st[0]), tuple(st[1]), st[2], tuple(st[3]))
        PL = st[4] if len(st) > 4 else None
        if PL is not None:
            PL = [0] + list(PL)          # V = 1 + sum 3^x
            v2V = min(k for k in range(64) if (sum(pow(3, x, 2 ** (k + 1)) for x in PL) % 2 ** (k + 1)) != 0)
            w(f"PLANT: V = 1 + sum 3^x over {PL[1:]}, v2(V) = {v2V}, true lifted t = {st[5]}\n")
        if mode[0] == 'fixed' and state[2] is not None and (mode[1] - state[2]) % L7: continue
        if ONLY and state[0][2] not in ONLY: continue
        w(f"\nstate {state}\n"); t0 = time.time(); tot = 0; ns = 0; byk = {}
        for X, Y in sorted(splits(list(state[3]), distinct), key=lambda xy: (len(xy[1]), xy)):
            ns += 1
            if len(Y) > KMAX: byk.setdefault(len(Y), [0, 0, 0]); byk[len(Y)][0] += 1; byk[len(Y)][2] += 1; continue
            sv, smp = run_split(state, X, Y, S, T, prs, mode, plant=PL)
            k = len(Y); byk.setdefault(k, [0, 0, 0]); byk[k][0] += 1
            if sv == 'CAP': w(f"  CAP X = {list(X)}, Y = {list(Y)}\n"); byk[k][1] += 1; tot += 1; continue
            if sv: byk[k][1] += 1; tot += 1; w(f"  ALIVE X = {list(X)}, Y = {list(Y)}: {sv} survivors, e.g. t = {smp[0]}, m mod 2^9 3^7 = {smp[1]}, i = {smp[2]}\n")
            o.flush()
        w(f"  {ns} splits, {tot} alive; by |Y| (splits, alive, skipped): {dict(sorted(byk.items()))} ({time.time() - t0:.1f} s)\n")
        grand += tot
    w(f"\nTOTAL alive splits: {grand}\n"); o.close()
    print(open(outp).read()[-4000:])
main()
