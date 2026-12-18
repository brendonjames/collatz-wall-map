# Build 507: the version-2 release. Six-bit weight 3 and the weight-24 half tube go in as PROVED + COMPUTER-ASSISTED, the gate reads 1,947/1,947 across 98 suites, and the PDF and the supplement zip are built and tested from a fresh unzip

Folder: `v2release507/`. Contents: `scripts/`, `raw/`, `release/`, the release paper (`BI_ENDED_CARRY_SEAM_v2.tex`, `.md`), `ATLAS_1_506.md`, this file.

**The one authorized file outside it:** `harness294/MASTER_BRIEF_278_507.md`.

**Read-only deps used:**

- `seampaper_v2_502/` (the v2 source and `md502.py`), `hundreds501/` (the 1–500 atlas and its checker), `harness294/MASTER_BRIEF_278_504.md`;
- `cleangate503/` (the gate this build derives its own from);
- `halfk24close_505/` and `sixbitclose_506/` (the two closures), every folder 416–506 (run live inside the gate's scratch copy);
- `seampaper473/` (`texcheck473.py`), `reposync411/` (the name scanner), `zenodopack475/` (the version-1 pack, as the pattern for this one).

Nothing in 1–506 was written. The gate's output went to `/tmp/gate507out` first and was copied into `raw/gate507/` only after the post-gate re-hash. The PDF was compiled in `/tmp`, and the zip was written to `release/` and tested in `/tmp`.

| file | what it does |
|---|---|
| `scripts/make_gate507.py` | Derives `clean_gate507.py` from the read-only `clean_gate503.py` by 10 anchored edits, each marked G507. |
| `scripts/clean_gate507.py` | The gate. `clean_gate507.py OUTDIR [MAXBUILD]`, default 506. Needs root for `unshare -m`. |
| `scripts/prepare_gate507.sh` | Builds `/tmp/notex507`, the current search path minus the TeX engines (see "Two premises" below). |
| `scripts/make_v2_507.py` | The release `.tex` from 502's by 32 anchored edits: 20 typesetting, 12 content. The gate numbers are read from `raw/gate507/`, never typed. |
| `scripts/md507.py` | The Markdown edition (502's `md502.py`, with the tables handed to pandoc as plain `tabular`). |
| `scripts/make_atlas507.py` | `ATLAS_1_506.md` from the 1–500 atlas by 9 anchored edits. |
| `scripts/atlas_verify507.py` | 501's 66 checks carried forward, plus 8 more for 505 and 506: 74/74. |
| `scripts/brief507.py` | `harness294/MASTER_BRIEF_278_507.md`: the 278–504 brief verbatim plus section 12. |
| `scripts/pack507.py` | Writes `release/carry_seam_v4_507_supplement.zip` (475's `pack475.py`, carried forward). |
| `scripts/verify507.py` | 25 checks. Writes `raw/verify.txt`. |
| `release/BI_ENDED_CARRY_SEAM_v2.pdf` | The paper, 20 pages. |
| `release/carry_seam_v4_507_supplement.zip` | The supplement. |
| `release/README_SUPPLEMENT.md` | The supplement's front page (also inside the zip). |

---

## The short version

1. **The gate PASSED: 1,947/1,947 live checks across 98 suites (COMPUTER-ASSISTED).** 8,567 archive files were hashed before and after, with **0 changed, 0 new, 0 missing** and no new bytecode. 505 ran live at 18/18 and 506 at 40/40. Three fault injections were caught.

2. **Six bits against three trits is promoted to PROVED + COMPUTER-ASSISTED** in the paper (a new row, a mechanics paragraph and a tagged theorem listing all 22 values) and in the atlas (entry III.7 now covers five and six bits).

3. **The weight-24 half tube is promoted to PROVED + COMPUTER-ASSISTED** in the paper (the 40.9% row is gone, replaced by H_max(24) = 275 over all 185,802,869,624 starts, a mechanics paragraph and a tagged theorem) and in the atlas (entry IV.3 now covers K = 23 and K = 24).

4. **Appendix A quotes the gate's own numbers:** 1,947/1,947 across 98 suites, 8,567 files, 512 s. The "more than 1,650" target is gone, and the abstract's "more than one thousand checks" is now "1,947 checks".

5. **The PDF:** 20 pages, author Brendon James Thomson in the title block and the PDF metadata, both DOIs on page 1. All 20 pages were looked at, and the final pdflatex pass reports 0 overfull boxes.

6. **The zip** is under 95 MB, keeps the 3 snapshot `.pyc` files and the 7 `.bin` files the gate reads, and carries `prepare_gate507.sh`. Unzipped into an empty folder in `/tmp`, bound over the project path and gated, it PASSED with the same 1,947/1,947 (`raw/fresh_unzip_gate.txt`).

## Two premises that did not hold, and what I did

**"1,922/1,922 across 96 suites" was the wrong target.** That figure is 503's 1,864 plus 505's 18 and 506's 40. But the gate's MAXBUILD is a ceiling, not a list. Run to 506, it also picks up 503's own checker (12) and 504's (13). That makes 1,864 + 12 + 13 + 18 + 40 = **1,947 across 98 suites**, and that is the number the paper quotes.

**The unchanged 503 gate cannot pass at MAXBUILD 506.** Run 1, exactly as the brief asked (`clean_gate503.py /tmp/gate507out 506`), read **1,933/1,934, NOT PASSED**, with the archive untouched. It is kept in `raw/gate507_run1/`. Both reds are on the gate's side:

| red suite | cause |
|---|---|
| 497: ?/? | its checker calls a prebuilt `/tmp/tree497` and never compiles it. The 503 session happened to have one, just like `/tmp/tree468` before it. |
| 503: 11/12 | 503's own V12 asks that `/tmp/cg472` not exist. The gate's prerequisite scan creates that empty folder, and the gate removes it only after every suite has run. So inside its own gate, 503 can never be green. |

So I did what 503 did with 472's gate: fixed the gate, not the verifiers. `clean_gate507.py` is the 503 gate plus 10 anchored G507 edits:

- the empty `/tmp/cg472` is removed straight after the scan;
- `/tmp/tree497` is built from `streambeam497/scripts/tree497.c` if missing;
- the gate's own folder is `v2release507/`, so `cleangate503/` is now hashed and protected like every other folder;
- the scratch root is `/tmp/cg507`, and the default MAXBUILD is 506;
- the rest is naming.

V6 regenerates it byte for byte. Run 2 is the passing run in `raw/gate507/`.

**A TeX engine turns 502's V16 red.** 502's checker asks "a TeX engine is present ⇔ 502's folder holds a PDF". 502 was written without TeX and holds no PDF. This build installed TeX to compile the paper, and 502 is read-only. So the gate ran with `PATH=/tmp/notex507`, the normal search path minus `pdflatex` and `lualatex`. The supplement ships `prepare_gate507.sh` for anyone gating on a machine with TeX, and the README and Appendix A both say why.

## The paper's 32 edits

The **20 typesetting edits** are the ones the version-1 upload needed:

- `fontenc`/`lmodern`/`microtype`;
- the unused `\tag@` macro removed, since it clashes with `amsmath` and stops compilation;
- six tables set full-width with `tabularx`;
- an unbreakable COMPUTER-ASSISTED tag;
- plain-text bookmarks for the section titles with math in them;
- four capitalised subsection titles;
- the title's line breaks, line-breaking tolerances, and the PDF metadata.

None of them changes any mathematics.

The **12 content edits:**

| edit | what |
|---|---|
| author line | builds 278–506; release edition at build 507 |
| abstract ×2 | the 22 six-bit solutions and H_max(24) = 275; the gate count 1,947 |
| what's new ×3 | builds 475–506; the six-bit closure; the K = 24 closure |
| #406 table | the two six-bit rows become one: exactly 22 values, largest 4,785,157, PROVED + C-A |
| six-bit paragraph + Theorem 4.1 | the pins, stages C/D/E, the box, 533,637, the ghosts, all 22 values |
| half-tube table | the 40.9% row becomes H_max(24) = 275 over all starts, PROVED + C-A |
| weight-24 paragraph + Theorem 4.2 | the walk rule, the root partition, conservation, the champion, R(24) |
| Appendix A ×2 | the 507 gate and its numbers; the TeX-free path |

Every new number is checked against its origin report (V12, 21 constants), and a doctored maximum fails that check (V13).

## The checks (verify507: 25/25)

| id | what |
|---|---|
| V1 | the gate's verdict is PASSED, every suite is green, and the total equals the expected total |
| V2 | 505 at 18/18 and 506 at 40/40, live inside the gate |
| V3 | every per-build verifier 416–506 on disk ran, plus the 8 core suites |
| V4 | 0 changed / 0 new / 0 missing, 0 new bytecode |
| V5 | three fault injections and the comparer self-test |
| V6 | `clean_gate507.py` = the 503 gate + exactly 10 edits, regenerated byte for byte |
| V7 | run 1 is kept: NOT PASSED, archive untouched, only the two gate-side reds |
| V8 | the release `.tex` = 502's + exactly 32 edits, regenerated byte for byte |
| V9 | every 502 heading survives, in order |
| V10 | the two promotions: rows and theorems tagged PROVED + C-A, old partial rows gone |
| V11 | Appendix A carries the gate's own count, suites and files; no 1,650 |
| V12 | 21 new constants are in their origin reports |
| V13 | lethal: a doctored six-bit maximum fails V12 |
| V14 | lethal: a doctored gate count fails V11 |
| V15 | `texcheck473` structural check passes |
| V16 | the `.md` = `md507.py` output, byte for byte, with the promotions |
| V17 | the atlas = the 1–500 atlas + exactly 9 edits |
| V18 | `atlas_verify507` 74/74, with III.7 and IV.3 tagged PROVED + C-A |
| V19 | the brief = `brief507.py` output, the 278–504 brief verbatim, section 12 for 505–507 |
| V20 | name scan: 0 hits on every `.md` and `.tex` here and on the new brief |
| V21 | lethal: two planted eponyms are caught |
| V22 | the PDF: author, both DOIs, the promotions and the gate count in the text, 0 overfull boxes |
| V23 | the zip: < 95 MB, exactly 3 `.pyc`, 7 `.bin`, the setup script, no zip inside, CRCs clean |
| V24 | the fresh-unzip gate on this exact zip (SHA-256 recorded) PASSED with the same count |
| V25 | all 8,567 files of the gate's pre-run snapshot are still byte- and timestamp-identical |

## Claims and tags

| claim | tag |
|---|---|
| 1,947/1,947 live checks across 98 suites; the real archive is unchanged | COMPUTER-ASSISTED |
| the unchanged 503 gate cannot be green at MAXBUILD ≥ 503 (its own V12 against its own scan) | PROVED (read off the two scripts) + COMPUTER-ASSISTED (run 1) |
| six-bit weight 3: exactly 22 values in ℕ⁹ | PROVED + COMPUTER-ASSISTED (inherited from 506) |
| H_max(24) = 275 for all of ℕ | PROVED + COMPUTER-ASSISTED (inherited from 505) |
| the release `.tex` is 502's v2 plus 32 anchored edits; the atlas is 501's plus 9 | COMPUTER-ASSISTED (byte regeneration) |
| the supplement, unzipped fresh, passes the same gate | COMPUTER-ASSISTED |

## Upload checklist (not done here: nothing was uploaded)

1. On the concept record 10.5281/zenodo.25303789, choose "New version".
2. Upload `release/BI_ENDED_CARRY_SEAM_v2.pdf` and `release/carry_seam_v4_507_supplement.zip`.
3. Set the version to 2 and list the version-1 DOI 10.5281/zenodo.25303790 as "is new version of".
