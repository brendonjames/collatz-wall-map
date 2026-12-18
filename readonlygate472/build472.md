# Build 472 — readonlygate472: a master gate that replays 1,258 live checks and leaves the archive byte-for-byte untouched

**Folder:** `readonlygate472/` · **Read-only deps:** every folder 1–471 (read, hashed and copied, never written), `reposync411/` (seven-suite runner, name scanner), `harness294/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/clean_gate472.py` | The gate. Snapshot, copy-on-temp, private mount namespace, the suites inside it, fault injection, snapshot again, comparer self-test. |
| `scripts/verify472.py` | Re-checks the gate's records and re-runs the cheap parts live. Writes `raw/verify.txt` only. |

**Raw**
- `raw/P0_before.tsv`: the pre-gate snapshot, 7,651 rows of path, SHA-256, size and mtime_ns.
- `raw/E1_inner_stdout.txt`: what the gate printed inside the namespace.
- `raw/gate/`: one output file per suite, plus `inner_gate.txt` and `inner.json`.
- `raw/E2_clean_gate.txt`: the outer log with the verdict line.
- `raw/verify.txt` (15/15), `raw/harness.txt` (SELFTEST PASSED), `raw/namescan.txt`.

---

## The short version

1. **The gate passes (COMPUTER-ASSISTED):**

   > `CLEAN GATE: 1258 / 1258 live checks, all suites pass; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection caught x3 -> PASSED (395 s)`

2. **The archive did not move.** Every file under the project root except this folder was hashed before and after: 7,651 files, **0 changed, 0 new, 0 missing**. That counts SHA-256, size and modification time together, so even a rewrite with identical bytes would have shown up. **0 new `.pyc` files.** The 103 `.pyc` entries that were already in old folders are still there, untouched and unchanged (not mine; noted for the 474 audit).

3. **The suites really do write, which is why the gate needs a copy.** Inside the copy they rewrote 46 files and the fault injection created 1. All 47 stayed in the copy and were thrown away with it. The list is below. Run the same suites on the real tree and every one of those 46 files gets a fresh timestamp, and some get fresh bytes.

