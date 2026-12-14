# Build 335: the three-switch coupling test. The (4/9, 5/9) tube is exactly the B₃,₂ relay with integrality forgotten

Folder: `threeswitch335/` (`scripts/`, `raw/`, this file).

Synced from disk:
- `xray322/` (build, spec, `universal_seam.py`);
- `mahlerz321/`, `holdout317/`, `pingpongtree319/` (the 227-bit champion);
- `supermart295/scripts/agetube295.c` (the exact tube engine, rebuilt in /tmp/b335);
- `bingeexit332/` (the holdout's death), `halftube334/`, `harness294/`.

The brief names folders `ghostphase315/` and `densecoweight314/`, which don't exist. The 314/315 material is in `seamslice314/` and `cantor89_315/`, and nothing here depends on it.

**Scripts:**
- `bridge335.py`: P0.1, X1, X2, ghost shadows.
- `holdout335.py`: P0.2, the defect of ξ\*\*\* and the 319 champion.
- `joint335.py`: E1, cells, multiscale and champion.
- `champctl335.py`: control for the champion.
- `verify_threeswitch.py`: 30 + 5 = 35 checks.
- `ctrl335.py`: controls.
- `mkbrief335.py`: master-brief patcher.

The machines, as everywhere in this campaign:
- **The B₃,₂ relay:** y ↦ (9y + 5)/8 on y ≡ 3 mod 8 (letter L) and y ↦ (9y + 9)/8 on y ≡ 7 mod 8 (letter l). It stops on any other residue. The ghosts are −5 = L^∞ and −9 = l^∞.
- **The (4/9, 5/9) tube:** x_t = (9/8)ᵗ ξ/8 with frac(x_t) ∉ (4/9, 5/9) for all t.

---

## The headline, in plain words

1. **Your midpoint trick is exactly right, and it closes the loop perfectly (PROVED).** Put z = y + 7, the midpoint of the ghosts. The relay becomes z ↦ (9z + 2σ)/8 with σ = −1 for L (z ≡ 2 mod 8) and σ = +1 for l (z ≡ 6 mod 8). Its real shadow is Ξ = z₀ + τ₀, where τ₀ = Σ (8/9)^(s+1) σ_s/4. That shadow obeys (9/8)ᵗ Ξ = z_t + τ_t at every step, with |τ_t| ≤ 2.
   - An L step forces τ_t ∈ [−2, 14/9], so frac(x_t) = (2 + τ_t)/8 ∈ [0, **4/9**].
   - An l step forces frac(x_t) ∈ [**5/9**, 1].
   - **So the gap's edges are exactly the extreme shadows.** The (4/9, 5/9) tube is not just compatible with the relay. It is precisely the relay's real shadow, edge for edge.
   - The same holds for B₅ (z = y + 2, gap (2/5, 3/5)) and for the critical 3/2 tube (gap (1/3, 2/3)). All three edges come out exact, by the same computation.
2. **Every infinite positive relay is an eternal tube point ξ(y₀) ∈ (y₀ + 5, y₀ + 9) (PROVED).** So real-tube extinction is an all-t certificate against infinite relays. The B₃,₂ tube is now dead on all of [6, 262144]: Build 317's frontier plus the holdout cell, which Build 330's run killed at **t = 2,364,280** (reported in 332). That certifies that no y₀ ∈ [1, 262135] relays forever, independently of the integer sweeps. This is a second proof of something Build 316 already knew to 2³². What's new is the *mechanism*: the real side alone can kill relays.
3. **The converse fails, by an exact, measurable defect (PROVED).** Every real tube point carries a defect D_t ∈ (−32/9, 32/9) with D_(t+1) = (9/8)D_t + (integer). **x_t is the shadow of an integer relay start iff D_t = 0.**
   - ξ\*\*\* has **D₀ = −0.6687**, and its D_t stays at least 7.6·10⁻⁴ away from every integer for the 482 steps I can certify.
   - **ξ\*\*\* is a phantom**: a real survivor with no integer anywhere near its shadow.
   - Its cell has exactly **2** integer anchors, 122215 and 122219, and **both stop after 1 relay step**.
4. **The 8/9-versus-2/8 gap is exactly a factor 4 per step (PROVED rate, MEASURED constant).** The integer-anchored share of the real tube's surviving mass after m steps is **≈ 1.1·4^(1−m)**, measured for m = 1..10 against an exact real engine and 4.2 million integers. In every one of the 995 cells [c, c+1] with 6 ≤ c ≤ 1000, the real tube outlives every integer anchor. The longest anchor thread is 5 steps, against real lifetimes up to 11,876.
5. **E2:** `verify_threeswitch.py --verify` runs **35 of 35** (xray322's 30 plus X1–X5). Every control passes, the master brief is patched to `MASTER_BRIEF_278_335.md` with a clean name scan, and the selftest passes.

---

## P0. Premise checks

| Premise in the brief | Verdict |
|---|---|
| z = y + 7 gives z ↦ (9z ± 2)/8, with z ≡ 2 (L) or 6 (l) mod 8 | **True (PROVED, X1)** |
| ξ_∞(y₀) = y₀ + Σ(8/9)^(t+1) e_t/8 ∈ [y₀ + 5, y₀ + 9] | **True.** It equals y₀ + 7 + τ₀, and it lies in the open interval for positive relays: the endpoints need an eventually ghost word |
| The ghosts sit at x = (−5 + 7)/8 = 1/4 and (−9 + 7)/8 = −1/4, "exact 1/4 fixed points" | **False.** Their shadows are Ξ = 2 − 2 = 0 and −2 + 2 = 0, i.e. **both ghosts shadow ξ = 0** (and likewise B₅'s −1, −3 and C2's 1, −1). x = 1/4 is not even a tube point: frac((9/8)ᵗ/4) enters the gap at t = 5 |
| The holdout ξ\*\*\* cell is alive | **Outdated.** Build 330's background run took it to extinction at t = 2,364,280 (332), and ξ\*\*\* is known to 9,854 digits. As a *point* it is still the cell's last survivor, so P0.2 is still the right question |
| "5 to 10 candidate integers near 977,800 or 122,224" | **Exactly 2:** y₀ = 122215 and 122219 have depth-n shadows meeting [122224, 122225]. Only 122219 has ξ\*\*\* inside (y₀ + 5, y₀ + 9). Both stop after one L step |
| Each side of the gap "covers four eighths {0,1,2,3}" | **Sharpened.** Given the future itinerary, the real window for Z_t mod 8 has width exactly 32/9 and holds **3 or 4** integers. The relay needs exactly **1** of them: residue 2 (L) or 6 (l). It always lies in the window (X4) |
| The real tube has 22,537 pieces on the holdout cell | True at t = 460,050 (317). The peak was 60,526 near t = 900k (330/332) |

### P0.1 The exact tube embedding (PROVED; `raw/P0_1_bridge.txt`)

Take a system with ratio p/q, kick h and gap (a/p, (a+1)/p):

| system | centring | centred map | letters | tube |
|---|---|---|---|---|
| B₃,₂ | z = y + 7 | z ↦ (9z + 2σ)/8 | z ≡ 2, 6 mod 8 | x = Ξ/8, gap (4/9, 5/9) |
| B₅ | z = y + 2 | z ↦ (5z + σ)/4 | z ≡ 1, 3 mod 4 | x = Ξ/4, gap (2/5, 3/5) |
| critical 3/2 (C2) | z = u | z ↦ (3z + σ)/2 | z ≡ 1, 3 mod 4 | x = Ξ/4, gap (1/3, 2/3) |

The proof, written for B₃,₂ (the others change only the constants):

1. **The shadow identity.** Define τ_t = Σ_{s≥t} (8/9)^(s−t+1) σ_s/4. Then τ_t = (8/9)(σ_t/4 + τ_(t+1)), and |τ_t| ≤ (8/9)(1/4)/(1/9) = 2.
2. Put Ξ = z₀ + τ₀. One step gives (9/8)(z_t + τ_t) = (9/8)z_t + σ_t/4 + τ_(t+1) = z_(t+1) + τ_(t+1). By induction (9/8)ᵗ Ξ = z_t + τ_t, so x_t = (z_t + τ_t)/8.
3. **The bounds.** If σ_t = −1, then z_t = 8n + 2 and τ_t ∈ (8/9)(−1/4 + [−2, 2]) = [−2, 14/9]. So frac(x_t) = (2 + τ_t)/8 ∈ [0, (2 + 14/9)/8] = [0, 4/9]. If σ_t = +1, then frac(x_t) = (6 + τ_t)/8 ∈ [5/9, 1].
4. **Both bounds are attained.** frac = 4/9 needs σ_t = −1 followed by l^∞, and frac = 0 needs L^∞. Those are ghost tails, so a positive relay never touches an edge: positivity is preserved, and only −9 realises l^∞ and only −5 realises L^∞. ∎

**Finite depth (PROVED, plus an exact check of 8,692 + 8,692 + 1,023 seeds in X2).** A relay prefix of length n fixes σ₀…σ_(n−1). Its depth-n shadow interval, with the free tail τ_n ∈ [−2, 2], is z₀ + Σ_{s<n} … ± 2(8/9)ⁿ: width 4(8/9)ⁿ in ξ. Every point of it lies on the relay's own side of the gap at every step t < n, because step 3 only used τ_(t+1) ∈ [−2, 2].

A cute corollary: at step n that interval is exactly **half a unit**, [n_t, n_t + 1/2] or [n_t + 1/2, n_t + 1] in x_n. A relay of length m hands the real tube a half-cell at time m. The integer has done all it can, and the half-cell's future is the real tube's own business.

**What it buys.**
- Infinite relay ⇒ eternal tube point. So real-tube extinction on a range certifies "no infinite relay" for y₀ ≥ 1 with (y₀ + 5, y₀ + 9) inside the range.
- With the tube dead on [6, 262144], that is all y₀ ≤ 262,135 (COMPUTER-ASSISTED via 295/307/317/330).
- It is a one-way street: a real survivor need not be an integer shadow (P0.2, E1).

### P0.2 The holdout point is a phantom (PROVED criterion + COMPUTER-ASSISTED evaluation; `raw/P0_2_holdout.txt`)

**The defect, for any real tube point.**
- Let σ_t be its side and n_t = ⌊x_t⌋.
- Define τ_t from its itinerary as above, Z_t = 8x_t − τ_t, and **D_t = Z_t − (8n_t + 4 + 2σ_t)**.

Then:
- (i) **Z_(t+1) = (9Z_t + 2σ_t)/8 exactly for every real x.** It is the same algebra as the shadow identity.
- (ii) **D_(t+1) − (9/8)D_t = 9n_t − 8n_(t+1) + c(σ_t) − 4 − 2σ_(t+1) ∈ ℤ**, with c = 2 for L and 7 for l.
- (iii) **|D_t| < 32/9**, because both 8 frac(x_t) and 8φ, where φ is the shadow's frac, lie in the same side, of length 32/9.
- (iv) **x_t is the shadow of an integer relay start z_t iff D_t = 0.** Then z_t = 8n_t + 4 + 2σ_t automatically carries the right residue. **The relay from z_t runs forever iff D_s = 0 for all s ≥ t.**

**ξ\*\*\***: I used the 52-digit value from 317 (error < 10⁻⁴⁶).
- Its itinerary is certified for 882 steps, with the error bar never reaching a side or an integer.
- L fraction 0.4966.
- τ₀ = −0.357823063806650, so Z₀ = 122225.331300759…, so **D₀ = −0.668699240809…**, against an error of 1.6·10⁻⁴⁵.
- **So ξ\*\*\* is not the real shadow of any integer.**
- Along the orbit, for t < 482, D_t ranges over [−2.45, +2.65]. The integer kicks are −3..3, which I checked exactly at every step. D_t never comes within 7.6·10⁻⁴ of an integer, so no x_t is an integer shadow either.
- The D-histogram over eight bins of [−32/9, 32/9] is 0, 16, 105, 122, 119, 95, 25, 0. It is a bounded expanding orbit, centred, filling the middle.

**The two anchors.** 122219 (≡ 3 mod 8) takes one L step. Its depth-1 shadow [122224, 122227.56] contains ξ\*\*\*, and the words agree for exactly 1 step. 122215 is the same story. No other integer is within reach. **The brief's guess was right: ξ\*\*\* is a purely real survivor whose word disagrees with every integer in its envelope within a step.**

**Build 319's 227-bit champion X** relays 78 steps (COMPUTER-ASSISTED, `raw/E1_joint.txt` (c), `raw/E1_champ_control.txt`):
- By the bridge, its depth-78 shadow, of width 4.09·10⁻⁴ in ξ, survives 78 tube steps.
- At t = 78 it is exactly a half-unit interval.
- After that the real tube keeps it alive **for at least another 5,000 steps**, and the first exploratory run had it alive at t = 20,000.
- **Control:** 40 random half-unit intervals at the same 240-bit size had lifetimes from 42 to 4,025 after the same start, with median about 190. **One of 40** was alive at 5,000.
- So the champion's real afterlife sits in roughly the top 3%. That is a heavy-tail draw, the same critical-branching tail as every other cell (MEASURED), not a sign that integers are special to the real tube.
- The naive control (random intervals of the original 4·10⁻⁴ width) dies in 0–14 steps. The difference is exactly the 78 steps the relay guarantees.

---

## E1. The joint ℝ × ℤ₂ engine (`raw/E1_joint.txt`)

### E1.1 Word synchronisation (PROVED, from P0.1)

For an integer y₀ with relay word W of length m, its depth-m shadow lies in the real survivor set *with itinerary W*. So the real tube's itinerary tree and the 2-adic residue tree r_W mod 8^m are synchronised letter for letter. That makes them one tree: L means below the gap, l means above.

What differs is how many points each side lets live on a branch:
- **2-adic side:** a word W of length m is held by exactly one residue class mod 8^m (S3, re-checked in X4). In a unit cell [c, c+1] the anchors are y₀ ∈ (c − 9, c − 4). That is at most 5 integers, only those ≡ 3, 7 mod 8 qualify, and in practice there are at most **2**, at every depth m ≥ 1.
- **Real side:** the same cell keeps an itinerary tree with up to tens of thousands of live branches (22,537 at the holdout at t = 460,050, and 60,526 at the peak).

**Which real pieces have zero integer match?** After step A(c), the length of the cell's longest anchor relay, *all of them*.

### E1.2 The cell census, c = 6..1000 (COMPUTER-ASSISTED)

| quantity | value |
|---|---|
| cells | 995 |
| integer anchors per cell | 0 (4 cells), 1 (779), 2 (212) |
| longest anchor thread in any cell | **5 steps** |
| real lifetime T_real(c) | min 2, median 43, max **11,876** (c = 670, ξ\*) |
| cells where the real tube outlives every anchor | **995 of 995** |
| largest phantom excess T_real − A | cell 670: 11,876 against an anchor of 2 steps |
| cell 4171 (ξ\*\*) | 226,797, with one anchor of 1 step |
| cell 122224 (ξ\*\*\*) | 2,364,280, with two anchors of 1 step each |

**Every record survivor of the real tube is a phantom.** By the time the real tube has done anything interesting, no integer is involved.

### E1.3 The multiscale gap: exactly 4 per step (PROVED rate, MEASURED constant)

| m | real survivor density | (8/9)^m | integers ≤ 2²² relaying ≥ m (exact 2²²·4⁻ᵐ) | integer-shadow density | integer / real | 4^(1−m) |
|---|---|---|---|---|---|---|
| 1 | 0.790123 | 0.888889 | 1,048,576 | 0.8889 | 1.125 | 1 |
| 2 | 0.702332 | 0.790123 | 262,144 | 0.1975 | 0.281 | 0.25 |
| 4 | 0.553737 | 0.624295 | 16,384 | 9.76e−3 | 1.76e−2 | 1.56e−2 |
| 6 | 0.439447 | 0.493270 | 1,024 | 4.82e−4 | 1.10e−3 | 9.77e−4 |
| 8 | 0.350811 | 0.389744 | 63 (64) | 2.34e−5 | 6.68e−5 | 6.10e−5 |
| 9 | 0.314115 | 0.346439 | 16 | 5.29e−6 | 1.68e−5 | 1.53e−5 |
| 10 | 0.280163 | 0.307946 | 2 (4) | 5.87e−7 | 2.10e−6 | 3.82e−6 (small-number noise) |

The real density is measured on ξ ∈ [6, 518] with the exact interval engine.

**Why it's exactly 4.**
- The real tube keeps a fraction 8/9 of positions per step. The measured density is (8/9)^(m+1) to within 1%.
- An integer anchor keeps 2 of 8 residues per step, and its shadow shrinks by 8/9 like any real piece.
- So the integer shadows' density is 2^m · 4(8/9)^m / 8^m = 4(2/9)^m. The table hits that exactly: 0.1975 = 4·(2/9)².
- The ratio is (2/9)^m / (8/9)^m = 4^(−m), times a constant of about 4.4.

**So your "8/9 vs 2/8" is exactly a factor (8/9)/(2/9) = 4 per step.** The real tube sees the coin flip of which side of the gap to stand on, but not the mod-8 lottery that integrality imposes on top. The defect D is that lottery made visible: the relay needs D_t = 0, which is 1 integer out of the 3–4 that the real window allows, and that has to be won at every single step.

### E1.4 The adelic point statement (PROVED)

The brief asks: is every eternal real point a 2-adic integer? Yes, and that is exactly why it's useless.
- **Every** itinerary σ ∈ {L, l}^ℕ defines a unique 2-adic relay point y(σ) ∈ ℤ₂ (one class per word at every depth, PROVED in 305 and re-checked in S3/X4).
- So every eternal real point "comes from" a 2-adic integer.
- But the real point is the *real shadow* of y(σ) iff **D ≡ 0**, i.e. y(σ) is an ordinary integer, sits at 8n₀ + 4 + 2σ₀ − 7, and the real place agrees with it.

So the three objects are:

| object | integer? | eternal? | example |
|---|---|---|---|
| ghost | 2-adic and rational, negative | yes | −5, −9, shadow ξ = 0 |
| infinite positive relay | positive integer, D ≡ 0 | that is the empty cell | none known; none below 2³² |
| phantom tube point | y(σ) ∈ ℤ₂ \ ℤ, D ≢ 0 | as long as the real tube lets it | ξ\*\*\*, ξ\*\*, ξ\* (all record cells) |

**The coupling lemma (PROVED).** Real-tube survival = the relay with integrality forgotten. Integrality is exactly the condition D_t = 0 for all t, where D lives in a bounded window and obeys D ↦ (9/8)D + (integer kick).

**Wall-or-pillar verdict (HEURISTIC).** I'd call this a **pillar candidate, not a wall**.
- A real-tube proof of extinction would be a valid route to "no infinite relay", but a strictly harder one: it has to kill 4^m times more mass, all of it phantom. 321/322's C2 shows such width-only routes can fail outright when slivering is off (wall 7).
- The defect D is a single real number per step that touches two switches at once:
  - *positive integer*, since D = 0 is integrality;
  - *proper digit set*, since D must hit 1 of 3–4 window integers every step, which is the 2-of-8 slivering seen from the real side.
- C2 makes the contrast sharp. There, the window integer is always legal (2 of 2), so the defect never opens and every odd integer anchor lives forever (X5).
- **A proof that a positive integer can't keep D ≡ 0 forever is exactly the empty cell, restated.** What it adds is a single bounded real coordinate in which to state it.

---

## E2. `verify_threeswitch.py` (35 of 35; `raw/E2_verify35.txt`)

The new module imports `universal_seam.py` unchanged, re-registers its 30 checks, adds five more and runs all 35. Run it with `python3 -I threeswitch335/scripts/verify_threeswitch.py --verify`; it takes about 3 s.

| id | check | result |
|---|---|---|
| X1 | midpoint centring on B₃,₂ (z = y + 7) and B₅ (z = y + 2), on 4,000 small and 2,000 random 256-bit integers | ok |
| X2 | gap edges = extreme shadows (4/9, 5/9; 2/5, 3/5; 1/3, 2/3), exact; 3,000 random 120-bit relay prefixes land on their own side every step | ok |
| X3 | cell [122224, 122225]: anchors exactly 122215 and 122219, 1 step each; D₀(ξ\*\*\*) = −0.668699 | ok |
| X4 | residues mod 8ᵐ relaying m steps = 2ᵐ (m ≤ 5); the real window for Z_t mod 8 holds 3 or 4 integers and always contains the relay's residue | ok |
| X5 | C2 lockstep: every odd z continues, and the gap edge 1/3 is the extreme shadow; the defect never opens | ok |
| | **total** | **VERIFY PASSED: 35 of 35 checks** |

I left `xray322/universal_seam.py` itself untouched, so 322's 30/30 record still stands as written.

---

## Controls (`raw/CTRL.txt`, `raw/SELFTEST.txt`, plus bridge and verifier)

| control | result |
|---|---|
| C1, base 4 | 4ᵐ has {0,1} base-4 digits for every m ≤ 400. 2 isn't a unit mod 4, so nothing slivers and nothing needs bridging |
| C2, critical 3/2 lockstep | Every odd u in [3, 2000] relays 80 of 80 steps. Shadows sit on the right side, the gap edge 1/3 is exact, and the defect never opens: Archimedean 2/3 locks onto 2-adic 2/2 |
| C3, ghosts | −5 and −9 shadow to ξ = 0. The brief's "1/4 fixed point" enters the gap at t = 5 |
| C3, polynomials −5 + 8ᴷt | K, t ≤ 24 (576 integers): ≥ K L-steps, with the shadow on the low side at every relay step. Real shadows of integers carry the relay faithfully however deep it goes |
| B₅ midpoint −2 | z ↦ (5z ∓ 1)/4 on all odd \|y\| ≤ 3001; ghosts −1 and −3 shadow to 0; edges 2/5 and 3/5 exact |
| Champion control | random half-cells: 1 of 40 alive at +5000, the champion alive (top ~3%) |
| Selftest | `blindspot_harness.py --selftest`: **SELFTEST PASSED** |

---

## Master brief

I wrote `harness294/MASTER_BRIEF_278_335.md` (patcher `scripts/mkbrief335.py`). It covers 58 builds and adds:
- the build summaries and catalog entries 57–60 for Builds 332–335;
- their file locations;
- the bucket A and D lines;
- the closing paragraph.

**Name scrub.** The 331 brief had picked up seven person-named labels in its prose: "Cantor set", "Collatz loop floor", "2-adic/Fermat lifting", "Gibbs measure/law/coin", "Mersenne numbers/channel". Each is now replaced by its mechanics:
- "the {0,1} digit set"
- "3x+1 loop floor"
- "2-adic lifting"
- "ρ-weighted measure"
- "all-ones numbers 2ᵏ − 1"

The patcher refuses to write if any such label is left outside backticks, and the scan is clean.

---

## Audit 269 table

| Result | Tag | Bucket | Moves the wall? |
|---|---|---|---|
| Midpoint centring z = y + 7 (B₃,₂), y + 2 (B₅): symmetric ± kicks | PROVED | A | No |
| **Shadow theorem: relay shadows live in the tube, and the gap edges are exactly the extreme shadows (B₃,₂, B₅, C2)** | **PROVED** | A | No: it's a bridge |
| Infinite positive relay ⇒ eternal tube point in (y₀ + 5, y₀ + 9); tube dead on [6, 262144] ⇒ no infinite relay for y₀ ≤ 262,135 | PROVED + COMPUTER-ASSISTED | A / D | No: 316 already had 2³² |
| Ghost shadows are ξ = 0 (premise slip on 1/4) | PROVED | A | No |
| **Defect criterion: x_t is an integer shadow ⟺ D_t = 0; D ↦ (9/8)D + ℤ, \|D\| < 32/9** | **PROVED** | A | No: restates the cell |
| ξ\*\*\* is a phantom: D₀ = −0.6687; 2 anchors, 1 step each | COMPUTER-ASSISTED | D | No |
| All 995 cells c ≤ 1000: the real tube outlives every anchor (anchors ≤ 5 steps) | COMPUTER-ASSISTED | D | No |
| Integer share of real mass ≈ 1.1·4^(1−m) | PROVED rate + MEASURED constant | C | No |
| 319 champion: 78 guaranteed steps, then a half-cell with a heavy-tail afterlife (≥ 5,000) | COMPUTER-ASSISTED + MEASURED | D / C | No |
| verify_threeswitch 35/35 | COMPUTER-ASSISTED | D | No |
| D as a pillar candidate touching integrality and slivering at once | HEURISTIC | — | — |
| A positive integer with D ≡ 0 forever | OPEN | — | — |
| **Empty cell** | — | — | **Still empty** |

## Standing benchmarks (updated)

| statement | status |
|---|---|
| B₃,₂ tube empty on [6, 262144] | closed (holdout extinct at 2,364,280; 330/332) |
| B₃,₂ tube octave (262144, 524288] | record 274,227; [454000, 454001] still running (330's background job, past 3 h at the time of writing) |
| **relay ↔ tube bridge, exact edges** | **closed (335)** |
| **no infinite relay for y₀ ≤ 262,135, from the real side alone** | **closed (335)** (integer side: 2³², Build 316) |
| ξ\*\*\* | phantom (D₀ ≠ 0), known to 9,854 digits (332) |
| verifier | 35/35 |
| infinite positive relay | OPEN |

---

## Where this leaves the three switches

Build 322 said a proof must flip all three switches at once on one orbit. This build gives that orbit a coordinate.
- **Coprimality:** 9 against 8.
- **Slivering:** 2 of 8.
- **Positive integer:** ℤ_{>0} rather than ℤ₂.

Run the relay in the real tube and only the first switch is on. The defect D is what the other two look like from the real side.
- **The two cheap switches turned on alone each give you something infinite.** The real tube has phantoms for millions of steps. The ghosts have D ≡ 0 but are negative.
- **The empty cell is "D ≡ 0 for a positive integer".** D is a bounded expanding orbit with integer kicks, one real coordinate, and the integer start has to win a 1-in-3-or-4 lottery inside it at every step.

**Next rungs, if you want them:**
1. **Run the defect as the meter.** For the 319 tree records, track min_t |D_t − round(D_t)| for the *integer* relays. It is 0 until the relay stops. Then ask how fast D leaves 0 after the stop, against the size of the integer. A positive integer's D might be forced off 0 within O(log y) steps by size alone.
2. **The B₅ twin.** Its defect lives in (−8/5, 8/5) with kicks by 5/4. It has a 2-of-4 lottery against 4/5 real retention, so the gap is 2 per step, not 4. A softer instance on which to try 1.
