# Build 551: Key 7.1, the atlas to 550, and a clean gate over builds 416–550. The score holds at strict 5/7, workshop 6/7

Folder: `milestone551/`. Contents: `scripts/`, `raw/` and the files below. **The one authorized file outside it:** `harness294/MASTER_BRIEF_278_551.md`.

**Read-only deps used:** `key7arena521/` (imported read-only by the new referee), `atlasv2_540/` (the atlas and its checker, derived by anchored edits), `cleangate542/` (the gate, derived by anchored edits), `lootbox543/` (the brief and the write-up format), Builds 544–550, `reposync411/`, `harness294/`. Python ran as `python3 -I -B`. Nothing in 1–543 was written. Nothing was committed or pushed.

| file | what it is |
|---|---|
| `scripts/key71_arena.py` | Key 7.1: Key 7.0's referee, imported read-only, plus live checks of the calendar theorem and the K = 72 ladder, and the 544–550 records. |
| `ATLAS_1_550.md` | The atlas, version 2.1: 50 carried entries, five new ones, 9 freshness rows, 11 open sentences. |
| `scripts/make_atlas551.py`, `scripts/atlas551_text.py` | Rebuild the atlas from `atlasv2_540/ATLAS_1_540.md` by anchored edits. |
| `scripts/atlas_verify551.py` | 540's checker, derived by anchored edits (marked A551), plus five live checks and three lethals for the new entries. |
| `scripts/make_gate551.py` → `scripts/clean_gate551.py` | 542's gate with Key 7.1 and the atlas checker in the core tier, default MAXBUILD 550. |
| `raw/gate551/` | The gate record: before/after snapshots, the inner log, every suite's output. |
| `scripts/brief551.py`, `scripts/brief551_text.py` | Write `harness294/MASTER_BRIEF_278_551.md`. |
| `scripts/writeups551.py` → `WRITEUPS_544_551.md` | The eight reports, verbatim, in order. |
| `LOOTBOX_551.md` | Two pages, five boxes. |
| `scripts/verify551.py` | 17 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

---

## Key 7.1

`key71_arena.py --verify` runs Key 7.0's whole referee first, imported read-only, and then adds its own layers:

- **The calendar, live.** On B₃,₂, for random cells and phases at j = 2, the paired map Φ_β keeps sibling 0 fixed and moves sibling 1 by 2^(β+2). Both identities hold pair by pair: D^(2) + D^(2)∘Φ = 2D^(1) at β = 3j − 1, and D^(1) + D^(1)∘Φ = 0 at β = 3j − 2.
- **The ladder, live.** m₆₅ … m₇₂ free-run exactly their rung counts, and m₆₄ survives the ring-bug fix.
- **The records.** Every 544–550 verifier is all-PASS. The flags read each build's own raw files: Rung 3a at 0.8927645, the n = 69 refutation, the 546 hot leaf recorded OPEN, 2,550 weight-54 cells, the K = 16 chunk count, the empty seven-bit stage A, and the 640 dead ghosts.
- **The lethals.** Shifting h alone, without the u move, breaks the identities. m₇₂ − 4 fails before 72 steps.

**Result: 216 checks (222 with `--full`), CPU about 1.0 s.** (COMPUTER-ASSISTED)

**The score stays strict 5/7, workshop 6/7.** That's the honest call. 544's theorem is a full-j sentence, but it sits inside Lock 5b. The zero-sum calendar is one of 5b's three costumes, and 5b also needs the shell law to hold uniformly in depth, which nobody has proved. Lock 5a needs slope 2 for every K, and the ladder to 72 is evidence (slope 1.988·K), not proof. (PROVED: the score rule)

## The atlas to 550

`ATLAS_1_550.md` keeps all fifty version-2 entries **word for word**. It adds five entries:

