# Build 631 Stage B2: exact lifting of the one-digit window states (E_k = 7 exactly) from k - 1 to k.
# A window state (B mod 8^(k+1), P mod 8^(k+1)) sends every one of its 2^k leaves to one digit q iff BOTH of its children
# (B'_e mod 8^k, 9P mod 8^k) send all of their 2^(k-1) leaves to the SAME digit q.  So level k is built from level k - 1 by
# solving the child equation backwards: 9B + e + P*Q = 8B' (mod 8^(k+1)), Q = (-B - e) mod 8 (B32), Q = (3e - B) mod 8 (B32P).
# Independent of the C kernel (joint631.c): it recovers the C counts for k <= 5 and extends exactly to larger k.
# usage: onedigit631.py MACH KMAX OUTJSON
import sys, json
mach = int(sys.argv[1]); KMAX = int(sys.argv[2])
def child(B, P, e, mod):
    if mach == 0: Q = (-B - e) % 8; nb = (9 * B + e + P * Q) % mod
    else: Q = (3 * e - B) % 8; nb = (9 * B - 3 * e + P * Q) % mod
    assert nb % 8 == 0
    return (nb // 8) % (mod // 8)
# level 0: state B mod 8 (no phase needed), digit q = -B mod 8.  Level 1 by direct enumeration.
lev = {}
mod = 64
S = {}
for P in range(1, mod, 8):
    for B in range(mod):
        q0 = (-child(B, P, 0, mod)) % 8; q1 = (-child(B, P, 1, mod)) % 8
        if q0 == q1: S[(B, P)] = q0
lev[1] = S
out = {'mach': mach, 'counts': {}, 'by_q': {}, 'phases': {}, 'first': {}}
def record(k, S):
    byq = [0] * 8
    for v in S.values(): byq[v] += 1
    out['counts'][k] = len(S); out['by_q'][k] = byq; out['phases'][k] = len(set(P for B, P in S))
    first = {}
    for (B, P), q in sorted(S.items(), key=lambda t: (t[0][1], t[0][0])):
        first.setdefault(q, (P, B))
    out['first'][k] = first
    print(f'k = {k}: one-digit states {len(S)} (by q {byq}), on {out["phases"][k]} phases mod 8^{k+1}', flush=True)
record(1, S)
for k in range(2, KMAX + 1):
    mod = 8 ** (k + 1); prev = lev[k - 1]; inv9 = pow(9, -1, mod); S = {}
    for (Bc, Pc), q in prev.items():
        for t in range(8):
            P = (inv9 * Pc + t * 8 ** k) % mod          # every lift with 9P = Pc mod 8^k
            if (9 * P) % (8 ** k) != Pc:
                # 9 * (inv9 * Pc) = Pc mod 8^(k+1); adding t 8^k changes 9P by 9 t 8^k = t 8^k mod 8^(k+1), so 9P mod 8^k is unchanged
                raise SystemExit('lift error')
            for e in (0, 1):
                for r in range(8):
                    Q = ((-r - e) % 8) if mach == 0 else ((3 * e - r) % 8)
                    num = (8 * Bc - e - P * Q) if mach == 0 else (8 * Bc + 3 * e - P * Q)
                    B = (inv9 * num) % mod
                    if B % 8 != r: continue
                    if child(B, P, e, mod) != Bc: raise SystemExit('solve error')
                    o = child(B, P, 1 - e, mod)
                    if prev.get((o, (9 * P) % (8 ** k))) == q: S[(B, P)] = q
    lev[k] = S; record(k, S)
    if not S:
        print(f'level {k} is EMPTY: no window state of length {k} (or longer) sends all its leaves to one digit', flush=True)
        for kk in range(k + 1, KMAX + 1): out['counts'][kk] = 0
        break
json.dump(out, open(sys.argv[3], 'w'), indent=1, default=str)
