# Build 569: the entry-delay atlas, or how long a subtree takes to forget where it started

**Short version: I grew the full relay subtree under 54 different roots on B₃,₂ (to depth 30), 29 roots on B32P (to depth 28), and the same 54 B₃,₂ roots again with the digit clock started 8 places later (E0 = 8, depth 28). For every root I measured the entry depth m*. That is the first depth from which both ceilings hold at every deeper level: C_2 at tilt ρ = 4/7 at most C* ≈ 0.0192, and C_2 at tilt ρ² at most 1/75. The headline is that m* barely cares about the root's free run r. On B₃,₂ the least-squares fit is m* ≈ 0.27·r + 23.5. Every root that entered cleanly did so by depth 27, whatever its r, so the envelope m* ≤ 0·r + 27 already covers them. The ρ ceiling is never the problem: every root clears it by depth 8–20. All the delay comes from the ρ² ceiling. The test the brief asked for, "m* ≤ αr + d0 once m clears r + 16", comes out backwards from how it was posed. Roots with big r (r ≥ 10) do enter by r + 16, because r + 16 is already past 26. Roots with small r mostly don't, because they still need until about 26. So the delay is a fixed lag, not a lag proportional to r. Six B₃,₂ roots never enter by depth 30. Four of them are structured roots built from powers of 5 and 9, which keep a lopsided mod-4 profile.**

No 6/7 claim. These are finite-depth measurements, so every m* is MEASURED, not proved. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `subtreedelay569/`. Read-only deps: `jointtilt559/` (the walker this one is cloned from and the m* definition), `bootstrap556/raw/P3.json` (C*), `agebound558/` (the two ceilings), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C was compiled and run only in `/tmp/b569_w`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/entry569.c` | Arbitrary-root subtree walker. For each root it writes the exact count of nodes at each (depth, image mod 4, cost). Unsigned 128-bit with an overflow guard (none fired). One OpenMP thread per root. |
| `scripts/p569.py` | Exact analysis: per-root C_2 at both tilts at every depth, entry depth m*, fits and envelopes. Writes `raw/B.txt`, `raw/B.json`. |
| `scripts/verify569.py` | Fresh-code verifier, writes `raw/verify.txt`. |
| `raw/roots_*.txt` | Root lists: g9k / g5k (B₃,₂) and g7k (B32P) are structured roots with free run growing in k; rnd are random roots picked by free run. |
| `raw/walk_*.txt.gz` | Walker output for each run. |

---

## B1. What m* measures (definition)

Start the relay tree at an arbitrary positive image z0 instead of at 0. At each depth m, weight every node by ρ^cost and look at how that weight spreads over z mod 4. C_2 is the excess collision rate of that spread: it is 0 for a perfectly flat spread and up to 3 for a spread that sits on one residue. Do the same at tilt ρ². The subtree has *entered* at depth m* if from m* to the bottom of the walk both C_2 values stay under their ceilings. An entry later than D − 3 is flagged as an *edge* entry ("e" in the tables), because only one or two depths confirm it.

## B2. The atlas (MEASURED, exact Fractions)

| run | roots | depth | clean entries | edge | never | fit m* ≈ | envelope with α = 0 |
|---|---|---|---|---|---|---|---|
| B₃,₂, E0 = 0 | 54 | 30 | 35 | 13 | 6 | 0.27·r + 23.5 | m* ≤ 27 |
| B32P, E0 = 0 | 29 | 28 | 14 | 6 | 9 | 0.63·r + 18.7 | m* ≤ 24 |
| B₃,₂, E0 = 8 | 54 | 28 | 19 | 24 | 11 | 0.54·r + 19.5 | m* ≤ 25 |
| B₃,₂ deep list (replay) | 23 | 30 | 12 | 7 | 4 | 0.42·r + 21.6 | m* ≤ 27 |

The deep root list turned out to be a subset of the main B₃,₂ list with the same depth. So that row is a replay, not new information. Every shared root got the identical m*, which at least shows the walker is deterministic across runs.

**"Once m clears r + 16":** of the 53 B₃,₂ roots with r + 16 ≤ 30, only 11 had entered by depth r + 16. Every one of those 11 has r ≥ 3, and most have r ≥ 10. Small-r roots wait until about 26 anyway.

## B3. What the numbers are saying (HEURISTIC)

The ρ ceiling (C* ≈ 0.0192) is crushed early. At depth 30 the ρ-tilted C_2 rounds to 0.0000 for every root. The ρ² ceiling at 1/75 is the bottleneck. Under ρ² the weight piles onto the cheapest paths, so the effective number of paths carrying the mass is far smaller. The mod-4 spread of a few dozen heavy paths is just noisy. In other words, m* is mostly "how deep before the ρ²-heavy part of the subtree has enough independent paths for its mod-4 noise to fall under 1/75". That depends on the depth and the tilt, not on how long the root stayed at 3 mod 4. So it is a constant lag.

The free run r of the root only matters while the subtree is still inside that run, which is the first r levels. After that the root is forgotten fast. That part matches the brief's picture of the relay "forgetting" its start.

## B4. The roots that never enter (MEASURED)

On B₃,₂ at E0 = 0 the six never-entering roots are g5k3 and g5k5, g9k5, g9k6 and g9k7, and one random root (rnd9). The g9k roots are the extreme ones: C_2 at tilt ρ² is 0.45, 0.16 and 0.17 at depth 30, against the 1/75 ceiling. These roots are built so that the free run grows with k. Their subtrees seem to inherit a mod-4 bias from the arithmetic of 9^k that 30 levels don't wash out. Whether depth 40 or 50 would wash it out is OPEN. The walker caps at depth 32, and images stay under 2^124.

On B32P, 9 of 29 roots never enter, including the cheapest ones (g7k0, g7k1, rnd0, rnd1). That is the ghost corridor again: low-r roots on B32P fall into the cheap path that never mixes. The roots that do enter on B32P do so a bit *earlier* than on B₃,₂. That is not good news for B32P: the subtrees that escape the corridor are fine, but the corridor never drains (see build 568, A3).

## Where it broke

- The α·r + d0 bound with α > 0 is the wrong shape. The data says d0 ≈ 26–27 with α ≈ 0.
- One in nine B₃,₂ roots doesn't enter by 30, and more than a third of the entries are edge entries. So depth 30 is just barely deep enough to see the lag, not to pin it down.
- The E0 = 8 run is noisier (24 edge entries out of 54) only because it stops at depth 28. Two levels less to confirm an entry costs a lot of clean entries.

## Honest tag table

| claim | status |
|---|---|
| exact per-root (depth, mod 4, cost) tables to depth 30/28 | COMPUTER-ASSISTED (2^d sanity, Python re-walk to depth 11) |
| every m* and free run listed in `raw/B.txt` | COMPUTER-ASSISTED (recomputed exactly by the verifier) |
| ρ ceiling met by depth 8–20 at every root | MEASURED |
| m* is roughly constant (≈ 26) rather than growing with r | MEASURED |
| constant lag explained by ρ² path scarcity | HEURISTIC |
| m* ≤ α·r + d0 for all roots | OPEN (6 B₃,₂ roots unentered at 30) |
| 6/7 | not claimed |

## Next weld

Give the never-entering g9k roots their own deep run, at depth 40 or more with a 192-bit walker. If their ρ² C_2 keeps sitting at 0.15–0.45, that's a structured family that a uniform-entry argument has to handle separately.
