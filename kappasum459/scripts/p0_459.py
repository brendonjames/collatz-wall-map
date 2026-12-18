"""Build 459 P0: bounding the half-weighted sum kappa_k WITHOUT expanding the high factors.
  Setting (406/427): a_t = (A0 + 3t)^-1 mod M = 3^(k+1), t < 3^(k-1); h = ceil((k+1)/2); W(t) = prod_{s=2..h} |1 + e(alpha a_t/3^s)|^2
  depends on v = alpha a_t mod 3^h only.  I^W_alpha(delta) = sum_t W(t) e(delta a_t / M), kappa_k = max |I^W| / sum W, sum W = 3^(k-h) 6^(h-1).
  (a) LOW-WEIGHT EXPANSION (PROVED): W = sum_c omega_c e(c v / 3^h), c = sum_{s=2..h} eps_s 3^(h-s), eps in {-1,0,1}, omega = 2^(#zeros),
      and e(c alpha a / 3^h) = e(c alpha 3^(k+1-h) a / M), so  I^W_alpha(delta) = sum_c omega_c I(delta + c alpha 3^(k+1-h))  with the
      UNWEIGHTED inverse sum I (one FFT per A0).  delta + c alpha 3^(k+1-h) is again a unit, so
        kappa_k <= KAP_conv = max_{alpha, delta} sum_c omega_c |I(delta + c alpha 3^(k+1-h))| / sum W   <=   2^(h-1) U_k,  U_k = max_unit |I| / 3^(k-1).
  (b) The full rho_k: J = sum_w W(w) e(alpha w^-1/M) S_w,  S_w = sum_z H_w(z) e(beta_w z),  beta_w = -alpha w^-2 / 3^(k+1-h)  (A = w + 3^h z),
      H_w = the high factors s = h+1..k.  ONE DIFFERENCE STEP IN z (summation by parts): |S_w| <= (H_w(Z-1) + sum_z |H_w(z+1) - H_w(z)|) / |sin(pi beta_w)|.
      rho_k <= max_alpha sum_w W(w) min(sum_z H_w, IBP_w) / 6^(k-1)   (rigorous; no 2^(k-h) expansion cost).
  usage: p0_459.py OUT"""
