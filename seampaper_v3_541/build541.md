# Build 541: the seam paper, version 3. Nineteen anchored edits and four late fills on top of v2, Keys 6.1 and 7.0 as a new subsection, and every harvest build from 505 to 540 placed at its true strength

Folder: `seampaper_v3_541/`. Contents:

- `scripts/` and `raw/`;
- `BI_ENDED_CARRY_SEAM_v3.tex` and `BI_ENDED_CARRY_SEAM_v3.md`;
- this file.

This is version 3 of Brendon James Thomson's preprint. The concept DOI is 10.5281/zenodo.25303789, and version 1 is 10.5281/zenodo.25303790. Version 2 (502, released at 507) is the second record under the concept DOI. Version 3 adds builds 505–540.

**Read-only deps used:**

- `seampaper_v2_502/`: the v2 source, and `md502.py` as the template for `md541.py`;
- `seampaper473/`: `texcheck473.py`, the structural validator;
- the build reports of 505–540, for the number cross-checks;
- `key7arena521/`, `atlasv2_540/`, `reposync411/`, `harness294/`.

Nothing outside `seampaper_v3_541/` was written.

| file | what it does |
|---|---|
| `scripts/make_v3_541.py` | Builds v3 from the read-only v2 `.tex` by **19 anchored replacements**, then **4 fills**. Each anchor and each fill marker must occur exactly once, or the script stops. So v3 is provably "v2 plus these edits and nothing else". |
| `scripts/fill541.py` | The four paragraphs that depend on the late builds 537–539, kept apart so that the anchored edits never change. |
| `scripts/md541.py` | The Markdown edition, through pandoc, with the v3 title block. |
| `scripts/verify541.py` | 22 checks. Writes `raw/verify.txt`, `raw/texcheck.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

**No PDF.** There's no TeX engine in this container. 507 installed one in `/tmp` to compile v2, and it's gone. The `.tex` uses the same packages as v1 and v2, both of which compiled cleanly. V18 checks that no PDF is claimed.

---

## The short version

1. **v3 = v2 + 19 anchored edits + 4 fills (checked byte for byte, V7).** A lethal control (V8) feeds the builder a v2 with one anchor altered, and the builder must refuse.

   | edit | where | what |
   |---|---|---|
   | title | title block | "Version 3", builds 278–540, both DOIs, how v2 sits under the concept DOI |
   | abstract ×2 | abstract | Keys 6.1 and 7.0 in one sentence; 19 zeros, the 22-value closure and H_max(24) = 275 in the closure list |
   | whatsnew | before v2's page | a one-page "What is new in version 3" |
   | key7 | Section 3, new subsection | **Keys 6.1 and 7.0**: eight gears for 5a, eight for 5b, the score table, and the two open sentences in their one-line form |
   | key6-tau | Key 6.0 subsection | v2's "m = 83..86 rests on one certifier" becomes "rested on one certifier until build 516 closed it" |
   | beam | post-seam practice | 537: the 262k beam, the zero gain, the 15 floors and the B = 67 census (a fill) |
   | 406 ×2 | #406 single bit | ray ≥ 19 zeros, weight 54 priced (OPEN), co-weight 12 leaves, the R = 5 ray; the sum-set sieve paragraph |
   | multibit | #406 several bits | six-bit weight 3 closed at 22, seven bits (528), weight 10 (526), three bits K = 14 (527) |
   | tubes ×4 | half tube | H_max(24) closed, weight 25 incumbent, 53 decade-18 slices (a fill), the forbidden list to 10⁶, the anchored-twin reduction |
   | spine | the spine and the merge | the kin wall to t = 26 (538), the atom ladder (539), the gate ladders (533); 538 and 539 are fills |
   | units, rung, swap | units, rung 3a, swap gap | w_min(2^69) ≥ 10; the whole-line envelope and the eighth moment; the double valuation pin and the strip to 25,000 |
   | appendixA | Appendix A | the v3 gate (`cleangate542/`, MAXBUILD = 541) |

2. **Every new number is in its origin report (V14, V15).** 72 constants across 31 reports, from 557,408,600,212 down to 0.0536, have to appear verbatim in the origin build's `.md` *and* in the v3 source.

3. **The honest strengths are enforced (V16, V17).**
   - c_closed/c_open < ∞ stays CONDITIONAL. 534 narrowed it to one share, but didn't remove it.
   - |k| = 1 for every L in the swap strip is CONDITIONAL on a non-approximation bound.
   - Weight 54, 20 zeros on the ray, and the 70 dip stay OPEN.
   - The Key 7.0 score row is still strict 5/7, workshop 6/7.

4. **Name scan: 0 hits (V4, V21).** The scan runs on the raw files, again with the author and DOI lines removed, and through the CLI. A planted pair of eponyms is caught (V5).

## Size

The `.tex` has 62,673 characters, 9,619 words, 9 sections, 19 numbered statements and 9 tables, which is about 25.5 pages at 11pt (v2 was about 21). The Markdown edition has 9,283 words. Measured by `texcheck473` (`raw/texcheck.txt`).

## The checks

`scripts/verify541.py`: **22/22**.

| id | what |
|---|---|
| V1 | strict structural check of the `.tex` |
| V2 | length in the 22–30 page band |
| V3 | four broken copies (crossed environment, odd $, dangling ref to the new section, dropped brace) each fail |
| V4–V5 | name scan clean; planted eponyms caught |
| V6 | the `.md` is exactly what `md541.py` makes |
| V7 | byte-identical regeneration from v2: 19 edits, 4 fills |
| V8 | lethal: an altered anchor stops the builder |
| V9–V11 | every v2 subsection survives; the new parts are present; all ten labelled statements are still labelled |
| V12 | every statement and every new results paragraph carries a status tag |
| V13 | author and both DOIs on both editions |
| V14–V15 | every new constant is verbatim in its origin report and in the source |
| V16–V17 | honesty strings; the unchanged score row |
| V18 | no PDF claimed without a TeX engine |
| V19–V22 | texcheck, harness self-test, CLI name scan, no bytecode |

## Claims

| claim | tag |
|---|---|
| v3 is v2 plus exactly 19 anchored edits and 4 fills | COMPUTER-ASSISTED (byte-identical regeneration) |
| Every new constant is verbatim in its origin report | COMPUTER-ASSISTED |
| The paper's tags match the origin reports' tags | by construction, spot-checked in V16 |
| PDF | not built here (no TeX engine) |
