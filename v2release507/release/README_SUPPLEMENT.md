# The Bi-Ended Carry Seam, version 2: supplement (release v4.507)

Brendon James Thomson, 17 December 2026. Concept DOI 10.5281/zenodo.25303789; version 1: 10.5281/zenodo.25303790.

This archive goes with the paper *The Bi-Ended Carry Seam, Version 2* (`BI_ENDED_CARRY_SEAM_v2.pdf`, uploaded alongside this archive). It holds the paper's source and the workshop archive (builds 1–507), in two zips, with every script and raw record the master gate needs to replay its checks.

## Two parts, one tree

The supplement comes as two zips, because Zenodo's web uploader times out on single files near 95 MB. Put both in one empty folder and unzip them there; they fill in one `carry_seam_v4_507/` tree with no file in both:

```
unzip -q carry_seam_v4_507_part1_core_and_1_342.zip      # headline files, folders without a build number, builds 1-342
unzip -q carry_seam_v4_507_part2_builds_343_507.zip      # builds 343-507
```

Then follow the gate steps below exactly as written; the result is the same 1,947/1,947.

## What is in here

```
carry_seam_v4_507/
  BI_ENDED_CARRY_SEAM_v2.tex         the paper, LaTeX source (compiles with pdflatex, 3 passes)
  BI_ENDED_CARRY_SEAM_v2.md          the same paper in Markdown
  ATLAS_1_506.md                     the forty-entry theorem atlas (also in archive/v2release507/)
  MASTER_BRIEF_278_507.md            the brief for builds 278-507 (also in archive/harness294/)
  LOOTBOX_504.md                     the summary card of builds 475-504 (also in archive/lootbox504/)
  KEY6_SPEC.md                       the Key 6.0 spec (also in archive/key6milestone500/)
  E3_zenodo_v2_manifest.txt          SHA-256 manifest of the build-504 headline files (also in archive/lootbox504/raw/)
  README_SUPPLEMENT.md               this file
  prepare_gate507.sh                 builds a search path without TeX engines (see below; run it first)
  E2_clean_gate.txt                  the gate's own report from build 507 (1,947/1,947 PASSED)
  archive/                           the workshop tree, one folder per build: buildNNN.md, scripts/, raw/
```

## Running the 1,947-check master gate

The gate's scripts use the absolute path `/mnt/project-files`, so the archive has to sit at that path. On a Linux machine where you are root:

```
pip install gmpy2 numpy mpmath sympy      # gmpy2 is needed by build 441
sudo mkdir -p /mnt/project-files
sudo mount --bind /path/to/carry_seam_v4_507/archive /mnt/project-files
cd /mnt/project-files
sh /path/to/carry_seam_v4_507/prepare_gate507.sh
sudo PATH=/tmp/notex507 python3 -I -B v2release507/scripts/clean_gate507.py /tmp/gate_out 506
```

(Copying `archive/` to `/mnt/project-files` works too, instead of the bind mount.)

**Why the TeX-free path.** Build 502's checker (its V16) asks that a TeX engine be present exactly when its own folder holds a PDF. Build 502 holds no PDF, because the container it was written in had no TeX. On a machine with `pdflatex` or `lualatex` on the search path that check goes red, so `prepare_gate507.sh` builds `/tmp/notex507`, a directory of links to every command on your current search path except the TeX engines. On a machine without TeX you can skip it and run the gate with your normal path.

The last argument, `506`, is the newest per-build verifier to include. With it, the gate replays **1,947 checks across 98 suites**:

- the seven Volume 4 suites (230);
- the seven key referees, Key 3.0 to Key 6.0 (27 + 30 + 30 + 29 + 37 + 58 + 122);
- every per-build verifier from 416 to 506 (90 suites; 419 has none of its own).

What the gate does:

1. It hashes every file in the archive.
2. It copies the archive to `/tmp/cg507/pf` and bind-mounts the copy over the project path inside a private mount namespace (it needs `unshare` and `mount`, so it needs root).
3. It rebuilds what the suites expect in `/tmp`: scratch folders, the key-3.3 count dump, and the helper binaries `/tmp/tree468` and `/tmp/tree497`.
4. It runs every suite inside that copy.
5. It hashes the real archive again and passes only if there are 0 changed, 0 new and 0 missing files.
6. It plants three faults in the copy and checks that each is caught.

On a small machine it takes about 8 to 12 minutes. It writes its result to `/tmp/gate_out/E2_clean_gate.txt`; the last line reads `PASSED`. Build 507's own run on the original working tree ended:

```
CLEAN GATE: 1947 / 1947 live checks, all suites pass; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection caught x3 -> PASSED  (512 s)
```

