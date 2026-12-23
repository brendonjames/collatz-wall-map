"""Build 609 copy of coweight13tail608/scripts/leaves608.py: only the library path (/tmp/b609_w/leafjoin609.so, compiled from scripts/leafjoin609.c = leafjoin597.c verbatim) differs.
Build 608 copy of coweight12spine597/scripts/leaves597.py: only the library path (/tmp/b608_w/leafjoin608.so, compiled from
scripts/leafjoin608.c = leafjoin597.c verbatim) and the default SCO (13) differ.
Build 597 copy (of 575 copy) -- only the library path differs from coweight12_575/scripts/leaves575.py. Build 575 copy of coweight12c_524/scripts/leaves524.py; the ONLY change is the shared-library path (/tmp/b597_w/leafjoin597.so,
compiled from scripts/leafjoin575.c = leafjoin524.c verbatim). Original docstring:
Build 524: co-weight leaves on 399's split engine with the base search moved to C (scripts/leafjoin524.c, compiled to
/tmp/leafjoin524.so, called through ctypes).  shadowray399's one_co399 / scoeng399 and axes324's eng324 are imported read-only with
bytecode off; their loggers / planted-solution script (which write into shadowray399/raw) are never called.
CEngine.run is SplitEngine.run with exactly one change: the per-(class, d) numpy binary searches are replaced by ONE C join over all
(class, d) shifts, whose hits are then fed, class by class and d by d in the original order, into the unchanged filter() / descend().
modes:
  REG   tag k e1,..            one node (any SCO), for regression
  PLANT tag seed1,seed2,..     planted c != 1 co-weight SCO solutions (399's recipe), each on its own first-zero leaf; must stay ALIVE
  SWEEP tag deadline_s j1,..   top leaves (j, [j]) in order, sequentially, until the deadline"""
