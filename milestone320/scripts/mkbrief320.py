"""Patch MASTER_BRIEF_278_318.md -> MASTER_BRIEF_278_320.md (adds Builds 319 and 320) and resync BLINDSPOT_CHALLENGE.md to 320.
Also strips person-named labels from the prose (project rule), leaving folder and file names alone."""
import re
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_318.md').read()
def rep(o, n, cnt=1):
    global src
    assert o in src, o[:90]; src = src.replace(o, n, cnt)
def line_append(prefix, add):
    global src
    L = src.split('\n')
    for k, l in enumerate(L):
        if l.startswith(prefix):
            L[k] = l.rstrip()[:-1].rstrip() + add + ' |'; src = '\n'.join(L); return
    raise AssertionError(prefix)
rep('# Campaign document: Builds 278–318, the 41-build campaign', '# Campaign document: Builds 278–320, the 43-build campaign (Milestone 320)')
rep("`holdout317/build317.md` and `twobit318/build318.md` directly. All 41 reports are on disk (§5). It supersedes `MASTER_BRIEF_278_316.md`,",
    "`holdout317/build317.md`, `twobit318/build318.md`, `pingpongtree319/build319.md` and `milestone320/build320.md` directly. All 43 reports are on disk (§5). It supersedes `MASTER_BRIEF_278_318.md`, `MASTER_BRIEF_278_316.md`,")
rep("(Checked again at 312, 314, 316 and 318.)", "(Checked again at 312, 314, 316, 318 and 320.)")
rep("- Build 300 aimed the dual pincer", """- Build 319 pushed Build 293's weight tree from K = 44 to **K = 49 (1.12·10¹¹ nodes, every one exact)** with a multi-core engine that reproduces 293 node for node at every K ≤ 44: **weight ≤ 49 ⇒ ≤ 78 long steps, s_min exact to m = 78 (s_min(78) = 48), s_min(79) ≥ 50**. It added a handoff meter, w_hand(h) = least weight of a word with ≥ h handoffs (exact to h = 54, w_hand(54) = 49), and PROVED w_hand → ∞ ⟺ no infinite positive relay. Inside the tree the cheap child's letter is a fair coin (49.87% switches), so weight does not feel the 1/7 handoff starvation: the coin model prices a handoff at 0.8154 bits (0.907 measured at h = 54) against 0.5219 bits per step. Records: 293's 70-step champion has a 72-step heir at weight 45; a new family with a 12-step single-letter core holds m = 75 and 78. The 7, 1, 7, 1 condition is sharpened to "the next run can hand off". B₅ control to K = 26 (M = 98): same theorem, about 2.2× cheaper prices.
- Build 320 closed Build 308's weight-2 identity **for all exponents, by hand: 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ has exactly 10 = 2 + 8 = 1 + 9, 12 = 4 + 8 = 3 + 9 and 36 = 4 + 32 = 9 + 27 (PROVED)**. Parity and mod 8 pin i ∈ {1, 2}; a ≥ 3 dies to one prime relay 27 → 19 → 7 (2 never hits −1 mod 7); a ∈ {0, 1} fall to "two powers of 2 two apart are 2 and 4"; a = 2 reduces to 2ʲ − 9ᶜ = 7 and 2ʲ − 3ᵇ = 5, killed by subtracting the true anchor (16 − 9, 32 − 27) and relaying the exact valuations through 7, 73 and 19, 757. The continued-fraction bound of 308 is no longer needed. The base-5 twin 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ is also closed: only 6 = 1 + 5 and 130 = 2 + 128 = 5 + 125 (a ≥ 2 by the relay 41 → 13 → 61; a = 1 by an 11-prime certificate found by the relay engine, each step a one-line order check).
- Build 300 aimed the dual pincer""")
rep("infinite relay ⟺ an aperiodic ping-pong chain of moving 2-adic clock targets (310).",
    "infinite relay ⟺ an aperiodic ping-pong chain of moving 2-adic clock targets (310); w_hand(h) → ∞ ⟺ no infinite relay (319).")
