# Build MASTER_BRIEF_278_360.md from MASTER_BRIEF_278_356.md (kept unchanged).
import re,sys,os
H='/mnt/project-files/harness294/'
src=open(H+'MASTER_BRIEF_278_356.md').read()
R='/mnt/project-files/rationaltube360/raw/'
def e1(d):
    f=R+f'E1_c0_d{d}_u192.txt'
    if not os.path.exists(f): return None
    t=open(f).read(); m=re.search(r'Tmax (\d+) overflow (\d+)',t); c=re.search(r'champion (\d+)',t); w=re.search(r'wall (\d+)',t)
    if not (m and c and w): return None
    return int(m.group(1)),int(m.group(2)),int(c.group(1)),int(w.group(1))
E={d:e1(d) for d in (16,17,18)}
top=max(d for d in E if E[d]); hi=10**top
recs='; '.join(f'decade {d}: T_max {E[d][0]} at {E[d][2]}' for d in sorted(E) if E[d])
def sub(old,new,count=1):
    global src
    assert src.count(old)>=1, old[:60]
    src=src.replace(old,new,count)
sub('# Campaign document: Builds 278–356, the 79-build campaign','# Campaign document: Builds 278–360, the 83-build campaign')
sub("and `skewgibbs355/build355.md`.","and `skewgibbs355/build355.md`; 356 is carried from `MASTER_BRIEF_278_356.md`, and 357–360 are read from `twobit69_357/build357.md`, `multibinge358/build358.md`, `threebitw3_359/build359.md` and `rationaltube360/build360.md`.")
sub("This file supersedes `MASTER_BRIEF_278_345.md`,","This file supersedes `MASTER_BRIEF_278_356.md`, `MASTER_BRIEF_278_345.md`,")
sub("339, 345 and 356.)","339, 345, 356 and 360.)")
b356="this brief. No wall moved."
i=src.index(b356)+len(b356)
new=f"""
- Build 357 ran the two-bit #406 problem 2ⁱ + 2ʲ = Σ 3ᵃ by trit weight: **weight 6 is empty for every (i, j)** (i ≥ 9 here, i ≤ 300 in 331) and **weight 9 is empty everywhere** (COMPUTER-ASSISTED + PROVED); weight 8 has an empty tail for i ≥ 7 but two digit-2 ghost families block the main side (OPEN).
- Build 358 put the pure cone 3ᵁ ≥ 2^(K_b) on B₃,₂ binges: **L_cone(25) = 72, B_cone(25) = 20** against M₁(25) = 34 (COMPUTER-ASSISTED, 26.7·10⁹ nodes); the coin-model saddle l/K = 4.2553 and depth saddle 0.18383 reproduce 316 (MEASURED); B₅ cone to K = 13 gives L = 229, B = 62; without the cone the multi-binge meter is unbounded (PROVED by witness).
- Build 359 **closed the three-bit, weight-3 identity 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ: only 13, 37, 273** (PROVED + COMPUTER-ASSISTED): i = 0, j and k even, the 2-adic ghost 1 − 3ᵃ − 3ᵇ = 3^γ pins j = 2 + v₂(c − γ), all 536,887,296 odd cells mod 2¹⁶ die on seven primes, so j ≤ 17, and the 17 slices are closed by the 318 lens.
- Build 360 took the 3/2 half tube to rationals and re-ran its top decades in a 192-bit engine with 0 fallbacks: **every ξ ∈ [1, {hi:.0e}) leaves** ({recs}; COMPUTER-ASSISTED); **the exact-half lemma** (frac((3/2)ᵗP/Q) = 1/2 only for Q = 3ᵇ with v₂(P) ≥ b − 1, or Q = 2; PROVED) makes the half-open and closed tubes agree on every rational except that list; integers die at exactly v₂(N) + 1 (PROVED); 1.2·10⁹ rationals with Q ≤ 2000 give champion T = 28 at 6871/46 (COMPUTER-ASSISTED); the closed tube's class count S_closed(n)/(3/2)ⁿ → c_closed ∈ [3.4591830518, 3.4591830615] (CONDITIONAL on bounded renewal increments) against c_open = 1.551045188447698 (PROVED renewal).""".replace('1e+','10^').replace('e+','·10^')
src=src[:i]+new+src[i:]
row356='| **3/2 half tube, after 356** |'
j=src.index(row356); k=src.index('\n',j)
src=src[:k+1]+f"| **3/2 half tube, after 360** | — | — | **every ξ ∈ [1, 10^{top}) leaves, 0 overflow cells in a 192-bit exact engine ({recs}); every rational with Q ≤ 2000, ξ < 1000 leaves by T = 28; exact-half lemma: open = closed on rationals off Q ∈ {{2, 3ᵇ}}; integers die at v₂(N) + 1; c_closed ≈ 3.45918306 (conditional), c_open = 1.551045188447698** | COMPUTER-ASSISTED + PROVED + CONDITIONAL |\n| **Two-bit #406 by trit weight, after 357** | — | — | **every trit weight ≤ 9 except 8 is closed for all exponents (solutions fully listed; weights 6 and 9 empty, weight-4 classes all dead by N = 9; 331, 357); weight 8 tail empty for i ≥ 7, main side OPEN (two digit-2 ghost families)** | COMPUTER-ASSISTED + PROVED |\n| **Three-bit weight-3 identity** 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ | — | — | **CLOSED FOR ALL EXPONENTS (359): exactly 13, 37, 273** (j, k even; j ≤ 17 by 2¹⁶ odd-cell sieve; lens slices) | PROVED + COMPUTER-ASSISTED |\n| **Cone binges on B₃,₂ / B₅** (358) | — | — | **L_cone(25) = 72, B_cone(25) = 20 vs M₁(25) = 34; B₅ K = 13: 229 / 62; cone-free meter unbounded** | COMPUTER-ASSISTED |\n"+src[k+1:]
sub('## 4. Audit 269 tally, Builds 278–356','## 4. Audit 269 tally, Builds 278–360')
chk='*Checked against the files:*'
j=src.index(chk)
aud=f"""**Builds 357–360 by bucket.**

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | two-bit weight-6 and weight-9 kills, digit-2 ghost families (357); cone pruning lemma, cone-free unboundedness witness (358); parity pins, 2-adic ghost 3^γ, j = 2 + v₂(c − γ) (359); A = 0 on open branches, births = S_open(r − 1), point branches never die, exact-half lemma, integer death law v₂(N) + 1 (360) |
| **C** (statistics) | coin saddle l/K = 4.2553, depth saddle 0.18383 (358); closed-tube increments in {{0, 1, 2}} to m = 50, c_closed bracket, rational census histograms, near-zero log law (360) |
| **D** (finite window) | weight-8 main side (357); cone tables to K = 25 / 13 (358); 2¹⁶ odd cells, j ≤ 17 slices (359); decades to 10^{top}, Q ≤ 2000 rationals, dyadics to 2⁴⁰ (360) |
| **Closure axis** | the closed tube is a lethal control: point branches never die, so closed ⊇ open but only on the exact-half rationals (360) |
| **Empty cell** | **Still empty.** Every rational in [1, 10^{top}) is a point of a dead cell, and the Q ≤ 2000 census adds nothing new; whether a large rational (or any ξ above 10^{top}) survives is OPEN (360). |

"""
src=src[:j]+aud+src[j:]
sub('## 5. Where everything lives (278–356)','## 5. Where everything lives (278–360)')
r='| 356 | `skewspec356/` |'; j=src.index(r); k=src.index('\n',j)
src=src[:k+1]+"""| 357 | `twobit69_357/` | `build357.md` (`scripts/tb357.py`, `scripts/run357.py`, `scripts/ctrl357.py`, `scripts/brute357.py`, `scripts/p0_357.py`, `scripts/clocks357.py`) |
| 358 | `multibinge358/` | `build358.md` (`scripts/cone_binges358.c`, `scripts/cone_binges358_b5.c`, `scripts/multibinge358.c`, `scripts/saddle358.py`, `scripts/conebrute358.py`, `scripts/verify358.py`, `scripts/ctrl358.py`, `scripts/p0_358.py`) |
| 359 | `threebitw3_359/` | `build359.md` (`scripts/jbound359.c`, `scripts/slices359.py`, `scripts/p0_359.py`, `scripts/clocks359.py`, `scripts/plant359.py`, `scripts/plantlens359.py`) |
| 360 | `rationaltube360/` | `build360.md` (`scripts/sievedz360.c` u192 engine, `scripts/ratscan360.c`, `scripts/spectrum360.c`, `scripts/closed360.py`, `scripts/closedc360.py`, `scripts/handrat360.py`, `scripts/ctrl360.py`, `scripts/mkbrief360.py`); this file |
"""+src[k+1:]
sub("| `MASTER_BRIEF_278_356.md` | this file (Build 356); supersedes 278_345 and every earlier brief (all kept on disk unchanged) |","| `MASTER_BRIEF_278_360.md` | this file (Build 360); supersedes 278_356 and every earlier brief (all kept on disk unchanged) |")
sub("(re-run in 322, 325, 327, 329, 332, 335, 340, 345 and 356)","(re-run in 322, 325, 327, 329, 332, 335, 340, 345, 356 and 360)")
src=src.rstrip('\n')+f"""

Builds 357–360 close two identities and push the half tube past the integers. Two bits against trits are now empty at weights 6 and 9 for every exponent, with weight 8 held up by two digit-2 ghosts (357). Three bits against three trits is closed outright: 13, 37 and 273 are the whole list (359). The cone version of the binge meter is finite and tabulated to K = 25, and without the cone the meter is unbounded (358). Build 360 ran the 3/2 half tube in a 192-bit engine to 10^{top} with no fallbacks (the 125 cells 334 had to hand to a slow side engine now finish in-engine with the same records), proved that the half-open and closed tubes only disagree on rationals with denominator 2 or a power of 3, and swept over a billion rationals: the champion is 6871/46 at 28 steps, sitting just outside its cell's 29-step window. Below 10^{top} there is no survivor of any kind; above it the question is still OPEN.
"""
open(H+'MASTER_BRIEF_278_360.md','w').write(src)
print("wrote", len(src), "chars; top decade", top, E)