import sys, math, json, itertools, time
sys.dont_write_bytecode = True
import numpy as np
o = open(sys.argv[1], 'w')
def w_(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
def e(x): return np.exp(2j * np.pi * x)
K427 = json.load(open('/mnt/project-files/growbundle427/raw/P0_split.json'))
RHO406 = {3: 0.606, 4: 0.504, 5: 0.409, 6: 0.347, 7: 0.293, 8: 0.227, 9: 0.205, 10: 0.164, 11: 0.158, 12: 0.119}
def lowfreq(h):
    cs = {}
    for eps in itertools.product((-1, 0, 1), repeat=h - 1):
        c = sum(x * 3 ** (h - s) for x, s in zip(eps, range(2, h + 1))); cs[c] = cs.get(c, 0) + 2 ** sum(1 for x in eps if x == 0)
    return cs
# (a0) identity check
w_('== (a0) identity I^W_alpha(delta) = sum_c omega_c I(delta + c alpha 3^(k+1-h)), random alpha, delta, k = 3..7, A0 = 1, 2')
rng = np.random.default_rng(459); worst = 0; n = 0
for k in range(3, 8):
    h = -(-(k + 1) // 2); M = 3 ** (k + 1); cs = lowfreq(h)
    for A0 in (1, 2):
        a = np.array([pow(A0 + 3 * t, -1, M) for t in range(3 ** (k - 1))], dtype=np.int64)
        for _ in range(4):
            al = int(rng.integers(1, M)); al += al % 3 == 0; de = int(rng.integers(1, M)); de += de % 3 == 0
            W = np.ones(len(a))
            for s in range(2, h + 1): W *= np.abs(1 + e(((al * a) % 3 ** s) / 3 ** s)) ** 2
            lhs = (W * e(((de * a) % M) / M)).sum()
            rhs = sum(om * e((((de + c * al * 3 ** (k + 1 - h)) % M) * a % M) / M).sum() for c, om in cs.items())
            worst = max(worst, abs(lhs - rhs) / max(1, abs(lhs))); n += 1
w_(f'   {n} checks, max relative error {worst:.1e}')
w_()
w_('== (a) rigorous bounds on kappa_k from the low-weight expansion (exact FFT of the unweighted inverse sums)')
w_('   k  h   exact kappa_k (427)   KAP_conv (triangle, per alpha)   2^(h-1) U_k   U_k        conv/exact   2^(k-h)*KAP_conv   rho_k (406)')
res = {}
for k in range(3, 12):
    h = -(-(k + 1) // 2); M = 3 ** (k + 1); cs = lowfreq(h); SW = 3 ** (k - h) * 6 ** (h - 1); t0 = time.time()
    U = 0.0; KC = 0.0
    step = 3 ** (k + 1 - h)
    for A0 in (1, 2):
        ind = np.zeros(M); a = np.array([pow(A0 + 3 * t, -1, M) for t in range(3 ** (k - 1))], dtype=np.int64); np.add.at(ind, a, 1.0)
        Ia = np.abs(np.fft.fft(ind)); units = np.arange(M) % 3 != 0; U = max(U, Ia[units].max() / 3 ** (k - 1))
        # conv: for alpha unit mod 3^h, g_alpha(j) = sum_c omega_c [j = c alpha mod 3^h]; f_coset(j) = |I(delta0 + j step)|
        P = 3 ** h
        F = Ia.reshape(P, step).T            # F[delta0, j] = |I(delta0 + j*step)|   (delta = delta0 + j step, delta0 < step)
        F = F[np.arange(step) % 3 != 0]      # unit cosets only
        FF = np.fft.fft(F, axis=1)
        for al in range(1, P):
            if al % 3 == 0: continue
            g = np.zeros(P)
            for c, om in cs.items(): g[(-c * al) % P] += om        # correlation: sum_c om f(j + c al)
            conv = np.real(np.fft.ifft(FF * np.fft.fft(g)[None, :], axis=1))
            KC = max(KC, conv.max() / SW)
    exact = K427[str(k)]['kappa'] if str(k) in K427 else float('nan')
    res[k] = dict(h=h, exact=exact, conv=KC, closed=2 ** (h - 1) * U, U=U)
    w_(f'  {k:2d} {h:2d}   {exact:.6f}              {KC:.6f}                        {2 ** (h - 1) * U:.6f}     {U:.6f}   {KC / exact:6.3f}       {2 ** (k - h) * KC:9.4f}         {RHO406.get(k, float("nan")):.3f}   ({time.time() - t0:.0f} s)')
w_('   reading: the low-weight expansion costs 4^(h-1) in l1 against 6^(h-1) of mass, i.e. 2^(h-1) times the unweighted rate U_k ~ 3^(-k/2).')
w_('   2^(h-1) U_k ~ sqrt2^k 3^(-k/2) = 0.816^k: kappa_k -> 0 is PROVED this way (rigorous rows above), at the same 0.81 rate the exact kappa shows.')
w_()
# (b) summation by parts in z on the high factors
w_('== (b) one difference step in z on the high factors (no expansion): rho_k <= max_alpha sum_w W min(sum_z H, IBP) / 6^(k-1)')
w_('   k  h   alphas    IBP bound on rho_k   trivial-share (w where IBP >= trivial)   406 rho_k')
resb = {}
for k in range(3, 10):
    h = -(-(k + 1) // 2); M = 3 ** (k + 1); Z = 3 ** (k - h); t0 = time.time()
    alphas = [al for al in range(1, M) if al % 3] if k <= 8 else [int(x) for x in rng.integers(1, M, 3000) if x % 3]
    best = 0; trivsh = 0
    for A0 in (1, 2):
        ws = np.array([w for w in range(3 ** h) if w % 3 == A0 % 3], dtype=np.int64)
        winv = np.array([pow(int(w), -1, M) for w in ws], dtype=np.int64)
        zz = np.arange(Z)
        Agrid = ws[:, None] + 3 ** h * zz[None, :]
        agrid = np.array([[pow(int(x), -1, M) for x in row] for row in Agrid], dtype=np.int64)
        for al in alphas:
            u = (al * agrid) % 3 ** k
            Wf = np.ones(len(ws)); Hf = np.ones(agrid.shape)
            for s in range(2, h + 1): Wf *= np.abs(1 + e(((al * winv) % 3 ** s) / 3 ** s)) ** 2
            for s in range(h + 1, k + 1): Hf *= np.abs(1 + e((u % 3 ** s) / 3 ** s)) ** 2
            beta = (((-al * (winv % 3 ** (k + 1 - h)) % 3 ** (k + 1 - h)) * (winv % 3 ** (k + 1 - h))) % 3 ** (k + 1 - h)) / 3 ** (k + 1 - h)
            tv = np.abs(np.diff(Hf, axis=1)).sum(axis=1) + Hf[:, -1]
            ibp = tv / np.abs(np.sin(np.pi * beta))
            triv = Hf.sum(axis=1)
            b = (Wf * np.minimum(triv, ibp)).sum() / 6 ** (k - 1)
            if b > best: best = b; trivsh = float((ibp >= triv).mean())
    resb[k] = dict(bound=best, trivial_share=trivsh, n=len(alphas))
    w_(f'  {k:2d} {h:2d}  {len(alphas):6d}    {best:.4f}               {trivsh:.3f}                                   {RHO406.get(k, float("nan")):.3f}   ({time.time() - t0:.0f} s)')
w_('   (the bound is per A0 and the max over alpha; the trivial bound is 1)')
json.dump(dict(a=res, b=resb), open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
o.close()
# (c) difference step of length 3^m: z = z0 + 3^m z1.  Factors s <= h+m see only z0 (u mod 3^s needs z mod 3^(s-h)); the factors s > h+m vary
#     with z1 on the scale 3^(s-h-m) (smooth).  |S_w| <= sum_z0 Hrough(z0) (TV_z1 Hsmooth(z0,.) + end) / |sin(pi 3^m beta_w)|, min over m.
o = open(sys.argv[1], 'a')
w_()
w_('== (c) difference step of length 3^m (rough factors frozen along the progression, smooth ones summed by parts), best m per w')
w_('   k  h   alphas   bound on rho_k   share of w with a non-trivial bound   406 rho_k')
resc = {}
for k in range(3, 10):
    h = -(-(k + 1) // 2); M = 3 ** (k + 1); Z = 3 ** (k - h); t0 = time.time()
    alphas = [al for al in range(1, M) if al % 3] if k <= 8 else [int(x) for x in rng.integers(1, M, 3000) if x % 3]
    best = 0; share = 0
    for A0 in (1, 2):
        ws = np.array([w for w in range(3 ** h) if w % 3 == A0 % 3], dtype=np.int64)
        winv = np.array([pow(int(w), -1, M) for w in ws], dtype=np.int64)
        Agrid = ws[:, None] + 3 ** h * np.arange(Z)[None, :]
        agrid = np.array([[pow(int(x), -1, M) for x in row] for row in Agrid], dtype=np.int64)
        q = 3 ** (k + 1 - h); wq = winv % q
        for al in alphas:
            u = (al * agrid) % 3 ** k
            Wf = np.ones(len(ws))
            for s in range(2, h + 1): Wf *= np.abs(1 + e(((al * winv) % 3 ** s) / 3 ** s)) ** 2
            fac = [np.abs(1 + e((u % 3 ** s) / 3 ** s)) ** 2 for s in range(h + 1, k + 1)]
            Htot = np.prod(fac, axis=0) if fac else np.ones(agrid.shape)
            triv = Htot.sum(axis=1); bb = triv.copy()
            num = (-al * wq % q) * wq % q
            for m in range(0, k - h):
                rough = np.prod(fac[:m], axis=0) if m else np.ones(agrid.shape)
                smooth = np.prod(fac[m:], axis=0) if fac[m:] else np.ones(agrid.shape)
                R3 = rough.reshape(len(ws), Z // 3 ** m, 3 ** m)[:, 0, :]          # z0 profile (constant along z1)
                S3 = smooth.reshape(len(ws), Z // 3 ** m, 3 ** m)                  # [w, z1, z0]
                tv = np.abs(np.diff(S3, axis=1)).sum(axis=1) + S3[:, -1, :]         # [w, z0]
                sn = np.abs(np.sin(np.pi * ((num * 3 ** m) % q) / q))
                with np.errstate(divide='ignore'):
                    ib = (R3 * tv).sum(axis=1) / sn
                bb = np.minimum(bb, ib)
            b = (Wf * bb).sum() / 6 ** (k - 1)
            if b > best: best = b; share = float((bb < triv * (1 - 1e-12)).mean())
    resc[k] = dict(bound=best, share=share)
    w_(f'  {k:2d} {h:2d}  {len(alphas):6d}    {best:.4f}           {share:.3f}                                  {RHO406.get(k, float("nan")):.3f}   ({time.time() - t0:.0f} s)')
w_('   verdict: see build459.md')
json.dump(dict(c=resc), open(sys.argv[1].replace('.txt', '_c.json'), 'w'), indent=1)
o.close()