rep("multi-bit catalogs (j ≤ 10⁵, k ≤ 5000), weight-2 identity below 10¹⁵³¹.", "multi-bit catalogs (j ≤ 10⁵, k ≤ 5000), **weight-2 identity for all exponents: only 10, 12, 36 (320, PROVED by hand); base-5 twin only 6, 130 (320)**.")
rep("B₃,₂: weight ≤ 44 ⇒ ≤ 70 long steps;", "B₃,₂: weight ≤ 49 ⇒ ≤ 78 long steps (319; was ≤ 44 ⇒ ≤ 70 in 293);")
rep("| Benchmark | Before 278 | After 288 | **After 318** | Status |", "| Benchmark | Before 278 | After 288 | **After 320** | Status |")
line_append('| **Multi-bit #406**', '. **320: weight 2 = {10, 12, 36} now PROVED for every j by hand (no size bound)**')
rep("| **Weight-2 identity** 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ | — | — | **i ∈ {1,2}, a = 0 or 1 + v₃(j − i) (PROVED); only 2+8, 4+8, 4+32 for all j < 10¹⁵³¹ via 2,998 exact partial quotients of log₂3; all j OPEN** (308) | PROVED + COMPUTER-ASSISTED |",
    "| **Weight-2 identity** 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ | — | — | **CLOSED FOR ALL EXPONENTS (320): exactly 10, 12, 36.** i ∈ {1, 2} by mod 8; a ≥ 3 killed by 27 → 19 → 7; a = 2 by the anchor relays (16 − 9 = 7 through 7, 73; 32 − 27 = 5 through 19, 757); a ≤ 1 by hand. Base-5 twin 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ: exactly 6 and 130 (a ≥ 2 by 41 → 13 → 61; a = 1 by an 11-prime certificate). Before: only below 10¹⁵³¹ via 2,998 partial quotients of log₂3 (308) | PROVED (base 3 by hand; base 5 with a machine-found certificate) |")
line_append('| B₃,₂ binge price s_min(m)', '. **319: K = 49 exhausted (1.12·10¹¹ nodes, 8.3× faster engine, exact match to 293 for all K ≤ 44): weight ≤ 49 ⇒ ≤ 78 long steps, s_min exact to m = 78 (s_min(78) = 48), s_min(79) ≥ 50; growth 1.70240 to K = 49**')
line_append('| **s_min → ∞ ⟺ no infinite positive relay**', '. **319: also w_hand(h) → ∞ ⟺ no infinite positive relay (PROVED); w_hand exact to h = 54 (w_hand(54) = 49); handoff price 0.8154 bits (HEURISTIC) vs 0.907 measured; cheap-child letter a fair coin (49.87%)**')
line_append('| **Ping-pong handoff law** (310)', '. **319: every tree record to K = 49 obeys it; sharpened: u ≡ 7/1 mod 8 is the condition for the next run to hand off. Records: 72 steps (weight 45, 293\'s champion + 1 bit), 75 and 78 steps (weights 46, 48, a 12-step single-letter core)**')
rep("15. **Cycle-sign theorem for B₃,₂", """45. **The weight meter cannot see handoff starvation (319, PROVED equivalence + MEASURED coin).** w_hand(h) → ∞ is one more exact re-metering of the empty cell, and the cheapest words hand off about every other step because the cheap child's letter is a fair coin. The 1/7 survival law is a density statement; it never shows up as a weight surcharge, so handoff counts can't be turned into a floor that is any easier than s_min itself.

46. **Anchor relays close fixed-gap {2,3} equations (320, PROVED).** Once the case split fixes the gap, 2ʲ − 3ᵇ = d, subtracting a true solution turns it into C₁(2ᵘ − 1) = C₂(3ᵛ − 1); the two exact valuations pin u and v into narrow classes, and a short chain of primes (each a one-line order check) leaves no class standing. The weight-2 identity is closed for all exponents this way, with no size bound. The method only works when the gap is fixed; it says nothing about #406's unbounded weight, where the number of terms grows.

15. **Cycle-sign theorem for B₃,₂""")
rep("## 4. Audit 269 tally, Builds 278–318", "## 4. Audit 269 tally, Builds 278–320")
rep("| **A** (local, digit-level, or a meta no-go on a tool class) | ", "| **A** (local, digit-level, or a meta no-go on a tool class) | weight-2 identity for all exponents, base-5 twin, anchor-relay method (320); multi-core tree engine, next-run reading of the 7, 1, 7, 1 law (319); ")
rep("| **C** (statistics and magnitudes, killed by controls) | ", "| **C** (statistics and magnitudes, killed by controls) | fair handoff coin, top-shell shares, handoff price 0.8154 (319); ")
rep("| **D** (finite window or finite description) | ", "| **D** (finite window or finite description) | weight ≤ 49 ⇒ ≤ 78 long steps, w_hand to h = 54, B₅ tree to K = 26 (319); ")
rep("| **Empty cell** | **Still empty.**", "| **Empty cell** | **Still empty** (re-metered once more by w_hand, 319).")
rep("## 5. Where everything lives (278–318)", "## 5. Where everything lives (278–320)")
rep("controls `scripts/plant.py`); this file is `harness294/MASTER_BRIEF_278_318.md` |",
    "controls `scripts/plant.py`); `harness294/MASTER_BRIEF_278_318.md` |\n| 319 | `pingpongtree319/` | `build319.md` (multi-core tree `scripts/macrotree319.c`, B₅ port `scripts/macrotreeB5.c`, record decomposer `scripts/verifydeep319.py`, controls `scripts/controls319.py`, `scripts/brute319.py`, coin `scripts/coin319.py`, model `scripts/model319.py`, tables `scripts/analyze319.py`) |\n| 320 | `milestone320/` | `build320.md` (arithmetic checks + census `scripts/milestone320.py`, relay engine `scripts/cascade320.py`, cases `scripts/relays320.py`, controls `scripts/controls320.py`, this patcher `scripts/mkbrief320.py`); this file is `harness294/MASTER_BRIEF_278_320.md` |")
