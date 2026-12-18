# Build 502: The seam paper, version 2. Sixteen anchored edits on top of v1, five new numbered statements, two queue claims taken down to their true strength, 17/17

Folder: `seampaper_v2_502/`. Contents:

- `scripts/` and `raw/`;
- `BI_ENDED_CARRY_SEAM_v2.tex` and `BI_ENDED_CARRY_SEAM_v2.md`;
- this file.

This is version 2 of Brendon James Thomson's preprint. The concept DOI is 10.5281/zenodo.25303789, and version 1 is 10.5281/zenodo.25303790. Version 1 was assembled at Build 473 from builds 278–472. Version 2 adds 475–501.

**Read-only deps used:**

- `seampaper473/`: the v1 source, its `texcheck473.py`, and its `md473.py` as the template for `md502.py`;
- `key6milestone500/` and `hundreds501/`;
- the build reports of 476, 478, 482, 483, 486–488, 490, 493–495, 497, 499 and 500, for the number cross-checks;
- `reposync411/` and `harness294/`.

Nothing outside `seampaper_v2_502/` was written.

| file | what it does |
|---|---|
| `scripts/make_v2_502.py` | Builds v2 from the read-only v1 `.tex` by **16 anchored replacements**. Each anchor must occur exactly once, or the script stops. So v2 is provably "v1 plus these edits and nothing else". |
| `scripts/md502.py` | The Markdown edition, through pandoc, with the v2 title block (author credit, both DOIs). |
| `scripts/verify502.py` | 17 checks. Writes `raw/verify.txt` and `raw/texcheck.txt`. |
| `BI_ENDED_CARRY_SEAM_v2.tex` / `.md` | The paper: about 21 pages at 11pt (v1 was 17.4), 8 sections, 19 tagged statements, 8 tables. |

**No PDF.** There's no pdflatex, tectonic, xelatex or lualatex in this container. v1 had the same limit. So the strict structural validator from 473 stands in for compilation, and the verifier checks that no PDF is claimed (V16). The `.tex` uses only `article`, `amsmath`/`amssymb`/`amsthm`, `booktabs`, `longtable`, `array`, `geometry` and `hyperref`, all unchanged from v1, which compiled cleanly where a TeX engine was available.

---

## The short version

1. **v2 = v1 + 16 anchored edits (checked byte for byte, V7).** I didn't retype the paper. `make_v2_502.py` reads v1 and applies the edits one at a time. Each edit is pinned to a unique anchor string, so the verifier can regenerate v2 from v1 and compare bytes. Every one of v1's 21 subsections survives (V8). The edits:

   | edit | where | what |
   |---|---|---|
   | title | title block | "Version 2"; author Brendon James Thomson; concept DOI and v1 DOI; builds 278–501 |
   | abstract ×3 | abstract | the rebuilt half-locks; wt₃ ≥ 52 and the ray ≥ 18; the q/2 open growth and the swap gap to L = 5000 |
   | whatsnew | after the contents | a one-page "What is new in version 2", including a **Corrections** paragraph |
   | key6 | Section 3, new subsection | **Key 6.0**: four new numbered theorems (lattice identity and word bijection, switch refund, horizon-free block factor with the ρ⁴ shot bound, pre-seam size cap), the 5.0/6.0 score table, the two sharpened open sentences |
   | beam | post-seam practice | W = 131,072, L(150) = 23,379, 79 new floors |
   | 406 ×4 | #406 single bit | the weight floor at 52 replaces the OPEN weight-52 row; the 2⁸ ray closed for 11–17 zeros; D − 13 priced (484); new paragraphs on 482 and 483 |
   | multibit | #406 several bits | six-bit a = 0 exact set, a ≥ 1 forcing g, h ≤ 17 (486); the two signed reach polynomials for every even n (487) |
   | tubes ×2 | half tube | H_max(23) = 258; the on-chain birth law; the 275 incumbent on 40.9% of K = 24; the 33 decade-18 slices; a new paragraph on open growth above q/2 (494) |
   | units-swap-rung | {2,3} units | the largest-gap **lemma** (490) with the 65..84 bracket; a new **swap gap** subsection (428, 466, 495); a new **Rung 3a: the ridge window** subsection (458, 488) |
   | appendixA | Appendix A | the v2 gate (MAXBUILD = 502, run from `cleangate503/`, target 1,650+), and both DOIs |