- **II.11** the zero-sum calendar for every j ≥ 2, with the K = 72 ladder (544, PROVED + C-A);
- **III.11** seven-bit weight 3: the a = 0 branch closed at 18 values, and stage A empty (550, PROVED + C-A);
- **III.12** three-bit weight 4, stage A dead at K = 16 (548, C-A);
- **V.11** Rung 3a at 0.8927645 for 100% of primitive h (545, PROVED + C-A);
- **V.12** the certified dip at n = 70, with w_min exact at 65–70 and 72 (547, C-A).

It also adds four freshness rows, rewrites VI.7 (seven-bit weight 3, now down to stages B onward of a ≥ 1), and adds VI.9 (the co-weight 12 hot leaves), VI.10 (weight 54 and the lone 47) and VI.11 (the third dip). Only PROVED and COMPUTER-ASSISTED results get an entry; everything partial went to Chapter VI.

**`atlas_verify551.py`: 129 checks, all PASS.** Every pinned constant is found in both the atlas and its origin report. All 50 version-2 entries are carried word for word, and so are 7 of the 8 old open sentences, with VI.7 rewritten. The live checks re-walk m₇₂ (exactly 72 free steps), test the paired map's phase and coin invariance for j = 2..5, re-add every dip witness in big integers, recompute the 0.8927645 root, and re-enumerate the seven-bit a = 0 box (18 values). The lethals: a wrong last digit of m₇₂ is rejected, a nudged witness fails, and j = 1 leaves the phase set. (COMPUTER-ASSISTED)

## The clean gate to 550

`clean_gate551.py` is 542's gate with two lines changed in what it runs: Key 7.1 (`--verify --full`) and the atlas checker join the core tier. Every verifier from 416 to 550 runs on a scratch copy of the whole project, bind-mounted over the real path inside a private mount namespace. The real tree is hashed before and after.

**Result: 3,509/3,509 live checks across 146 suites, every suite PASS, in 1,650 s.** (COMPUTER-ASSISTED, `raw/gate551/`)

- The core tier: Volume 4's seven suites (230), the Key 3 to Key 7.0 referees, **Key 7.1 222/222** and the **atlas checker 129/129**.
- The extended tier: every per-build verifier from 416 to 550, including the seven new ones (544: 23, 545: 18, 546: 8, 547: 19, 548: 17, 549: 17, 550: 26). 549's live rerun of parents 0..9 is the slow one, at 1,217 s.
- **Real tree untouched:** 9,837 archive files hashed before and after (9,854 copied, with this build's own folder), with 0 changed, 0 new and 0 missing, and 0 new .pyc.
- **Four fault injections caught:** a doctored verifier, a doctored 432 raw file, a doctored 478 certificate under Key 6.0, and a doctored 516 log under Key 7.0. Each one turned its suite red. The comparer also catches a one-byte edit and a timestamp-only touch.

**Run 1 failed, and here's why.** My anchored edit that added the atlas checker's empty flag list also commented out the line that names the flags, so the core tier crashed after 30 s with a NameError. The real tree stayed untouched (0/0/0), and that record is kept in `raw/gate551_run1/`. I fixed the edit in `make_gate551.py`, regenerated, and installed gmpy2, which 441 needs and the restarted container had lost. Run 2 is the record above.

## The brief, the loot box, the write-ups

- `harness294/MASTER_BRIEF_278_551.md` is the 278–543 brief carried verbatim (its title line excepted), plus section 13: one catalog line per build 544–551 with its verifier count, the benchmark upgrades, the Audit 269 placement, the executable state and where everything lives.
- `LOOTBOX_551.md` is two pages: closures, the scoreboard, benchmarks, surprises, and the gate with three targets.
- `WRITEUPS_544_551.md` is the eight reports, verbatim.

## Claim tags

| claim | tag |
|---|---|
| Key 7.1 referee: 222/222 with `--full` | COMPUTER-ASSISTED |
| Key 7.1 score strict 5/7, workshop 6/7 | PROVED (the score rule) |
| Atlas 1–550: every constant cross-checked, 129/129 | COMPUTER-ASSISTED |
| Clean gate 416–550: 3,509/3,509, archive untouched | COMPUTER-ASSISTED |
| The two empty-cell sentences | OPEN |