import os, sys, json, time, ctypes, random
sys.dont_write_bytecode = True
os.environ.setdefault('SCO', '13')
import numpy as np
sys.path.insert(0, '/mnt/project-files/shadowray399/scripts')
import one_co399 as O
SE = O.SE; E = O.E
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
LIB = ctypes.CDLL('/tmp/b609_w/leafjoin609.so')
P = ctypes.c_void_p; I64 = ctypes.c_int64
LIB.build_dir.argtypes = [P, I64, ctypes.c_int, ctypes.c_int, P]; LIB.build_dir.restype = I64
LIB.join.argtypes = [P, I64, P, ctypes.c_int, P, I64, ctypes.c_uint64, P, I64, P, P, P, P, I64]; LIB.join.restype = I64
ptr = lambda a: a.ctypes.data_as(P)
DB = 24
class CEngine(SE.SplitEngine):
    def run(self, fixed, const, groups, split, n_res, n_mod, log=None, cap=None, want=False):
        import math, itertools
        L0 = self.stages[0]; nfree = sum(c for _, c in groups)
        st = dict(classes=0, base=0, killed={}, nalive=0, overflow=False, t_join=0.0)
        alive_list = []
        cls_list = self.classes(n_res, n_mod); Mn = cls_list[0][1]
        bp = self.base_primes(L0, Mn)
        Mb = 2 ** self.J
        for p in bp: Mb *= p['G']
        st['base_bits'] = round(math.log2(Mb), 1); st['base_primes'] = [p['G'] for p in bp]
        gA, gB = split; gBg = gB[:-1]
        keyA = ('A', L0, tuple(gA), Mb); keyB = ('Bg', L0, tuple(gBg), Mb)
        if keyA not in self.sidecache:
            vA, iA = E.side_values(gA, L0, Mb, self.q); o = np.argsort(vA, kind='stable')
            self.sidecache[keyA] = (vA[o], iA[o])
        if keyB not in self.sidecache:
            self.sidecache[keyB] = E.side_values(gBg, L0, Mb, self.q)
        As, Ai = self.sidecache[keyA]; vBg, iBg = self.sidecache[keyB]
        keyD = ('dir', L0, tuple(gA), tuple(gBg), Mb)   # side B is part of the key: nodes with a different zero count share gA but not gB
        sh = max(0, Mb.bit_length() - DB)
        if keyD not in self.sidecache:
            A64 = np.ascontiguousarray(As.astype(np.uint64)); dirr = np.zeros((1 << DB) + 1, dtype=np.int64)
            LIB.build_dir(ptr(A64), len(A64), sh, DB, ptr(dirr))
            ob = np.argsort(vBg, kind='stable'); B64 = np.ascontiguousarray(vBg[ob].astype(np.uint64))
            self.sidecache[keyD] = (A64, dirr, ob, B64)
        A64, dirr, ob, B64 = self.sidecache[keyD]
        pwb = [pow(self.q, d, Mb) for d in range(L0)]
        used = set(p['G'] for p in bp)
        lens = {L: [p for p in self.pool if L % p['d'] == 0 and p['G'] not in used and math.gcd(p['G'], self.c) == 1] for L in self.stages}
        coeffs = np.array(sum([[cf] * cnt for cf, cnt in gA + gB], []), dtype=object)
        tg = []
        for n0, Mn in cls_list:
            r, m = 0, 1
            for p in bp:
                t = (self.c * pow(2, (n0 + self.kap) % p['o2'], p['G']) - self.Kmod(fixed, const, p['G'])) % p['G']
                r = r + m * ((t - r) * pow(m, -1, p['G']) % p['G']); m *= p['G']
            qJ = 2 ** self.J; t = (-self.Kmod(fixed, const, qJ)) % qJ
            r = r + m * ((t - r) * pow(m, -1, qJ) % qJ); m *= qJ
            tg.append(r % m)
        shifts = np.array([(t - pwb[d]) % Mb for t in tg for d in range(L0)], dtype=np.uint64)
        MAXO = 1 << 24; os_ = np.zeros(MAXO, dtype=np.int64); ob_ = np.zeros(MAXO, dtype=np.int64); ol_ = np.zeros(MAXO, dtype=np.int64); oc_ = np.zeros(MAXO, dtype=np.int64)
        t0 = time.time()
        n = LIB.join(ptr(A64), len(A64), ptr(dirr), sh, ptr(B64), len(B64), Mb, ptr(shifts), len(shifts), ptr(os_), ptr(ob_), ptr(ol_), ptr(oc_), MAXO)
        st['t_join'] = round(time.time() - t0, 1)
        assert n <= MAXO, 'too many base hits for the output buffer'
        recs = {}
        for q, b, l, c in zip(os_[:n].tolist(), ob[ob_[:n]].tolist(), ol_[:n].tolist(), oc_[:n].tolist()): recs.setdefault(q, []).append((b, l, c))
        for ci, (n0, Mn) in enumerate(cls_list):
            st['classes'] += 1; final = []
            for d in range(L0):
                rr = recs.get(ci * L0 + d)
                if not rr: continue
                rr.sort()
                hit = np.array([x[0] for x in rr], dtype=np.int64); lo = np.array([x[1] for x in rr], dtype=np.int64); c = np.array([x[2] for x in rr], dtype=np.int64)
                tot = int(c.sum()); st['base'] += tot
                bidx = np.repeat(hit, c); aidx = np.repeat(lo, c) + (np.arange(tot) - np.repeat(np.cumsum(c) - c, c))
                for s0 in range(0, tot, SE.ROWS):
                    S = np.concatenate([Ai[aidx[s0:s0 + SE.ROWS]], iBg[bidx[s0:s0 + SE.ROWS]], np.full((min(SE.ROWS, tot - s0), 1), d, dtype=np.int64)], axis=1)
                    S = self.filter(S, coeffs, lens[L0], fixed, const, n0, Mn, L0, st)
                    if len(S): final.extend(self.descend(S, 1, coeffs, lens, fixed, const, n0, Mn, st, nfree))
            if final:
                S = np.concatenate(final); st['nalive'] += len(S); alive_list.append((n0, S[:5].tolist()))
                if not want: break
        return dict(alive=bool(alive_list), survivors=alive_list[:3], **st)
_CE = {}
def leng(c=1):
    if c not in _CE: _CE[c] = CEngine(q=3, kap=1, stages=(48, 144, 432), J=6, A=7, c=c)
    return _CE[c]
def node(k, Ez, c=1):
    T = sum(3 ** i for i in range(k + 1) if i not in Ez) * pow(c, -1, 3 ** (k + 1)); n_res, n_mod = E.dlog2_mod_qpow(T, 3, k)
    r = O.S - len(Ez); h = (r + 1) // 2; g = r - h
    groups = [(-2, h), (-2, g), (1, 1)]
    return leng(c).run([(-2, z) for z in Ez], -1, groups, ([(-2, h)], [(-2, g), (1, 1)]), n_res, n_mod)
