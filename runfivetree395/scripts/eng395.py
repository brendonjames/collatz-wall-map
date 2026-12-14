#!/usr/bin/env python3
"""eng395.py -- Build 395 engine: Build 324/363's run-count sieve (eng363.Engine: classes, base primes, cosets, the exact base
meet-in-the-middle at L_0) with every later stage handed to the C lifting kernel r5tree395 (depth-first, one pivot-lens
meet-in-the-middle per lift, independent re-check of every full survivor).  Stage lens lists: stage 0 = all non-base primes with
q-clock | L_0; stage s > 0 = the NEW primes (q-clock | L_s, not | L_(s-1)) plus the 2-adic lens 2^J_s when it deepens
(J_s = largest J with 2^(J-2) | L_s; the left side c 2^(n+kap) is 0 mod 2^J_s for the large n in question)."""
import sys, os, math, subprocess, tempfile, struct
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/runfive363/scripts')
import numpy as np
import eng363 as E
KERNEL = os.environ.get('R5KERNEL', '/tmp/w395/r5tree395')
TMP = os.environ.get('R5TMP', '/tmp/w395/spec')
os.makedirs(TMP, exist_ok=True)

def jmax(q, L):
    if q != 3: return 0
    J = 2
    while L % 2 ** (J + 1 - 2) == 0: J += 1
    return J

class Engine395(E.Engine):
    def __init__(self, *a, **k):
        self.cap_base = k.pop('cap_base', 10 ** 6)
        super().__init__(*a, **k)
    def run(self, fixed, const, groups, split, n_res, n_mod, log=None, cap=None, want=False):
        cap = cap or self.cap_base
        q = self.q; L0 = self.stages[0]; nfree = sum(c for _, c in groups)
        st = dict(classes=0, base=0, killed={}, nalive=0, overflow=False, reach=[], kernel_calls=0)
        cls_list = self.classes(n_res, n_mod); Mn = cls_list[0][1]
        bp = self.base_primes(L0, Mn); Mb = 2 ** self.J
        for p in bp: Mb *= p['G']
        st['base_bits'] = round(math.log2(Mb), 1); st['base_primes'] = [p['G'] for p in bp]
        gA, gB = split
        keyA = (L0, tuple(gA), Mb); keyB = (L0, tuple(gB), Mb)
        if keyA not in self.sidecache:
            vA, iA = E.side_values(gA, L0, Mb, q); o = np.argsort(vA, kind='stable'); self.sidecache[keyA] = (vA[o], iA[o])
        if keyB not in self.sidecache: self.sidecache[keyB] = E.side_values(gB, L0, Mb, q)
        As, Ai = self.sidecache[keyA]; vB, iB = self.sidecache[keyB]
        used = set(p['G'] for p in bp)
        coeffs = sum([[cf] * cnt for cf, cnt in gA + gB], [])
        alive_list = []
        for n0, Mn in cls_list:
            st['classes'] += 1
            r, m = 0, 1
            for p in bp:
                t = (self.c * pow(2, (n0 + self.kap) % p['o2'], p['G']) - self.Kmod(fixed, const, p['G'])) % p['G']
                r = r + m * ((t - r) * pow(m, -1, p['G']) % p['G']); m *= p['G']
            qJ = 2 ** self.J; t = (-self.Kmod(fixed, const, qJ)) % qJ
            r = r + m * ((t - r) * pow(m, -1, qJ) % qJ); m *= qJ
            tgt = r % m
            qv = (tgt - vB) % Mb
            lo = np.searchsorted(As, qv, 'left'); hi = np.searchsorted(As, qv, 'right')
            cnt = hi - lo; tot = int(cnt.sum())
            if tot > cap: st['overflow'] = True; return dict(alive=True, **st)
            st['base'] += tot
            if tot == 0: continue
            hb = np.nonzero(cnt)[0]
            ai = np.concatenate([np.arange(lo[b], hi[b]) for b in hb])
            bi = np.repeat(hb, cnt[hb])
            S = np.concatenate([Ai[ai], iB[bi]], axis=1).astype(np.int64)
            res = self.kernel(S, coeffs, fixed, const, n0, Mn, used, want)
            st['kernel_calls'] += 1; st['reach'].append(res['reach'])
            if res['recheck_bad']: st.setdefault('recheck_bad', 0); st['recheck_bad'] += res['recheck_bad']
            if res['alive']:
                st['nalive'] += res['count']; alive_list.append((n0, res['first']))
                if not want: break
        return dict(alive=bool(alive_list), survivors=alive_list[:3], **st)
    def stage_lenses(self, fixed, const, n0, Mn, used):
        q = self.q; out = []; prevL = None; prevJ = self.J
        for L in self.stages:
            ls = []
            for p in self.pool:
                if L % p['d'] or p['G'] in used or math.gcd(p['G'], self.c) != 1: continue
                if prevL is not None and prevL % p['d'] == 0: continue          # already checked at an earlier stage
                kind = self.coset(p, n0, Mn); G = p['G']
                ent = dict(G=G, K=self.Kmod(fixed, const, G), isnew=int(prevL is None or prevL % p['d'] != 0),
                           pw=[pow(q, e, G) for e in range(L)])
                if kind[0] == 'tab': ent.update(kind=0, el=[int(x) for x in kind[1]])
                else: ent.update(kind=1, inv=int(kind[1]), size=int(kind[2]))
                ls.append(ent)
            J = jmax(q, L)
            if J > prevJ:
                G = 2 ** J; ls.append(dict(G=G, K=self.Kmod(fixed, const, G), isnew=1, pw=[pow(q, e, G) for e in range(L)], kind=0, el=[0]))
                prevJ = J
            ls.sort(key=lambda d: (len(d['el']) / d['G']) if d['kind'] == 0 else d['size'] / d['G'])
            out.append((L, ls)); prevL = L
        return out
    def kernel(self, S, coeffs, fixed, const, n0, Mn, used, want):
        stl = self.stage_lenses(fixed, const, n0, Mn, used)
        buf = [self.q, len(coeffs), len(stl), int(bool(want)), 10 ** 7] + list(coeffs)
        for L, ls in stl:
            buf += [L, len(ls)]
            for d in ls:
                buf += [d['G'], d['K'], d['kind'], d['isnew']] + d['pw']
                if d['kind'] == 0: buf += [len(d['el'])] + d['el']
                else: buf += [d['inv'], d['size']]
        arr = np.array(buf, dtype=np.int64)
        fd, path = tempfile.mkstemp(dir=TMP, suffix='.bin'); os.close(fd)
        with open(path, 'wb') as f: arr.tofile(f); np.array([len(S)], dtype=np.int64).tofile(f); S.astype(np.int64).tofile(f)
        out = subprocess.run([KERNEL, path], capture_output=True, text=True).stdout.strip()
        os.remove(path)
        tok = out.split()
        alive = tok[0] == 'ALIVE'; count = int(tok[1]); first = None
        i = 2
        if i < len(tok) and tok[i].startswith('['): first = [int(x) for x in tok[i].strip('[]').split(',')]; i += 1
        rb = int(tok[tok.index('recheck_bad') + 1]); reach = [int(x) for x in tok[tok.index('reach') + 1:]]
        return dict(alive=alive, count=count, first=first, recheck_bad=rb, reach=reach)
