"""Build 399 E2: split-table co-weight engine.
Same exact problem and the same lenses as Build 324's engine (imported read-only), with two changes to run():
  (1) side B = [(-2, g)] x top-D (1, 1) is never built whole: it is streamed as L0 buckets, one per top residue d,
      each bucket = the g-multiset table shifted by 3^d (mod Mb).  Peak side memory drops by a factor L0.
  (2) base survivors are built vectorised (no python row list), stage-0 lensed per bucket, and lifted in chunks
      so that chunk x f^nfree <= ROWS rows; every chunk is a complete sub-enumeration, so counts add exactly.
The per-row fate (which prime kills it, at which stage) is identical to the unsplit run because filter() is applied
to every row with the same prime order; only the bookkeeping of WHEN rows are processed changes.
No overflow cap (the unsplit engine bails out at 10^6 base rows per class; we never need to)."""
import sys, math, itertools
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/axes324/scripts')
import eng324 as E

ROWS = 3 * 10 ** 6

class SplitEngine(E.Engine):
    def run(self, fixed, const, groups, split, n_res, n_mod, log=None, cap=None, want=False):
        L0 = self.stages[0]; nfree = sum(c for _, c in groups)
        st = dict(classes=0, base=0, killed={}, nalive=0, overflow=False)
        alive_list = []
        cls_list = self.classes(n_res, n_mod); Mn = cls_list[0][1]
        bp = self.base_primes(L0, Mn)
        Mb = 2 ** self.J
        for p in bp: Mb *= p['G']
        st['base_bits'] = round(math.log2(Mb), 1); st['base_primes'] = [p['G'] for p in bp]
        gA, gB = split
        assert gB[-1] == (1, 1), 'split engine streams the top-D group'
        gBg = gB[:-1]
        keyA = ('A', L0, tuple(gA), Mb); keyB = ('Bg', L0, tuple(gBg), Mb)
        if keyA not in self.sidecache:
            vA, iA = E.side_values(gA, L0, Mb, self.q); o = np.argsort(vA, kind='stable')
            self.sidecache[keyA] = (vA[o], iA[o])
        if keyB not in self.sidecache:
            self.sidecache[keyB] = E.side_values(gBg, L0, Mb, self.q)
        As, Ai = self.sidecache[keyA]; vBg, iBg = self.sidecache[keyB]
        pwb = [pow(self.q, d, Mb) for d in range(L0)]
        used = set(p['G'] for p in bp)
        lens = {L: [p for p in self.pool if L % p['d'] == 0 and p['G'] not in used and math.gcd(p['G'], self.c) == 1] for L in self.stages}
        coeffs = np.array(sum([[cf] * cnt for cf, cnt in gA + gB], []), dtype=object)
        for n0, Mn in cls_list:
            st['classes'] += 1
            r, m = 0, 1
            for p in bp:
                t = (self.c * pow(2, (n0 + self.kap) % p['o2'], p['G']) - self.Kmod(fixed, const, p['G'])) % p['G']
                r = r + m * ((t - r) * pow(m, -1, p['G']) % p['G']); m *= p['G']
            qJ = 2 ** self.J; t = (-self.Kmod(fixed, const, qJ)) % qJ
            r = r + m * ((t - r) * pow(m, -1, qJ) % qJ); m *= qJ
            tgt = r % m
            final = []
            for d in range(L0):
                qv = (tgt - vBg - pwb[d]) % Mb
                lo = np.searchsorted(As, qv, 'left'); hi = np.searchsorted(As, qv, 'right')
                cnt = hi - lo; hit = np.nonzero(cnt)[0]
                if len(hit) == 0: continue
                c = cnt[hit]; tot = int(c.sum()); st['base'] += tot
                bidx = np.repeat(hit, c)
                aidx = np.repeat(lo[hit], c) + (np.arange(tot) - np.repeat(np.cumsum(c) - c, c))
                for s0 in range(0, tot, ROWS):
                    S = np.concatenate([Ai[aidx[s0:s0 + ROWS]], iBg[bidx[s0:s0 + ROWS]],
                                        np.full((min(ROWS, tot - s0), 1), d, dtype=np.int64)], axis=1)
                    S = self.filter(S, coeffs, lens[L0], fixed, const, n0, Mn, L0, st)
                    if len(S): final.extend(self.descend(S, 1, coeffs, lens, fixed, const, n0, Mn, st, nfree))
            if final:
                S = np.concatenate(final)
                st['nalive'] += len(S); alive_list.append((n0, S[:5].tolist()))
                if not want: break
        return dict(alive=bool(alive_list), survivors=alive_list[:3], **st)

    def descend(self, S, i, coeffs, lens, fixed, const, n0, Mn, st, nfree):
        """S survived stage i-1; lift through stages i.. in chunks; return list of final survivor arrays."""
        if i == len(self.stages): return [S]
        prevL, L = self.stages[i - 1], self.stages[i]; f = L // prevL
        grid = np.array(list(itertools.product(range(f), repeat=nfree)), dtype=np.int64).reshape(-1, nfree) * prevL
        per = max(1, ROWS // len(grid)); out = []
        for s0 in range(0, len(S), per):
            T = (S[s0:s0 + per, None, :] + grid[None, :, :]).reshape(-1, nfree)
            T = self.filter(T, coeffs, lens[L], fixed, const, n0, Mn, L, st)
            if len(T): out.extend(self.descend(T, i + 1, coeffs, lens, fixed, const, n0, Mn, st, nfree))
        return out