def fmt(r): return dict(alive=r['alive'], base=r['base'], nalive=r.get('nalive', 0), classes=r['classes'], killed={str(a): b for a, b in r['killed'].items()}, t_join=r.get('t_join'))
if __name__ == '__main__':
    mode, tag = sys.argv[1], sys.argv[2]; out = []; T0 = time.time()
    def say(s):
        print(s, flush=True); out.append(s); open(os.path.join(RAW, f'{tag}.txt'), 'w').write('\n'.join(out) + '\n')
    say(f'# co-weight s = {O.S}, EFOLD {O.EFOLD}, leaf engine stages (48, 144, 432), J 6, A 7, C join (directory {DB} bits); ROWS {SE.ROWS}')
    if mode == 'REG':
        k = int(sys.argv[3]); Ez = [int(x) for x in sys.argv[4].split(',')]; t = time.time(); r = node(k, tuple(Ez))
        say(json.dumps(dict(k=k, E=Ez, **fmt(r), t=round(time.time() - t, 1))))
    elif mode == 'PLANT':
        S = O.S
        for seed in [int(x) for x in sys.argv[3].split(',')]:
            rnd = random.Random(399 + seed); lo = 2 if seed <= 3 else 14
            while True:
                D = rnd.randint(lo + S + 2, lo + S + 30); Z = sorted(rnd.sample(range(lo, D), S))
                X = 3 ** D - 1 - 2 * sum(3 ** z for z in Z); v = E.vp(X, 2)
                if v >= 6 and Z[0] <= O.EFOLD: break
            c = X >> v; nn = v - 1; j = Z[0]
            assert c * 2 ** (nn + 1) + 1 + 2 * sum(3 ** z for z in Z) == 3 ** D and c > 1
            t = time.time(); r = node(j, (j,), c=c)
            say(f'plant {seed}: c = {c}, n = {nn}, D = {D}, zeros {Z}; leaf ({j}, [{j}]): {"ALIVE" if r["alive"] else "DEAD"} base {r["base"]} nalive {r["nalive"]} [{time.time() - t:.1f}s, join {r["t_join"]}s]')
    elif mode == 'SWEEP':
        dl = float(sys.argv[3]); rows = []
        for j in [int(x) for x in sys.argv[4].split(',')]:
            if time.time() - T0 > dl: say(f'DEADLINE before leaf {j}'); break
            t = time.time(); r = node(j, (j,)); row = dict(j=j, **fmt(r), t=round(time.time() - t, 1)); rows.append(row)
            say(f'  leaf ({j}, [{j}]): {"ALIVE" if r["alive"] else "dead"} base {r["base"]} classes {r["classes"]} kills {row["killed"]} [{row["t"]}s, join {row["t_join"]}s]  ({time.time() - T0:.0f}s)')
        say(f'DONE: {len(rows)} leaves finished ({sum(not r["alive"] for r in rows)} dead, {sum(r["alive"] for r in rows)} alive)  [{time.time() - T0:.0f}s]')
        json.dump(rows, open(os.path.join(RAW, f'{tag}.json'), 'w'), indent=1)
    elif mode == 'SUBTREE':
        # breadth-first below one alive node, children (k+1, Ez) and (k+1, Ez + (k+1,)) as in 399's TREE, sequential, until the deadline.
        # The padded-spine shortcut of 399 is only defined for S <= 11; at S = 12 no spine shortcut is used (every node is searched).
        O.SPINE.setdefault(O.S, ())
        dl = float(sys.argv[3]); k0 = int(sys.argv[4]); E0 = tuple(int(x) for x in sys.argv[5].split(','))
        level = [(k0 + 1, E0)] + ([(k0 + 1, E0 + (k0 + 1,))] if len(E0) < O.S else []); rows = []; openl = []; stop = False
        while level and not stop:
            nxt = []
            for k, Ez in level:
                if time.time() - T0 > dl: say(f'DEADLINE before node ({k}, {list(Ez)})'); stop = True; openl.append((k, list(Ez))); continue
                t = time.time(); r = node(k, Ez); row = dict(k=k, E=list(Ez), **fmt(r), t=round(time.time() - t, 1)); rows.append(row)
                say(f'  node ({k}, {list(Ez)}): {"ALIVE" if r["alive"] else "dead"} base {r["base"]} classes {r["classes"]} kills {row["killed"]} [{row["t"]}s]  ({time.time() - T0:.0f}s)')
                if r['alive']:
                    nxt.append((k + 1, Ez))
                    if len(Ez) < O.S: nxt.append((k + 1, Ez + (k + 1,)))
            level = nxt
        openl += [(k, list(Ez)) for k, Ez in level] if stop or level else []
        say(f'DONE SUBTREE: {sum(not r["alive"] for r in rows)} dead, {sum(r["alive"] for r in rows)} alive, open frontier {len(openl)}  [{time.time() - T0:.0f}s]')
        json.dump(dict(rows=rows, open=openl), open(os.path.join(RAW, f'{tag}.json'), 'w'), indent=1)
