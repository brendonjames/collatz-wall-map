# Build 504: The loot box. The 278–504 brief, a two-page milestone card, a READY git audit with three chaptered commits printed (not run), a SHA-256 manifest for Zenodo v2, and all thirty write-ups in one file

Folder: `lootbox504/`. Contents:

- `scripts/` and `raw/`;
- `LOOTBOX_504.md` and `WRITEUPS_475_504.md`;
- this file.

**The one authorized file outside it:** `harness294/MASTER_BRIEF_278_504.md`.

**Read-only deps used:**

- every folder 475–503;
- `harness294/MASTER_BRIEF_278_474.md` (carried verbatim);
- `cleangate503/raw/gate503/` (the gate numbers);
- `.gitignore` (read, not edited);
- `reposync411/` and `harness294/`.

No git command was run. Nothing was committed, tagged, pushed or uploaded.

| file | what it does |
|---|---|
| `scripts/brief504.py` | Writes `harness294/MASTER_BRIEF_278_504.md`: a Build 504 note, then the 278–474 brief verbatim (its title line excepted), then section 11 from `raw/sec11_template.md`, with the 503 gate numbers read from `inner.json`. |
| `scripts/audit504.py` | P0, the git-readiness audit of 475–504 (`raw/P0_git_ready_475_504.txt`), the name scan (`raw/P0_namescan.txt`), and the Zenodo v2 SHA-256 manifest (`raw/E3_zenodo_v2_manifest.txt`). |
| `scripts/writeups504.py` | `WRITEUPS_475_504.md`: a header, a contents list, and each `buildNNN.md` verbatim, in order. Same shape as `lootbox474/WRITEUPS_445_474.md`. |
| `scripts/verify504.py` | 13 checks. Writes `raw/verify.txt`. |
| `LOOTBOX_504.md` | The two-page milestone card, in 5 boxes. |

---

## The short version

1. **The brief (E1).** `MASTER_BRIEF_278_504.md` keeps sections 0–10 byte for byte and adds **section 11** for 475–504:
   - 11.1 catalog entries, one per build;
   - 11.2 benchmark upgrades (19 rows);
   - 11.3 the Audit 269 placement;
   - 11.4 the executable state at 504;
   - 11.5 where each build lives.

   The three earlier briefs (278–410, 278–444, 278–474) are unchanged. Their SHA-256 hashes match the 503 gate's pre-run snapshot (V1).

2. **The loot box (E2).** `LOOTBOX_504.md` is about 1,200 words in the five boxes the queue named:
   - new PROVED theorems and closures;
   - the Key 5.0 → 6.0 scoreboard (the score doesn't move; the gears do);
   - the updated #406, half-tube, cone and Rung 3a boards;
   - surprises and plot twists, led by "the old gate was blind past 479";
   - the Zenodo v2 upload checklist and the top 3 post-500 targets.

3. **P0: name scan clean, git audit READY.** Every `.md` and `.tex` in 475–504 (raw/ excluded), plus the new brief, gets 0 eponym hits. The author line and DOIs in `seampaper_v2_502` are clean even without the exemption. The git audit over the 30 folders finds:
   - 0 files above 95 MB;
   - 0 `.pyc`;
   - nothing that would be tracked against `.gitignore`'s intent.

   Ready-to-paste commands for three chaptered commits are printed in `raw/P0_git_ready_475_504.txt`:
   - Arc I: 475–489;
   - Arc II: 490–499;
   - Arc III: 500–504 + the brief.

   `zenodopack475/`, Build 475's staging folder, is listed separately so you can decide whether it belongs in the repo.

4. **The Zenodo v2 manifest.** The SHA-256 of 12 headline files (the v2 `.tex`/`.md`, the v1 `.tex`, `KEY6_SPEC.md`, the Key 6.0 referee, the atlas and its checker, the 503 gate, the new brief, the loot box, the name scanner and the harness), plus all 30 build reports. The header carries concept DOI 10.5281/zenodo.25303789, v1 10.5281/zenodo.25303790, and the author credit. V11 re-hashes every file outside this folder.

5. **The write-ups.** `WRITEUPS_475_504.md` holds all 30 reports verbatim, 475 through this one, checked byte-inclusive and in order (V13).

## The order things were done in

The brief, the audit and the manifest all read the archive, and some of them describe each other. So the order matters:

1. wrote `LOOTBOX_504.md`, this report and the scripts;
2. archived the folder once, so `lootbox504/` exists in the project;
3. wrote the brief, which is the one outside file;
4. ran the audit, name scan and manifest over the archive, which now includes the brief and the loot box;
5. built the write-ups, which include this report;
6. ran `verify504.py`;
7. archived the folder again.

The manifest's hashes of `lootbox504/` files describe step 4. Because they're in this folder, V11 doesn't hold them to the final state. Every other hash is final.

## The checks (verify504: 13/13)

| id | what |
|---|---|
| V1 | the 278–410, 278–444 and 278–474 briefs are byte-identical to the 503 snapshot |
| V2 | the new brief carries the 278–474 brief verbatim before section 11 |
| V3 | section 11 has one catalog entry per build, 475..504 in order |
| V4 | the where-table lists 475..504, and every folder exists |
| V5 | the gate numbers in the brief are the gate's own `inner.json` |
| V6 | the loot box has the five named boxes in order |
| V7 | the loot box is ≤ 1,300 words and quotes 1,864/1,864 |
| V8 | P0 name scan clean, including the new brief |
| V9 | lethal: two planted eponyms are caught |
| V10 | git audit READY, 0 > 95 MB, 0 `.pyc`, no `.git` created |
| V11 | the manifest re-hashes clean and carries both DOIs and the author |
| V12 | lethal: a one-hex-digit change to a manifest line fails |
| V13 | write-ups: 30 reports verbatim, in order |

## Claims and tags

| claim | tag |
|---|---|
| the brief, loot box and write-ups quote only numbers from the build reports and the 503 gate | COMPUTER-ASSISTED (V2–V7, V13) |
| 475–504 is git-ready under the current `.gitignore` | COMPUTER-ASSISTED (audit) |
| nothing was committed, tagged, pushed or uploaded | by construction (no git command is in any script) |

## Campaign close: 475–504 in one paragraph

Thirty builds, one at a time. Here's what they did:

- Rebuilt both half-locks of the seam from exact gears: the refund, the cube, the shot bound and the size cap.
- Closed the #406 weight floor at 52 and pushed the shadow ray to 18.
- Proved a handful of structural lemmas: the largest gap, open growth above q/2, one piece per word, D ≠ 0 behind the kin wall, and the swap gap by size.
- Wrapped everything in a Key 6.0 referee, a 40-entry atlas, a version-2 preprint and a clean gate that now replays **1,864** checks without touching a byte.

The empty cell is exactly where it was. But the two sentences that would close it are now written in terms of objects we can compute exactly, and that's the most honest progress a campaign like this can report.
