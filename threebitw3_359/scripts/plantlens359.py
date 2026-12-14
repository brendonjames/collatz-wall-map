#!/usr/bin/env python3
"""Planted large-k controls for the fixed-j lens: C = 2^k - (3^a + 3^b + 3^c) with k = 97 (and 151); the lens must report the plant."""
import sys
sys.path.insert(0, '/mnt/project-files/twobit318/scripts')
import lens318 as L
for k, E in ((97, (3, 40, 61)), (97, (0, 11, 59)), (151, (5, 77, 94))):
    C = 2 ** k - sum(3 ** e for e in E)
    Lz = L.Lens(C, 3, 6, log=lambda s: None); r = Lz.run(2, max(E) + 2, 600)
    print(f"plant 2^{k} = C + 3^{E[0]} + 3^{E[1]} + 3^{E[2]}: lens solutions {r['sols']}, open {len(r['open'])} -> {'FOUND' if (k, list(E)) in [(a, b) for a, b in r['sols']] else 'MISSED (BUG)'}")
