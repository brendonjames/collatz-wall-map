# Build 540: the atlas grows to fifty, learns which of its own entries are stale, and writes down what's still open

**Folder:** `atlasv2_540/` (`ATLAS_1_540.md`, `scripts/atlas_verify540.py`, `raw/`, this file). **Read-only deps:** `hundreds501/` (the forty-entry atlas and its checker, used as the base for anchored edits), the build reports 505–539, `reposync411/`, `harness294/`.

## What's in the box

**`ATLAS_1_540.md`** is Build 501's atlas with the forty entries carried **word for word**. The checker confirms 40/40. On top of that it has:

1. **Ten new entries, two per chapter, 50 in all.**

   | entry | what it pins | origin |
   |---|---|---|
   | I.9 | fourth moment Σ_t \|G_t\|⁴ = 3^(k−1)6^(k−1) | 530 |
   | I.10 | compression threshold δ\* = 1 − log 8/log 9 | 515 |
   | II.9 | carry identity c_t = −9^(−t)(y_t + 5), free run ≤ 55 below 2^108 | 510, 519 |
   | II.10 | Key 6.1 (150/150) and Key 7.0 (193/193), τ_86 = 53, score strict 5/7, workshop 6/7 | 513, 516, 521 |
   | III.9 | six-bit weight 3: exactly 22 values across ℕ⁹ | 506 |
   | III.10 | co-weight 12 closed on all 19 top leaves | 524 |
   | IV.9 | H_max(24) = 275, 185,802,869,624 members | 505 |
   | IV.10 | the exact fat-window density and its 729/512 cut | 532 |
   | V.9 | the double valuation pin, d₀ ≥ 3 to L = 25,000 | 535 |
   | V.10 | the unique landing (306, 485) among 185,757 gate pairs | 533 |

   Each one is PROVED and/or COMPUTER-ASSISTED, as the atlas rule demands. Nothing MEASURED got in. That's why, for example, 538's flat 0.36 ratio and 536's 97.6% pruning cut are in Chapter VI as context, not in the fifty.
2. **A freshness table** (the `supersedes` gate) with five rows. Each says which newer entry overtakes which older one and what number to quote today:
   - IV.9 over IV.3;
   - III.9 over III.6 and III.7;
   - III.10 over III.2;
   - II.10 over II.8;
   - V.9 over V.4.

   The older entries stay, because they're still true. The checker confirms both ends of every row exist, and that the newer build number is later than every older one.
3. **Chapter VI, the standing open sentences.** Eight of them:
   - the two empty-cell statements;
   - Lock 5a/5b;
   - H_max(25);
   - the swap gap for every L;
   - the β₅ tail;
   - seven-bit weight 3;
   - 15x+1's foliage.

   Each is tagged OPEN or CONDITIONAL, names the build that sharpened it last, and prices the next move where there's a price.

## The checker (`scripts/atlas_verify540.py`)

It is derived from `atlas_verify501.py` by anchored edits, and it keeps all of 501's checks.

| group | count | what |
|---|---|---|
| A (structure) | 6 | 50 entries, 10 per chapter, allowed tags only, origins, pointers that exist, chapter order |
| S (sources) | 62 | every pinned constant appears verbatim in both the atlas and the origin report: 46 old rows and 16 new ones |
| L (live) | 15 | 501's nine, plus six new: the three-place product exactly, the 1-remainders, both valuation pins on every slice L < 26, the \|k\| = 1 size gap for L < 1500, the 275 and 279 walks in Fractions, the (8, 5) hit |
| F (freshness) | 6 | the table's shape and each supersedes row |
| C (Chapter VI) | 6 | eight sentences, all OPEN or CONDITIONAL, none claiming PROVED, each pointing at a build; the one table lists 50 rows |
| O | 1 | 40/40 old entries carried word for word |
| X (lethal) | 8 | a mutated m₄₄, c_closed, tag, box, H_max(24) = 276, a moved champion bit, a PROVED smuggled into Chapter VI, and the |k| = 1 size test failing below L = 9 |
| N, H | 3 | name scans of the atlas and this file, harness selftest |

`python3 -I -B atlasv2_540/scripts/atlas_verify540.py` gives **107/107 PASS** (`raw/verify.txt`). The brief asked for at least 80.

## Claim ledger

| claim | tag |
|---|---|
| the 50 atlas entries are each backed verbatim by their origin reports | COMPUTER-ASSISTED (cross-check) |
| the six new live recomputations | COMPUTER-ASSISTED (exact) |
| the freshness table and Chapter VI are consistent with the archive | COMPUTER-ASSISTED (cross-check) |
| everything in Chapter VI | OPEN or CONDITIONAL, as tagged |