rep("| File | State (checked in Build 318) |", "| File | State (checked in Build 320) |")
rep("**SELFTEST PASSED** (re-run in 318)", "**SELFTEST PASSED** (re-run in 320)")
rep("| `MASTER_BRIEF_278_318.md` | this file; supersedes 278_316, 278_314,", "| `MASTER_BRIEF_278_320.md` | this file (Milestone 320); supersedes 278_318, 278_316, 278_314,")
rep("**State of the empty cell after 41 builds.**", "**State of the empty cell after 43 builds.**")
# BLINDSPOT_CHALLENGE line in section 6
L = src.split('\n')
for k, l in enumerate(L):
    if l.startswith('| `BLINDSPOT_CHALLENGE.md` |'):
        L[k] = "| `BLINDSPOT_CHALLENGE.md` | **resynced to Build 320**: Rung 3(b) now lists the live #406 rungs (weight 16, co-weight s = 8, run count R = 4, two-bit weight 4 with i ≥ 301); Rung 4's do-not-resubmit list gains w_hand → ∞ (319), the K = 49 tree and the all-exponent weight-2 closure (320). Pre-320 copy in `raw/BLINDSPOT_CHALLENGE_pre320.md`; earlier copies `raw/BLINDSPOT_CHALLENGE_pre303.md`, `raw/BLINDSPOT_CHALLENGE_pre300.md` |"
src = '\n'.join(L)
src = src.rstrip('\n') + """

Builds 319–320 close the milestone. The B₃,₂ weight tree reaches K = 49, and the new handoff meter turns out to be one more exact face of the same empty cell: weight cannot see the 1/7 starvation, because the cheap child's letter is a fair coin. On the {2,3} side, the weight-2 identity is now closed for every exponent by a one-page hand proof. The case split fixes the gap between the two powers, and once the gap is fixed, anchor relays through a handful of primes finish it. That is exactly the move #406 never allows, because its number of terms is unbounded. The empty cell is still empty.
"""
# --- strip person-named labels from prose (not from paths)
subs = [("Cramér constant", "large-deviation constant"), ("Cramér threshold", "large-deviation threshold"),
        ("real-exponent Hölder rate", "real-exponent moment-interpolation rate"), ("quadratic Hölder table", "quadratic moment-interpolation table"),
        ("real Hölder exponent", "real moment-interpolation exponent"), ("Hölder engine", "moment-interpolation engine"),
        ("Hasse-at-2", "2-adic local check"), ("Hadamard tautology", "determinant tautology"), ("Hankel ranks and determinants", "lag-matrix ranks and determinants"),
        ("Walsh spectrum", "±1-character spectrum"), ("exact double-product Fourier sum", "exact double-product frequency sum"),
        ("Wronskian, convex", "cross-determinant, convex"), ("prefix-ghost Wronskian", "prefix-ghost cross-determinant"),
        ("Diophantine exponent", "approximation exponent"), ("Cantor set", "{0,1}-digit set"), ("Cantor form", "{0,1}-digit form"), ("Cantor-set", "{0,1}-digit-set")]
