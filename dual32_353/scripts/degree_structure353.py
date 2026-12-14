import sys, itertools, importlib.util, numpy as np
spec = importlib.util.spec_from_file_location("m", "/tmp/b353/dual32_353.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for pr, base_r, k_range in ((3, 2, range(1, 8)), (5, 4, range(1, 5))):
    for k in k_range:
        M = pr ** (k + 1); vals = {}
        for r0 in range(base_r):
            for a in itertools.product(range(pr), repeat=k):
                n = r0 + base_r * sum(a[j] * pr ** j for j in range(k))
                vals[(r0,) + a] = (pow(2, n, M) // pr ** k) % pr
        deg, A = m.f3_degree(vals, [list(range(base_r))] + [list(range(pr))] * k, pr)
        nz = np.argwhere(A % pr != 0)
        pervar = nz.max(axis=0).tolist()
        tops = [tuple(r) for r in nz if r.sum() == deg]
        print(f"p={pr} k={k}: deg {deg}; max exponent per variable (r0, a0..a_k-1) {pervar}; top monomials {tops[:4]}{'...' if len(tops)>4 else ''} ({len(tops)})")