4. **The gate can fail, and it was checked failing.** A doctored verifier (one tolerance set to 0) goes red: 15/16. A doctored archived raw number (432's kernel 0.9071 changed to 0.9171, read by verify470) goes red: 13/16. Both doctorings happen in the copy only. Outside the namespace, the comparer catches a one-byte edit and a timestamp-only touch on a synthetic tree. `verify472.py` repeats those comparer controls on a fresh tree, adds a deleted file and a planted `.pyc`, and checks that `--inner` refuses to run on the real tree.

---

## How it works, step by step

The idea is simple. You can't stop old verifiers from writing into their own `raw/` folders, because some of them do it on purpose. So you give them a tree they're allowed to wreck, and you make that tree sit at the exact path they expect.

**A. Snapshot.** 32 threads hash every file under `/mnt/project-files` (SHA-256 plus size, mtime_ns and ctime_ns; the comparer uses hash, size and mtime). That takes 66–113 s for about 7,650 files on this network mount.

**B. Copy-on-temp.** 32 threads copy the tree with `shutil.copy2` (timestamps kept) to `/tmp/cg472/pf`, drop a marker file `.cg472_copy_marker` in it, and hash the copy. The copy has to be byte-identical to the snapshot before anything runs: True, 7,654 files in 74 s.

**C. A private mount namespace.** `unshare -m --propagation private` gives one shell its own view of the mounts. Inside it alone, `mount --bind` lays the copy over the real directory behind `/mnt/project-files` (that path is a symlink to an rclone mount). Every absolute path, relative path, `../` hop and chatty log now lands in the copy. Outside the namespace, nothing changed. The inner gate refuses to start unless it sees the marker, so it can't be pointed at the real tree by mistake.

Inside, in order:
- **Scratch prerequisites.** `/tmp` is wiped between sessions, so the gate rebuilds what the suites expect. It makes the 17 `/tmp/<dir>/` scratch folders that 41x–47x scripts name (only names followed by `/`, so compiled binaries like `/tmp/cb431` are left alone). It checks `gmpy2` (441 needs it). It reruns 415's count dump (`run_tree415.sh`, 8 s), which Key 3.3 checks V27–V28 and the Key 5.0 arena read.
- **Core tier.** The Volume 4 seven-suite runner, the six key referees.
- **Extended tier.** Every `verifyNNN.py` from 416 up, three at a time. A suite passes only if its last `a/b` line has a = b and the exit code is 0.
- **Fault injection.** As described above.

**D. Snapshot again**, outside, and compare. The copy is hashed again too, which gives the exact list of files the suites rewrote.

**E. Comparer self-test** on a synthetic tree, then `/tmp/cg472` is deleted.

### The scoreboard

| tier | suites | checks |
|---|---|---|
| Volume 4 seven suites (`run_all_verifiers411.sh`) | 1 | 230/230 |
| Key 3.0–3.3 referees (412–415) | 4 | 27 + 30 + 30 + 29 = 116/116 |
| Key 4.0 arena (419) | 1 | 37/37 |
| Key 5.0 arena (450, `--verify --full`) | 1 | 58/58 |
| per-build verifiers 416–471 (no verifier exists for 419, whose referee is the Key 4.0 arena) | 55 | 817/817 |
| **total** | **62** | **1,258/1,258** |

The Key 5.0 arena appears twice on purpose: once as a key referee (core tier) and once as build 450's own verifier (extended tier). Each run is a separate live replay.

### The chatty list (rewritten inside the copy, thrown away)

- **Verifiers that rewrite their own `raw/verify.txt`:** 441, 442, 443, 445, 446, 447, 448, 449, 450, 451, 452, 453, 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 471 (30 files).
- **Other raw files:**
  - `key2audit400/raw/scoreboard_verify.txt`
  - `key3golden415/raw/alpha_B32.txt`, `alpha_B32P.txt`, `alpha_B52.txt` (the count dump)
  - `key3lca414/raw/harness.txt`, `namescan.txt`
  - `pairchain432/raw/E_analysis.txt`, `P0_kernel.txt`
  - `tankdisp435/raw/P0_analysis.txt`, `E2_lookahead.txt`
  - `coweight12_422/raw/E1_raysieve_3144960.json`
  - `reach65537_456/raw/P0_reach.json`
  - `wordrad440/raw/P0_splits.txt`
  - `woodshop444/raw/CTRL_harness_selftest.txt`, `P0_namescan.txt`, `verify.txt`
- **Created by the fault injection:** `pairtrans470/scripts/verify470_doctored.py`

That's the list the queue warned about ("verifiers that rewrite their own raw logs"). Run on the real tree, any of them would have dirtied 1–471.

---

## What went wrong on the way (and what replaced it)

- **Serial copy crawled.** `cp -a` on the rclone mount ran at about 100 KB/s. 32 parallel readers fixed it: 7,650 files in about 75 s.
- **Overlay over the network mount failed.** An overlayfs with the project as the lower layer gave stale file handles (ESTALE) and a pile of rc 2 failures. Dropped in favour of the full copy plus bind mount.
- **First full run: 1,251/1,258.** Seven misses, all from missing scratch state, never a bad number:
  - 415's count dump was gone, which cost Key 3.3 two checks and Key 5.0 three;
  - `/tmp/fx` was gone, so 434's control compile failed;
  - `gmpy2` and `/tmp/v441` were missing for 441;
  - 444 depends on the Key 3 total.
  The prerequisite step fixes all of them inside the copy. `gmpy2` 2.3.2 was pip-installed in the container.
- **My prerequisite step had its own bug.** The first version made a directory for every `/tmp/<name>` it saw, and crashed on `/tmp/cb431`, which is a compiled binary. Now only names followed by `/` are made. An earlier aborted pass had left one empty stray directory, `/tmp/c2_`, which I removed.
- **Key 5.0 counted 55, not 58.** The arena gives 58 only with `--verify --full`, which adds the harness and two name scans. The gate now passes both flags.
- **A self-inflicted DIRTY.** One run flagged 4 files as changed. They were 473's paper files, which I was writing during the run. The gate was right to flag them. The passing run was made with nothing else writing to the project.

---

## Status tags

| claim | tag |
|---|---|
| 1,258/1,258 live checks pass inside the copy | COMPUTER-ASSISTED |
| real tree untouched: 0 changed, 0 new, 0 missing, 0 new `.pyc` | COMPUTER-ASSISTED (measured by full re-hash) |
| the gate catches a doctored verifier, a doctored raw file, a one-byte edit, a timestamp touch | COMPUTER-ASSISTED (lethal controls) |
| a bind mount in a private namespace is invisible outside it | PROVED by the kernel's mount-namespace semantics, and MEASURED here (outside re-hash) |
| the gate needs root (`unshare`, `mount`) and about 7 minutes plus scratch space equal to the archive | MEASURED |

## Run it

```
cd /mnt/project-files
python3 -I -B readonlygate472/scripts/clean_gate472.py readonlygate472/raw
python3 -I -B readonlygate472/scripts/verify472.py
```

**Added at 474:** an optional last argument sets the last per-build verifier to include (`clean_gate472.py OUTDIR 473`; the default stays 471, so this build's record replays as it is). Put OUTDIR outside the project unless it's inside `readonlygate472/`, because the gate exempts only its own folder. `verify472.py`'s refusal test now runs against a private copy of the gate pointed at an empty directory, so it's safe even inside a gate copy.