for a, b in subs: src = src.replace(a, b)
left = [w for w in ('Cramér', 'Hölder', 'Hasse', 'Hadamard', 'Walsh', 'Fourier', 'Lyapunov', 'Kőnig', 'Baker', 'Nagell', 'Ramanujan', 'Catalan') if w in src]
print('named labels still in prose:', left)
open(H + 'MASTER_BRIEF_278_320.md', 'w').write(src)
# ---------------- BLINDSPOT_CHALLENGE resync
c = open(H + 'BLINDSPOT_CHALLENGE.md').read()
def crep(o, n):
    global c
    assert o in c, o[:80]; c = c.replace(o, n)
crep("Benchmarks below are synced to Build 306.", "Benchmarks below are synced to Build 320.")
crep("a real (non-integer) Hölder exponent r = 2.8", "a real (non-integer) moment-interpolation exponent r = 2.8")
crep("""- weight 14 (weights up to 12 are closed after Build 297, so wt₃ ≥ 14), or
- co-weight s = 6 (s ≤ 5 is closed after Build 297, so wt₃(2ⁿ) ≤ D − 6).
- run count R = 3: 2ⁿ ∈ 𝒞₃ with exactly 3 blocks of 1-trits (R ≤ 2 is closed after Build 302, so runs ≥ 3). Build 302 reduced R = 3 to 30 "ghost threads": copies of the n = 8 relation 513 = 27 − 243 + 729 with exponents slid by a common period plus zero pairs. No congruence sieve can see these. The one-pair ghost 2⁹(2^a − 1) = 3^y(3^c − 1) is dead by an exact-valuation ping-pong through 193 and 257. A winning entry kills the multi-pair ghosts.""",
"""- weight 16 (weights up to 14 are closed after Build 311, so wt₃ ≥ 16), or
- co-weight s = 8 (s ≤ 7 is closed after Build 311, so wt₃(2ⁿ) ≤ D − 8), or
- run count R = 4 (R ≤ 3 is closed after Build 313, so runs ≥ 4; R = 3 needed the exact-valuation ping-pong through 193 and 257 for the n = 8 ray), or
- two-bit #406 weight 4 with i ≥ 301 (Build 318 closed i ≤ 300 and weights 3, 5, 7 for every j; Build 320 closed weight 2 for every exponent by anchor relays).""")
crep("- **Finite levels are not enough.** Weight ≤ 44 forces ≤ 70 long steps, whatever the size (Build 293).",
     "- **Finite levels are not enough.** Weight ≤ 49 forces ≤ 78 long steps, whatever the size (Build 319; ≤ 44 ⇒ ≤ 70 in Build 293).")
crep("Closing more weight levels is not a Rung 4 answer. Weight floor ≥ 14 (297),", "Closing more weight levels is not a Rung 4 answer. Weight floor ≥ 16 (311), co-weight ≤ D − 8 (311), runs ≥ 4 (313),")
crep("- **Potential arguments are dead below log y.**", """- **Handoff counts are the same cell.** w_hand(h) → ∞ (least weight of a relay word with ≥ h handoffs) is equivalent to "no infinite relay" (Build 319). The cheap child's letter is a fair coin, so handoffs cost no more weight than straight steps; a handoff floor is not easier than s_min.
- **Fixed-gap {2,3} identities close by anchor relays** (Build 320: 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ for all exponents). That works because the gap is fixed; it does not transfer to unbounded weight.
- **Potential arguments are dead below log y.**""")
crep("including the 194-bit, weight-44, 70-step record);", "including the 194-bit, weight-44, 70-step record; Build 319's 227-bit, weight-48, 78-step record is a candidate addition, not yet in the shipped grader);")
crep("**Cantor form (useful, not a proof).**", "**{0,1}-digit form (useful, not a proof).**")
open(H + 'BLINDSPOT_CHALLENGE.md', 'w').write(c); print('ok')
