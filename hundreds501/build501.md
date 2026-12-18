# Build 501: The 500-build atlas. Forty results in five chapters, every pinned number found in its own build's report, 66/66

Folder: `hundreds501/` (`scripts/`, `raw/`, `ATLAS_1_500.md`, this file). Build 500 asked whether the key had moved. This build asks a different question: if someone walked in cold and wanted the forty results the campaign actually stands on, what would you hand them? The answer is `ATLAS_1_500.md`, plus a checker that won't let it drift from the archive.

**Read-only deps used:**

- `harness294/MASTER_BRIEF_278_474.md`, to choose the entries;
- the build reports of the 46 origin folders the atlas points to, to check them;
- `reposync411/` (namescan).

Nothing outside `hundreds501/` was written.

| file | what it does |
|---|---|
| `ATLAS_1_500.md` | 40 entries in five chapters, each with a statement, a tag, an origin and a reproduction pointer, plus a one-table index. |
| `scripts/atlas_verify501.py` | 66 checks: atlas structure, source cross-checks, live recomputations, lethals, name scan. Writes `raw/verify.txt`. |

---

## The short version

1. **Forty entries, eight per chapter (by construction, checked).**

   | chapter | what's in it |
   |---|---|
   | I. Decoupled no-go walls | Theorems about *tools*: the 8/9 > ½ overlap wall, the 3-adic countdown, product-modulus surjectivity, rational-cycle reduction, dead window potentials, the fiber-sum wall, zero-sector blindness, √288 bundling. |
   | II. Counterfeit-twin gauntlet and the Key ladder | Key 2.0's 4/4 carry tax, Key 2D's 3/4, the post-seam identity, the sign-quadrant law, the periodic-word theorem and m₄₄, the switch refund, the projected switch cube, Key 6.0. |
   | III. Single- and multi-bit #406 | The weight floor 52, co-weight D − 12 / D − 44, shadow ray ≥ 18, the direct scan to 10¹¹, the weight-2/3/4/5-bit identities, run count R ≥ 4. |
   | IV. 3/2 half tube, width resonance, renewal | The half tube to 10¹⁸, c_closed to 70 decimals, H_max(23) = 258, resonance above ½, the 62/27 width-phase law, the renewal law, the 7-coupon tie tube, the tank laws. |
   | V. Rung 3a, swap gap, {2,3} units | 0.897791, the ridge eigenvalue 3.188092634, the swap lemma, d₀ ≥ 3, the n/log log n rate, the gap theorem, w_min to 64 and ≥ 9 to 84, the log oracle C₀ ≥ 13,044.40. |

   Only PROVED and COMPUTER-ASSISTED results made the cut, and the checker enforces it. If someone sneaks a HEURISTIC tag into an entry, a lethal catches it.

2. **Every pinned number lives in two places (COMPUTER-ASSISTED, 46 source checks).** For each entry I chose the constants that would hurt most if they were wrong, from one to four per entry. Examples: m₄₄ to the last digit, c_closed to all 70 decimals, the eigenvalue bracket, the exact solution sets. The checker requires each one to appear *verbatim* both in the atlas and in the origin build's own report. That's 46 report files, so the atlas can't quote a number the archive doesn't hold.

3. **The cheap ones are recomputed live (9 checks).**
   - The weight-2, three-bit, four-bit and five-bit weight-3 identities come back out of a box (exponents < 60) exactly as quoted: {10, 12, 36}, {13, 37, 273}, {39, 85, 325, 2433}, and 20 five-bit values topped by 65637 = 3¹⁰ + 3⁸ + 3³.
   - The valuation law v₂(3^L − 1) = v₂(L) + 2 holds for every even L < 1500.
   - √(λ/4) = 0.892762.
   - m₄₄ really does free-run 44 steps.
   - The (3/4)(1/4)^(k−1) exit law sums to 1.

   The box only *replays* the closed sets. It doesn't prove them, since the proofs are the origin builds' lens and size arguments. What it shows is that the atlas copied them right.

4. **Lethals (4 checks).**
   - m₄₄ off by one isn't found in 447's report.
   - c_closed with a wrong 70th decimal gets rejected.
   - A smuggled HEURISTIC tag gets caught.
   - A box that's too small misses five-bit values.

## How I chose the forty

I went through the master brief's benchmark tables and catalogs (sections 1, 8–10) and kept a result if it passed two tests:

- **It's a door or a foundation.** A no-go that shuts a whole tool family counts. So does an exact constant or set that a later build leans on. A record that's going to be beaten next week doesn't, which is why T\* decade records and beam slopes are out.
- **It's PROVED or COMPUTER-ASSISTED in its own report.** Several favourites didn't make it on this test:
  - the 0.9068 / 0.9071 neighbour-chain match (MEASURED);
  - the 1.66 relay slope (and 475 killed it anyway);
  - the infinitely-many-forbidden-Δ statement (CONDITIONAL).

Then I sorted the survivors into the five chapters the queue named. Two chapters needed judgment calls:

- **II.8 bundles 476, 477 and 500.** On their own, 476 and 477 are halves of a half-lock. What makes them atlas-worthy is that together they're why Key 6.0 can say *exactly* where 5b is stuck.
- **IV.8 bundles 467's mod-4 law with 496's minus-one law** on three machines, because they're one mirror argument.

## A note on builds 1–277

The atlas's executable record starts at 278, because that's where `harness294/` and the per-build folders start. Older results show up only where the 278+ campaign re-proved or re-checked them. For example, the direct scan (III.4) supersedes the old n ≤ 5000 search. I'd rather point every entry at a folder you can open than cite a result whose reproduction I can't hand you.

## Claims and tags

| claim | tag |
|---|---|
| the 40 entries' statements | as tagged in the atlas (each PROVED and/or COMPUTER-ASSISTED in its origin report) |
| every pinned constant appears verbatim in its origin report | COMPUTER-ASSISTED (66/66) |
| the box replays of the weight-3 sets | COMPUTER-ASSISTED (replay only; the closures are the origin builds' proofs) |
| "top forty" is the right forty | HEURISTIC (my selection rule, stated above) |

## What I'd do next

- **An atlas-diff gate.** When a later build moves a constant (say the weight floor to 54), the checker should fail on the stale atlas line, not pass on the old one. Right now it checks presence, not "is this the latest". A small `supersedes` table per entry would fix that.
- **Chapter VI, the walls that are still standing.** The two aperiodic sentences, the Key 6.0 open sentences, base-3 R = 5 and run ≥ 6, two-bit weights 8 and 10, co-weight D − 13. Each one should be stated as sharply as Key 6.0 states 5a and 5b.
