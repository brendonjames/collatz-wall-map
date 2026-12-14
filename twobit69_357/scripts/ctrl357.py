#!/usr/bin/env python3
"""ctrl357.py -- lethal controls for the Build 357 engine.
  plant W K D : K planted large-exponent synthetic solutions at weight W (6: i0 >= D; 9: Q = 3^-a1 mod 2^D) must survive
                every level, with their own residues present in the survivor set.
  anchors W   : every small exact relaxed solution (repeated free exponents allowed) of 2^i + 2^j at weight W with
                j <= 40 must be present at every level whose 2-adic depth N <= i (W = 4, 6) or N <= m (W = 9),
                and is reported with the level where it dies.
  base4       : the commensurable control: the 3-adic pin needs 2 to be a unit mod the digit base; in base 4 it is not."""
import sys, random, itertools
sys.path.insert(0, '/mnt/project-files/twobit69_357/scripts')
import tb357 as E

def dlog3_2adic(t, D):
    """x with 3^x = t mod 2^D (t = 1, 3 mod 8), x mod 2^(D-2)"""
    assert t % 8 in (1, 3)
    x = 0 if t % 8 == 1 else 1
    for b in range(1, D - 2):
        if (pow(3, x, 2 ** D) - t) % 2 ** (b + 3): x += 2 ** b
    assert pow(3, x, 2 ** D) == t % 2 ** D
    return x

def state_at(P, lev, cls_rep, i, xs):
    """the relaxed state a true (or planted) solution occupies at a level"""
    L = P.L(lev); E_ = tuple(sorted(x for x in xs if x < 5)); fr = tuple(sorted(x % L for x in xs if x >= 5))
    ir = None if P.w == 9 else i % P.Mi(lev)
    return (cls_rep(lev), E_, ir, fr)

def track(P, cls0, truth, levels):
    """run one class through the engine and report, per level, whether the true state is among the survivors"""
    st = E.stage1(P, [cls0], log=lambda *a: None)
    rep = [truth(0) in set(st)]
    for lev in range(1, levels + 1):
        st = E.lift(P, st, lev, log=lambda *a: None)
        rep.append(truth(lev) in set(st))
        if not st: break
    return rep, len(st)

def plant(W, K, D, seed=357, levels=12):
    rng = random.Random(seed); P = E.Problem(W, smax=8); out = []
    for k in range(K):
        while True:
            if W == 6:
                xs = sorted(rng.sample(range(1, 400), 4))
                s = 1 + sum(3 ** x for x in xs); t = (-s) % 2 ** D
                if t % 8 not in (1, 3): continue
                x5 = dlog3_2adic(t, D) + 2 ** (D - 2) * rng.randrange(1, 4)
                if x5 in xs: continue
                xs = xs + [x5]
                tot_mod = lambda M: (s + pow(3, x5, M)) % M
                low = tot_mod(2 ** 64); i0 = E.v2(low)
                if i0 < D: continue
                a1 = 0
                Qf = (lambda s=s, x5=x5, i0=i0: (lambda M: (s + pow(3, x5, M)) * pow(2, -i0, M) % M))()
                break
            else:
                xs = sorted(rng.sample(range(1, 400), 7)); a1 = rng.randrange(6, 60)
                s = 1 + sum(3 ** x for x in xs); t = (pow(3, -a1, 2 ** D) - s) % 2 ** D
                if t % 8 not in (1, 3): continue
                x8 = dlog3_2adic(t, D) + 2 ** (D - 2) * rng.randrange(1, 4)
                if x8 in xs: continue
                xs = xs + [x8]; i0 = 0
                Qf = (lambda s=s, x8=x8: (lambda M: (s + pow(3, x8, M)) % M))()
                break
        pid = f'plant{W}_{k}'; E.PLANT[pid] = Qf
        cls = ('P', pid, a1)
        truth = lambda lev, xs=xs, i0=i0, cls=cls: state_at(P, lev, lambda l: cls, i0, xs)
        rep, last = track(P, cls, truth, levels)
        out.append((pid, i0, a1, max(xs), rep, last))
        print(f'  {pid}: i0={i0} a1={a1} max exponent={max(xs)}  present at levels 0..{len(rep) - 1}: {rep}  survivors at end: {last}')
    return out

def anchors(W, J=40, levels=12):
    print(f'anchor scan: weight {W}, all 0 <= i < j <= {J} (i = 0 for W = 9), relaxed representations with exact low digits')
    P = E.Problem(W, smax=8); found = []
    for j in range(1, J + 1):
        for i in ([0] if W == 9 else range(0, j)):
            m = j - i; x = 1 + 2 ** m; a1 = E.v3(x); Q = x // 3 ** a1
            tot = Q * 2 ** i - 1
            if tot <= 0: continue
            # low relative digits must be 0/1 (positions 1..4), free part = (tot - T)/3^5 as f powers of 3 (repeats allowed)
            d = [(tot // 3 ** k) % 3 for k in range(1, 5)]
            if any(v > 1 for v in d): continue
            Eset = [k for k in range(1, 5) if d[k - 1]]; T = sum(3 ** k for k in Eset)
            f = W - 1 - len(Eset); rest = (tot - T) // 3 ** 5
            if (tot - T) % 3 ** 5 or f < 0: continue
            # greedy: rest as exactly f powers of 3 (exponents >= 0, i.e. relative >= 5): digit sum <= f, parity, splits
            digs, r, k = [], rest, 0
            while r: digs += [k] * (r % 3); r //= 3; k += 1
            if len(digs) > f or (f - len(digs)) % 2 or (f and not digs): continue
            while len(digs) < f:
                big = max(digs)
                if big == 0: break
                digs.remove(big); digs += [big - 1] * 3
            if len(digs) != f: continue
            xs = Eset + [5 + e for e in digs]
            if W != 9 and i < 4: continue
            if W == 9 and m < 4: continue
            if a1 >= 6: cls_rep = lambda lev, a1=a1, m=m: ('T', a1 % P.Ma(lev), P.Ma(lev), (m // 3 ** (a1 - 1)) % P.Mu(lev), P.Mu(lev))
            else: cls_rep = lambda lev, a1=a1, m=m: ('M', a1, m % P.Mm(lev, a1), P.Mm(lev, a1))
            truth = lambda lev, cls_rep=cls_rep, i=i, xs=xs: state_at(P, lev, cls_rep, i, xs)
            rep, last = track(P, cls_rep(0), truth, levels)
            depth = i if W != 9 else m
            Ns = [E.N_at(P.L(l)) for l in range(len(rep))]
            sound = all(ok for ok, N in zip(rep, Ns) if N <= depth)
            died = next((l for l, ok in enumerate(rep) if not ok), None)
            found.append((2 ** i + 2 ** j, i, j, xs, rep, sound, died))
            print(f'  anchor 2^{i}+2^{j}={2 ** i + 2 ** j}: relative exponents {xs}; present {rep}; '
                  f'N by level {Ns[:len(rep)]}; sound (present while N <= {depth}): {sound}; leaves at level {died}')
    print(f'anchor scan done: {len(found)} relaxed anchors, all sound: {all(f[5] for f in found)}')
    return found

def base4():
    try:
        pow(2, -1, 4)
        return 'NOT REFUSED'
    except ValueError as e:
        return f'refused: 2 has no inverse mod 4 ({e}); the leaf pin 2^i = (1 + T)/Q mod 4^5 cannot be formed, and the census shows why: 4^a + 4^b has base-4 digits {{0,1}} for every a < b'

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'plant': plant(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif mode == 'anchors': anchors(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 40)
    elif mode == 'base4': print(base4())
