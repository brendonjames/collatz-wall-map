# Build 614: the sieve finds every genuine stage E and F solution, and kills everything else in their slices

**Short version.** The brief's warning was the right one to take seriously. Stages E and F are not empty: 613's census puts 3 solutions with a ≥ 1 in stage E and 11 in stage F. So before anyone trusts a stage-E or stage-F sweep, the engine has to show it **keeps** the real ones. This build ran the full slice that holds each of those 14 solutions, with every cell of the pinned parity, through 581's sieve and then 611's cheap teeth (286721 first).

- **14 of 14 genuine solutions come out of 241 as their own state and stay ALIVE through every tooth.** That's a POSITIVE lethal control (COMPUTER-ASSISTED).
- **Every other state those 14 slices let past 241 dies to the teeth: 13 extra states, 0 survivors.** In each of these slices the one survivor is the real solution and nothing else.
- Each slice takes about 1.5 minutes on two threads.

**Not done:** the full sweep of stage F (6,188 slices) and stage E (2,380 slices). At this speed that's about 6.5 and 2.5 two-thread days. So the brief's "57 solutions, closed across all exponents" stays **OPEN**. The pieces in hand:
- stage A (550): closed;
- stage B (581): closed;
- stage C: 27 of 136 slices (611, 612);
- stage D: 15 of 680 slices (613);
- stages E and F: 14 positive-control slices (this build);
- the bounded census: 57 solutions to c ≤ 1000 (613) and to k ≤ 220 (528).

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL).

Folder: `sevenbitFclose_614/` (the queue's name; nothing is closed here). Read-only deps:
- `sevenbitDE_613/` (census)
- `sevenbitw3_581/` (sieve)
- `reposync411/`, `harness294/`

C ran only in `/tmp/b614_w` and `/tmp/b614_verify`, both deleted before the gate. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/sieve614.c` | Byte copy of 581's sieve. |
| `scripts/known614.py` | For each census solution in E or F, it builds its slice (low bits fixed, high bits free), runs the sieve and the teeth, and records whether its own state survives. |
| `scripts/verify614.py` | Verifier. |
| `raw/known_EF.jsonl`, `raw/E1_known_EF.txt` | The 14 slice records. |

## The 14 slices

| stage | N | trits | bits | states past 241 | own state |
|---|---|---|---|---|---|
| F | 295,245 | 10, 10, 11 | 2, 3, 6, 8, 15, **18** | 1 | alive |
| F | 354,321 | 3, 11, 11 | 4, 11, 13, 14, 16, **18** | 5 | alive |
| F | 356,481 | 7, 11, 11 | 7, 12, 13, 14, 16, **18** | 2 | alive |
| F | 531,477 | 2, 3, 12 | 2, 4, 10, 11, 12, **19** | 1 | alive |
| F | 531,525 | 1, 4, 12 | 2, 6, 10, 11, 12, **19** | 1 | alive |
| F | 532,899 | 6, 6, 12 | 1, 5, 7, 8, 13, **19** | 2 | alive |
| F | 590,499 | 2, 10, 12 | 1, 5, 7, 9, 16, **19** | 3 | alive |
| F | 1,065,069 | 7, 12, 12 | 2, 3, 5, 6, 14, **20** | 1 | alive |
| F | 1,069,443 | 8, 12, 12 | 1, 7, 8, 12, 14, **20** | 2 | alive |
| F | 1,082,565 | 9, 12, 12 | 2, 6, 7, 10, 15, **20** | 1 | alive |
| E | 1,594,377 | 3, 3, 13 | 3, 10, 12, 14, **19, 20** | 5 | alive |
| F | 2,125,845 | 4, 12, 13 | 2, 4, 12, 13, 14, **21** | 1 | alive |
| E | 4,785,159 | 1, 7, 14 | 1, 2, 10, 16, **19, 22** | 1 | alive |
| E | 4,785,165 | 2, 7, 14 | 2, 3, 10, 16, **19, 22** | 1 | alive |

Bold marks the free bits (18 or above). In 8 of the 14 slices the real solution is the only thing that gets past 241 at all. The largest pile of extra states is 4, in two slices, and 286721 or the next tooth kills every extra.

## What this says about the sieve (HEURISTIC, but well grounded)

At stage C and D sizes the sieve barely lets anything past 241: 9 states in 42 slices so far. The E and F slices that hold a solution let through 1 to 5 states, and only the true one survives. Put together, that's the shape you want from a sieve that's tight but not lossy. It also suggests a full E/F sweep would mostly be wall time, with a handful of states per slice for the teeth.

## Honest tag table

| claim | status |
|---|---|
| the sieve plus teeth keep all 14 genuine stage E/F solutions (a ≥ 1) | COMPUTER-ASSISTED (positive control) |
| in those 14 slices, nothing else survives | COMPUTER-ASSISTED |
| full stage E (2,380 slices) and F (6,188 slices) | OPEN |
| seven-bit weight 3 closed across all exponents (57 solutions) | OPEN |