2. **Every new number is in its origin report (V13, V14).** 32 constants across 14 reports, from 9,323 and 2,732 to 4.00616, 0.970415 and 23,379. Each one has to appear verbatim in the origin build's `.md` *and* in the v2 source.

3. **Two queue phrasings are corrected in the paper itself.**
   - **"PROVED c_closed/c_open < ∞ on 5/4, 7/4, 9/8".** 494 didn't prove that. It proved open growth > q/2 on all three tubes and the one-piece lemma on 5/4 and 9/8, which gives S_closed/S_open ≤ 1 + 2n/q. Finiteness still needs uniform window growth. The paper tags it CONDITIONAL, and V15 enforces that.
   - **"m = 1..86 dual-certified τ\*".** The independent re-certification reaches m = 82. For m = 83..86 the archive has one certifier. The paper says so in the Key 6.0 subsection and in the Corrections paragraph.

   The 488 result is stated honestly too. The window half is a theorem, the generic part of the period is OPEN, so 0.897791 stands and 0.8927645 is CONDITIONAL.

4. **Name scan: 0 hits, raw and exempted (V4).** The scanner runs twice: once on the files as they are, and once with the author and DOI lines removed (the queue's exemption). Both are clean. The planted-eponym lethal is still caught (V5).

## The checks

| id | what | result |
|---|---|---|
| V1 | strict structural check (braces, environments, `$`, `\ref`/`\label`, macros) | PASS |
| V2 | length 18–25 pages at 11pt | 21.4 |
| V3 | four lethal mutations of the `.tex` each fail the structural check | 4/4 |
| V4 | name scan, raw and exempted | 0 / 0 |
| V5 | planted eponyms caught | 2 |
| V6 | `.md` = `md502.py` output, byte for byte | PASS |
| V7 | `.tex` = v1 + 16 edits, byte for byte | PASS |
| V8 | all 21 v1 subsections survive | PASS |
| V9 | the five v1 parts + "What is new" + "Key 6.0" | PASS |
| V10 | labels: 5 no-go labels + `thm:lattice`, `thm:refund`, `thm:horizon`, `thm:sizecap`, `lem:gap` | PASS |
| V11 | every one of the 19 statements carries a tag | PASS |
| V12 | author credit and both DOIs on both editions | PASS |
| V13 | 32 new constants in their 14 origin reports | PASS |
| V14 | the same constants quoted in v2 | PASS |
| V15 | the two honesty corrections are in the text | PASS |
| V16 | no TeX engine, so no PDF claimed | PASS |
| V17 | `texcheck473` passes, `raw/texcheck.txt` | PASS |

## Claims and tags

| claim | tag |
|---|---|
| v2 is v1 plus exactly 16 edits | COMPUTER-ASSISTED (byte regeneration) |
| every new number is the origin build's own | COMPUTER-ASSISTED (32/32) |
| v2 compiles | OPEN here (no engine); structural validator PASSED |
| the mathematical content of each new statement | as tagged in the paper, inherited from builds 475–500 |

## What I'd do before uploading v2

1. **Compile it on a machine with TeX** and eyeball the five new statements and the new Key 6.0 score table. The structural check catches what breaks a build, not what looks bad on a page.
2. **Fill in the gate count.** Appendix A gives the v2 gate's *target* (1,650+), because the gate runs in Build 503, after this manuscript. Once 503 posts its number, a one-line edit to Appendix A (a 17th anchored edit) makes it exact.
