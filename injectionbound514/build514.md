# Build 514: Lock 5b. Your slack-factor theorem is right, and the threshold is exactly θ* = 4γ. The catch is which γ. The worst single cell only gives γ = (1 + x)x², because the root itself has coin 3, so the unconditional θ* is 0.31 (ρ = ½) and 0.57 (ρ = 4/7). That's below 1. The real tree's per-step ratio past depth 10 gives θ* = 1.58 and 2.11. B₃,₂'s injection doesn't grow at all (θ ≤ 1), so it clears the bar. B32P's grows by exactly ×4 per shell, so it can't. No single ancestor caps the injection below 4^r on either machine, though, so the separation lives entirely in occupancy. The 8-cell profile certificate turns into one clean condition: cell imbalance under 0.0754. B₃,₂ meets it at every depth from 16 to 26. B32P never comes close

Folder: `injectionbound514/` (`scripts/`, `raw/`, this file). Machines, coins, tilt and trees are exactly Build 512's: node image z, coin c = (3 − z) mod 4, children t = c and c + 4, weight x^popcount(t), x = ρ². F_r is the set of images with free run ≥ r. c_(d+1)(r) = I_(d+1)(x; F_r) / (x·Z_d(x)·4^(−r)) is 512's injection constant.

**Read-only deps used:** `occupancylock512/` (its `tree512.c`, rebuilt unchanged into `/tmp`; the drain identity; the profile certificate), `multistepneff509/` (`common509.h`), `key61arena513/` (context: Key 6.1's Lock 5b sentence), `reposync411/`, `harness294/`. Nothing outside `injectionbound514/` was written. C went into `/tmp`. Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/inj514.c` | `floor`: the k-step worst-cell mass, min over u, h of M_k(u, h; x). `inj`: the worst-ancestor k-step injection ratio over **every** residue u mod 2^(3(k+r)−1) and 8 phases. |
| `scripts/ana514.py` | P0 (exact γ_d, drain sums S_d(θ), injection maxima by r) and E2 (profile robustness radius vs measured cell imbalance) on the depth-30 trees (`raw/P0_E2.txt`, `raw/ana.json`). |
| `raw/E1_inj_x0.25.txt`, `raw/P0_floor_x0.25.txt` | engine outputs. |
| `scripts/verify514.py` | `raw/verify.txt` (it rebuilds the trees into `/tmp` if they're missing). |

---

## The short version

### 1. P0: the slack-factor theorem (PROVED), and what γ really is

Start from 512's telescoped drain:

> π_d(F_r) = x·4^(−r)·Σ_(j=0)^(d−1) c_(d−j)(r + j)·4^(−j)·Z_(d−j−1)/Z_d.

Assume two things: the injection grows at most geometrically, c_e(r) ≤ C·θ^r, and the mass never shrinks faster than γ per step, Z_(e+1)/Z_e ≥ γ. Then Z_(d−j−1)/Z_d ≤ γ^(−(j+1)), and the sum is a geometric series in θ/(4γ):

> **π_d(F_r) ≤ (C·x/γ)·(θ/4)^r·Σ_j (θ/(4γ))^j ≤ C·x/(γ − θ/4)·(θ/4)^r, uniformly in d, whenever θ < θ* = 4γ.** (PROVED)

So you were right that θ = 1 isn't the bar. Anything below 4γ works, and you get a clean geometric shell law (θ/4)^r at every depth. The honest part is which γ you're allowed to use.

**The unconditional γ is the worst coin, and it's small.** One step multiplies a node's weight by x^pop(c) + x^pop(c+4), which is 1 + x, x + x², x + x² or x² + x³ for c = 0, 1, 2, 3. The worst is coin 3: **γ_unc = (1 + x)x² = 5/64 at ρ = ½ and 0.1414 at ρ = 4/7.** That makes θ*_unc = 0.3125 and 0.566. Your 5/16 had the exponents one off: coin 3 is t ∈ {3, 7}, popcounts 2 and 3, so it's x² + x³, not x + x². And it isn't just a worst case on paper. **The root image is 0, which has coin 3, so Z₁/Z₀ = (1 + x)x² exactly on every machine.** The very first step is that bad.

**Does looking several steps ahead help?** I computed the true worst-cell k-step mass, min over all u mod 2^(3k−1) and all phases (`raw/P0_floor_x0.25.txt`, exhaustive through k = 5):

| k | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| B₃,₂ worst-cell γ_k = (min M_k)^(1/k), ρ = ½ | 0.0781 | 0.0781 | 0.0781 | 0.0804 | 0.0864 | 0.1117 (¼ of phases) |
| B32P | 0.0781 | 0.0988 | 0.1069 | 0.1278 | 0.1405 | — |
| uniform-cell mean (1 + x)³/4 | 0.488 | | | | | |

It creeps up very slowly. Some residues can keep picking coin 3 several steps in a row. A worst-cell γ_k won't reach ¼ at any k we can reach. **So an unconditional θ* ≥ 1 isn't available from per-cell floors.** The γ you need is an occupancy statement: how much mass sits on coin-3 cells.

**The γ the tree actually has (COMPUTER-ASSISTED, exact rationals, d ≤ 29):**

| | γ_min, all d | **γ_min, d ≥ 10** | **θ* = 4γ (d ≥ 10)** | uniform mean |
|---|---|---|---|---|
| B₃,₂, ρ = ½ | 0.0781 (root) | 0.3948 | **1.58** | 0.488 |
| B₃,₂, ρ = 4/7 | 0.1414 (root) | 0.5274 | **2.11** | 0.584 |
| B₅,₂, ρ = ½ / 4/7 | root | 0.355 / 0.463 | 1.42 / 1.85 | |
| B32P, ρ = ½ / 4/7 | root | 0.962 / 0.952 | 3.85 / 3.81 | |

Your 2.24 at ρ = 4/7 was the uniform-mean version. The real tail is 2.11. The bad early steps only cost a constant, because they're a fixed finite prefix. The cleanest way to see that is the drain sum S_d(θ) = Σ_j (θ/4)^j Z_(d−j−1)/Z_d, computed exactly:

| B₃,₂ | S₅ | S₁₀ | S₂₀ | S₃₀ | verdict |
|---|---|---|---|---|---|
| ρ = ½, θ = 1 | 15.2 | 5.0 | 4.9 | 4.1 | bounded (1 < 1.58) |
| **ρ = ½, θ = 2** | 150 | 456 | 1,514 | **2,243** | **grows** (2 > 1.58) |
| ρ = 4/7, θ = 1 | 5.2 | 2.8 | 3.2 | 3.0 | bounded |
| **ρ = 4/7, θ = 2** | 31 | 33 | 21 | **14** | **decays** (2 < 2.11) |

That's the threshold showing up in real data. θ = 2 sits on opposite sides of θ* at the two tilts, and the drain sum does exactly what the theorem says on each side.

**And the injection exponent itself (COMPUTER-ASSISTED).** Here are 512's constants as a function of r, maxed over d:

| r | 1 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| B₃,₂, ρ = ½ | 1.94 | 1.6 | 3.52 | **3.94** | 0.33 | 0.18 | 0.03 | 1.7·10⁻⁶ | 0 |
| **B32P, ρ = ½** | 1.06 | 2.9 | 16 | 256 | 4,096 | 65,536 | 1.0·10⁶ | 1.7·10⁷ | 6.7·10⁷ |

B₃,₂'s injection is **flat, then collapses** once r passes the Lock 5a top rung. The fitted θ is about 0.4 to 0.6, well inside θ* at both tilts. B32P's grows by **exactly ×4 per shell** from r = 4 on (the verifier checks 4.00 to 1%). That's θ = 4 ≥ θ* = 3.8, so the ghost fails the theorem on the injection side, not the mass side: its γ is nearly 1. One paid landing on 7 counts in every shell at once, and that's exactly the 4^r.

> **The θ* theorem sorts the bench cleanly. B₃,₂ and B₅,₂ have θ ≤ 1 < θ* (1.4 to 2.1). B32P has θ = 4 > θ* (3.8).** What's still OPEN is proving the two inputs for all d: injection growth θ < θ*, and a tail mass ratio γ above θ/4.

### 2. E1: the worst-ancestor fiber cap (COMPUTER-ASSISTED). There isn't one

Your question was this. Across k steps there are 2^k branches. Can they all land in F_r at once, or does the branching force a cap below 4^r? I computed, exactly, over **every** ancestor residue u mod 2^(3(k+r)−1) and 8 phases, the ratio of paid k-th-step landings in F_r to x·4^(−r)·M_(k−1)(u):

| worst-ancestor ratio / 4^r, ρ = ½ | k = 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| B₃,₂, r = 1 | 1.25 | 1.25 | 1.23 | 1.22 | 1.22 | 1.22 |
| B₃,₂, r = 2 | 1.25 | 1.00 | 0.99 | 0.98 | 0.98 | |
| B₃,₂, r = 3 | 1.25 | 1.00 | 0.80 | 0.79 | | |
| B₃,₂, r = 4 | 1.25 | 1.00 | 0.80 | | | |
| B32P, r = 3 | 1.00 | 1.00 | 0.80 | 0.76 | | |

- **No cap below 4^r appears, at any k, on either machine.** The worst ancestor can steer about 80% of its paid branches into F_r. Once u is pinned to enough bits, every branch is determined, and the extra digits that branches add only enter through u's higher bits. A carefully chosen residue makes most of them land.
- **The average over residues is the same exact constant, 61/64 = 0.953, for every (k, r) and both machines.** The residue level can't tell B₃,₂ from B32P on average either.
- So the fiber route closes off honestly. **A per-ancestor bound can't give θ < 4.** Any θ < θ* has to come from how little mass the tree puts on those steering ancestors. That's an occupancy statement, the same kind as everything else in Lock 5b.

### 3. E2: the 8-cell profile certificate as one occupancy condition (COMPUTER-ASSISTED)

512's winning certificate at k = 2, ρ = 4/7 sorts the 32 residues mod 2^5 into 8 equal-count cells by their profile value M₂(u; ρ²), and certifies N_eff growth when (Σ ν(B)a_B)² > Σ ν₂(B)b_B. I turned it into a radius. If the two cell laws ν, ν₂ are each within total variation δ of uniform (⅛ per cell), the worst case is (ā − δ·Δa)² against b̄ + δ·Δb. Solve for equality:

> **δ* = 0.0754 at every phase (k = 2, B₃,₂).** Any depth whose 8 cell occupancies sit within TV 0.0754 of uniform certifies growth automatically, with no other input. (PROVED as an implication; the margin at uniform is 1.59.)

Now the measured imbalance max(TV, TV₂) on the depth-30 tree:

| d | 1 | 4 | 8 | 12 | 15 | **16** | 18 | 20 | 23 | 26 |
|---|---|---|---|---|---|---|---|---|---|---|
| B₃,₂ | 0.75 | 0.44 | 0.25 | 0.17 | 0.098 | **0.046** | 0.022 | 0.044 | 0.019 | 0.029 |
| B32P | 0.75 | 0.63 | 0.60 | 0.59 | 0.61 | **0.63** | 0.58 | 0.63 | 0.57 | 0.58 |

- **B₃,₂ enters the radius at d = 16 and stays inside through d = 26 (11/11).** The cells equidistribute, and once they're within 7.5% the certificate is automatic. Depths 1..15 are certified directly (26/26 overall, matching 512).
- **B32P never gets in. Its imbalance stays at 0.55–0.65 forever.** It's pinned there because most of its tilted mass sits in the ghost residue's cell.
- B₅,₂ has the same shape as B₃,₂ (inside from d = 15, with one blip at d = 19). At k = 3 the radius shrinks to 0.0096 at its worst phase, so only 3/25 B₃,₂ depths are inside, even though all 25 certify directly.

> **So "N_eff grows every 2 steps at all depths" on B₃,₂ is now CONDITIONAL on exactly one sentence: the 8 profile-cell occupancies at ρ = 4/7 stay within TV 0.0754 of uniform for every d ≥ 16.** It's measured true for d = 16..26. On B32P it's false by a factor of 8.

---

## Status ledger

| claim | tag |
|---|---|
| Slack-factor drain theorem: c ≤ Cθ^r and Z ratio ≥ γ ⇒ π_d(F_r) ≤ Cx/(γ − θ/4)·(θ/4)^r for θ < 4γ, all d | PROVED |
| Unconditional per-step floor (1 + x)x² (coin 3), attained at the root on every machine | PROVED + checked |
| Worst-cell k-step floors γ_k ≤ 0.112 for k ≤ 6 (ρ = ½): no unconditional θ* ≥ 1 from cell floors | COMPUTER-ASSISTED (k = 6 on ¼ of phases) |
| Tail γ (d = 10..29): 0.395 / 0.527 on B₃,₂ ⇒ θ* = 1.58 / 2.11; drain sums obey the threshold at θ = 2 | COMPUTER-ASSISTED, exact rationals |
| B₃,₂ injection flat then zero past the top rung (fitted θ ≈ 0.4–0.6); B32P ×4 per shell (θ = 4 > θ*) | COMPUTER-ASSISTED |
| No worst-ancestor fiber cap below ≈ 0.8·4^r for k ≤ 6, either machine; residue-average ratio exactly 61/64 on both | COMPUTER-ASSISTED, exhaustive over residues |
| Profile certificate radius δ* = 0.0754 (k = 2, ρ = 4/7): TV ≤ δ* ⇒ certified | PROVED (implication) |
| B₃,₂ cell TV ≤ δ* for d = 16..26; B32P ≥ 0.5 at every d | COMPUTER-ASSISTED |
| θ < θ* and γ_tail ≥ θ/4 for all d, i.e. the uniform shell law | OPEN (CONDITIONAL on the occupancy sentence) |

---

## Where it breaks, and the next welds

- **Everything collapsed onto one number again: how much tilted mass sits on bad cells.** The tail γ (coin-3 mass), the injection θ (steering-ancestor mass) and the profile TV (cell imbalance) are three views of one landing law mod a small power of 2. B₃,₂ equidistributes it. B32P can't, because its eternal cell soaks up most of the mass.
- **Weld for 517:** the calendar zero-sum theorem is an exact statement about averages over phases. If the profile-cell imbalance could be written as a phase sum of the same kind, the d ≥ 16 sentence would reduce to a calendar identity plus a variance bound.
- **The root costs a constant, not a rate.** The bad first steps (coin 3 at the root) feed S_d a one-time factor of 15 to 34. Any final theorem should start its clock at d₀ ≈ 10 and pay that factor once.