The full report is `E2_clean_gate.txt`, and the complete record is `archive/v2release507/raw/gate507/`.

**Why `clean_gate507.py` and not the 503 gate.** Run unchanged with `506`, the build-503 gate reads 1,933/1,934 and goes red on two suites, both for reasons on the gate's side: build 497's checker calls a helper binary in `/tmp` that nothing builds, and build 503's own checker forbids a scratch folder that the gate itself creates and removes only at the end. `clean_gate507.py` is the 503 gate plus ten anchored edits that fix exactly those two things and move the gate's own folder to `v2release507/`. `v2release507/scripts/make_gate507.py` regenerates it byte for byte from the 503 gate, and the red first run is kept in `archive/v2release507/raw/gate507_run1/`.

Requirements: Linux, root, Python 3 with `numpy`, `mpmath`, `sympy` and `gmpy2`, a C compiler (`gcc` with OpenMP), and `bash`.

## What was left out

The archive uses the same rules as `archive/.gitignore` and the version-1 supplement:

- no `.git`, no `__pycache__/`, no `*.pyc` or `*.pyo`, with one exception. Three bytecode files are kept: `thetacouple369/scripts/__pycache__/lib339.cpython-313.pyc`, `threeswitch335/scripts/__pycache__/joint335.cpython-313.pyc` and `primerelay333/scripts/__pycache__/expsolve333.cpython-313.pyc`. Build 472's verifier (check V8) re-hashes 300 archive files, picked with a fixed seed from its build-472 snapshot, and these three are in that sample;
- no compiled output: `*.o`, `*.so`, `*.out`, and compiled executables. Their C sources are included, and each build's report gives the compile line;
- no `*.zip` files: the version-1 supplement (in `zenodopack475/`) and `writeups/builds379-410.zip` are left out. Everything in the second one is also in the build folders;
- `*.bin` files are raw data, not programs, so the seven that the gate reads are kept: `tankdisp435/raw/P0_b5_res.bin`, `tankdisp435/raw/P0_relay9_res.bin`, `parkfree467/raw/E1_tank38_prefix.bin`, `slackspec134/raw/m_k13.bin`, and `reson98_496/raw/E1_m54_prefix.bin`, `E1_m74_prefix.bin`, `E1_m98_prefix.bin`. The other thirteen, `fertile192/raw/cells_t*.bin`, are left out, as `.gitignore` already does;
- to keep the archive under 95 MB, a few large raw dumps are left out. No suite of the master gate reads them, none is in check V8's sample, and each one was written by the scripts in its own folder:
  - the same ones as in version 1: `deeplean202/raw/long_K34.txt`, `k30spike176/raw/long_K30.txt` and `long_K32.txt`, `zipper137/raw/scan_*_K*.npz`, `tuberenewal346/raw/E2_B5_steps.txt.gz`, `leakledger177/raw/A_j0.txt`, `audit199/raw/fam_K32.txt`, `shadowcyc141/raw/grid141.txt`;
  - two more for version 2: `sparsetape429/raw/E1a_gcd.txt` (42 MB) and `rho4shot477/raw/cal_B32_j5.txt`, `cal_B32P_j5.txt`, `cal_B52_j5.txt` (18 MB together). Only analysis scripts read them, never a verifier.

`v2release507/scripts/pack507.py` is the script that wrote this archive, with every rule above in code.

## Changes to the paper since version 1

Version 2 is version 1 plus the 16 anchored edits of build 502 (builds 475–501) and the 32 anchored edits of build 507. Build 507's edits:

- **Typesetting (20):** the same fixes the version-1 upload needed (vector Latin Modern fonts, `microtype`, the unused `\tag@` macro removed, full-width tables, plain-text PDF bookmarks, capitalised section titles), plus the PDF metadata (author and both DOIs).
- **Content (12):**
  - six bits against three trits is **closed**: exactly 22 solutions in all of ℕ⁹, the largest 4,785,157 (build 506), PROVED + COMPUTER-ASSISTED, with a new theorem;
  - the half tube at weight 24 is **closed**: H_max(24) = 275 over all 185,802,869,624 starts with 24 binary ones, one champion, runner-up 267 (build 505), PROVED + COMPUTER-ASSISTED, with a new theorem;
  - Appendix A quotes the build-507 gate (1,947/1,947 across 98 suites, 8,567 files, 512 s) in place of build 502's "more than 1,650" target, and gives the command above;
  - the author line, abstract and "What is new" list name builds 505–506.

`v2release507/scripts/make_v2_507.py` regenerates the release `.tex` from build 502's byte for byte, and `v2release507/scripts/verify507.py` checks all of the above.
