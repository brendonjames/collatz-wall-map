# Build 503: The clean gate reaches 502. 1,864/1,864 live checks across 94 suites, 8,279 archive files re-hashed, 0 bytes and 0 timestamps touched, three fault injections caught. And the old gate couldn't see builds 480–502 at all

Folder: `cleangate503/`. Contents: `scripts/`, `raw/`, this file.

**Read-only deps used:**

- `readonlygate472/`, the gate itself. Its script is the source that `make_gate503.py` edits; it's never changed.
- every folder 416–502 (run live inside the scratch copy);
- `reposync411/` and `harness294/`.

Nothing outside `cleangate503/` was written. The gate's own output went to `/tmp/gate503out` first. It was copied into `raw/gate503/` only *after* the post-gate re-hash of the archive, as the queue asked.

| file | what it does |
|---|---|
| `scripts/make_gate503.py` | Derives `clean_gate503.py` from the read-only `readonlygate472/scripts/clean_gate472.py` by **17 anchored edits**, each marked `G503`. Each anchor must occur the stated number of times, or it stops. |
| `scripts/clean_gate503.py` | The extended gate. Usage: `clean_gate503.py OUTDIR [MAXBUILD]` (default 502). It needs `unshare` and `mount`, so root in this container. |
| `scripts/verify503.py` | 12 checks on the gate's own output. Writes `raw/verify.txt`. |
| `raw/gate503/` | The passing run: `E2_clean_gate.txt` (outer log), `E1_inner_stdout.txt`, `P0_before.tsv` (the 8,279-file pre-gate hash table), and `gate/` (every suite's transcript and `inner.json`). |
| `raw/gate503_run1/` | The first run, which went red, kept on purpose (see below). |
| `raw/gate503_console.txt` | The console of the passing run. |

---

## The short version

1. **PASSED: 1,864/1,864 live checks across 94 suites (COMPUTER-ASSISTED).** Inside a private mount namespace, with a scratch copy of the whole archive bound over the project path, the gate ran:
   - the Volume 4 seven suites (230);
   - all seven key referees, Key 3.0 → Key 6.0 (27 + 30 + 30 + 29 + 37 + 58 + **122**);
   - **every per-build verifier from 416 to 502**: 86 suites (419 has none of its own; the Key 4.0 arena covers it).

   The 474 gate read 1,285/1,285. The queue's target was 1,650+.

2. **The archive didn't move (COMPUTER-ASSISTED).** All 8,279 files were hashed before and after: SHA-256, size and mtime in nanoseconds. The result is **0 changed, 0 new, 0 missing**, and no new `.pyc` anywhere. Inside the copy, the chatty old suites rewrote their usual logs, exactly as in 474, and that's precisely why the copy exists.

3. **Three fault injections, all caught.**
   - **472's two:** a verifier with one tolerance set to 0 goes red (15/16), and a doctored 432 raw file (0.9071 → 0.9171) turns 470's verifier red (13/16).
   - **New for 503:** a doctored **478 certificate** (τ₈₂\* 51 → 52) turns the Key 6.0 referee red (112/114).
   - The comparer self-test catches a one-byte edit and a timestamp-only touch.

4. **The plot twist: run unchanged, the 472 gate would have passed while skipping 23 folders.** Its extended tier picks build folders with the pattern `4[1-7]\d`, which stops at 479. Pass it MAXBUILD = 502 and it accepts the argument, then quietly finds no folder for 480–502. You'd get a green light over a 473-sized archive. The 17 G503 edits widen the pattern, and V9 records why.

## What the 17 edits do

| edit | why |
|---|---|
| folder pattern `4[1-7]\d` → `4\d\d\|50\d` (two places: extended tier and scratch prerequisites) | so 480–502 run at all |
| verifier name `verifyNNN.py` **or** `atlas_verifyNNN.py` | 501's checker is `atlas_verify501.py` |
| count rule: **whichever summary comes last** wins, `a / b` or `N PASS[,] M FAIL` | the 475+ verifiers end in "N PASS, M FAIL" or "TOTAL N PASS M FAIL" (see run 1) |
| Key 6.0 referee joins the core tier, `--verify --full`, 122 | the milestone referee belongs next to Key 5.0's |
| a third fault injection on a 475+ raw file | so the injections reach the new campaign too |
| `/tmp/tree468` rebuilt from `diversebeam468/scripts/tree468.c` if missing | 468's verifier calls a prebuilt binary that the 474 session happened to have |
| an empty `/tmp/cg472/` made by the prerequisite scan is removed afterwards | so 472's own V15 ("scratch root removed") stays true outside the gate |
| scratch root `/tmp/cg503`, own folder excluded from the snapshot, docstring, usage lines, default MAXBUILD 502 | bookkeeping |

The copy marker is deliberately **not** renamed. 472's verifier uses `.cg472_copy_marker` to recognize "I'm inside a gate copy". Renaming it made 472's V15 go red in run 1.

## Run 1: red, and kept

The first run went **NOT PASSED: 1,850/1,947, 7 red suites**, with the archive untouched there too (0/0/0). Every red suite was gate-side, not a real failure:

| red suite | cause |
|---|---|
| Key 6.0 `--full`: 24/122 | the first count rule read the *last per-build line* ("24 PASS, 0 FAIL" from the archive check) instead of the final 122/122 |
| 496: 9/8 | the 472 rule took the "9/8" in a sentence about the 9/8 machine as a score |
| 497, 498: ?/? | "TOTAL 13 PASS 0 FAIL" has no comma, so the first count rule missed it |
| 499: 137/134 | "137 / 134", the decade-18 bounds, read as a score |
| 468: 2/4 | `/tmp/tree468` didn't exist in this session |
| 472: 14/15 | the renamed copy marker hid the "inside a copy" signal from 472's V15 |

All the 475–502 verifiers themselves printed full passes. I fixed the gate, not the verifiers, and the second run is the one that counts. V10 is a lethal for the count rule. On the real 496 transcript the 472 rule returns (9, 8), the new rule returns (13, 13), and on the Key 6.0 transcript the new rule returns (122, 122).

## The checks (verify503: 12/12)

| id | what |
|---|---|
| V1 | verdict line says PASSED |
| V2 | 1,864 = 1,864 ≥ 1,650, every suite green |
| V3 | every per-build verifier 416–502 that exists ran; 86 + 8 = 94 suites |
| V4 | Key 6.0 `--full` 122/122 in the core tier |
| V5 | real tree 8,279 files, 0 changed / 0 new / 0 missing |
| V6 | 0 new `.pyc` |
| V7 | three fault injections + comparer self-test |
| V8 | `clean_gate503.py` = 472 + exactly the 17 edits, regenerated byte for byte |
| V9 | the 472 folder pattern matches none of the 23 folders 480–502 |
| V10 | count-rule lethal on real transcripts |
| V11 | run 1 kept; untouched archive; its 7 reds are all gate-side |
| V12 | the stray empty `/tmp/cg472` is gone |

## Claims and tags

| claim | tag |
|---|---|
| 1,864/1,864 live checks over 94 suites, inside the copy | COMPUTER-ASSISTED |
| the real archive is byte- and timestamp-identical before and after | COMPUTER-ASSISTED |
| the unchanged 472 gate can't see 480–502 | PROVED (its pattern, checked on all 23 folder names) |
| run 1's reds were all gate-side | COMPUTER-ASSISTED (each transcript ends in a full pass) |

## Run it yourself

```
python3 -I -B cleangate503/scripts/clean_gate503.py /tmp/somewhere_outside_the_project 502
```

About 7 minutes on four cores (403 s here: 136 s to hash, 74 s to copy, 184 s of suites, the rest to re-hash and compare). It needs `gcc` with OpenMP, `gmpy2`, and root for `unshare -m`.
