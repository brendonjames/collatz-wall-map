# Build 617: the K = 25 half-tube passes 77%, and the thinning trend takes a small bump

**Short version.** I resumed the weight-25 walk on 616's 1,578 leftover roots with 587's engine, unchanged, this time on 4 threads. In the 45-minute wall it finished **632 roots: 86,409,769,201 more weight-25 integers**, best survival time **H = 262**. So **429,832,612,994 of the 557,408,600,212 weight-25 integers (77.1127%) are now walked, and their exact maximum is still the incumbent 279** (COMPUTER-ASSISTED). The last 946 roots are in `raw/R4_runlist_next.txt`, and 618 is digging them now.

Folder: `halftubeK25_B_617/`. Read-only deps:
- `halftubeK25_A_616/` (engine, run list)
- `reposync411/` and `harness294/`

C ran only in `/tmp/b617_w` and `/tmp/b617_verify`, both deleted. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/k25rest617.c` | Byte copy of 616's engine (= 599 = 587 = 505). |
| `scripts/p617.py` | Analysis script, 616's with the next lists. |
| `scripts/verify617.py` | Verifier. |
| `raw/R3_runlist_next.txt` | 616's leftover list, a byte copy. |
| `raw/E2_K25_617.txt` | The run. |
| `raw/B.txt`, `raw/B.json` | Summary, with the exact coverage fraction. |
| `raw/K25_roots_done617.jsonl` | Checkpoint, one line per finished root. |
| `raw/R4_runlist_next.txt` | The 946 roots left. |

## The numbers

| | roots | weight-25 integers | best H |
|---|---|---|---|
| 536 + 587 | 1,610 | 201,590,522,396 | 279 |
| 599 | 637 | 83,430,962,975 | 269 |
| 616 | 430 | 58,401,358,422 | 256 |
| this build | 632 | 86,409,769,201 | 262 |
| **together** | **3,309 of 4,255** | **429,832,612,994 of 557,408,600,212 = 77.1127%** | **279** |

The best root here is 0 3 9 13 15 21 23 25. Its best weight-25 integer has bits

0 3 9 13 15 21 23 25 29 61 63 72 87 99 101 111 119 140 142 144 154 176 179 215 226

and survives 262 steps.

**Where the survival times land.** 136 of the 632 roots have an empty weight-25 layer. The other 496 pile up between 200 and 230, the same hump as 616's. 24 roots reach 240 or more, and one reaches 262.

## The trend took a bump

The tranche bests went 279, 269, 256, and now **262**. So "later roots are strictly thinner" was too simple. This stretch of the run list has the first root starting 0 3 9, and a fresh third bit buys a little room. Still, 262 is 17 short of 279. And the hump of the distribution hasn't moved: it sits around 200–230 in every tranche. A 280 would have to come from a far tail that no tranche has come within 17 of since the very first one. (HEURISTIC; 618 settles it.)

## Checks (verifier, `raw/verify.txt`)

- The engine and run list are byte copies of 616's.
- Finished roots plus unreached roots are exactly the 1,578-root list, with no root in both.
- The TASK lines add up exactly to the weight-25 row, and the row's maximum equals the best root's.
- The checkpoint lines equal the TASK lines, and R4 is exactly the unreached roots.
- The coverage fraction is exact.
- A fresh compile re-digs the two cheapest finished roots with at least 10⁶ leaves and reproduces them exactly.
- Three planted faults each break their check.

## Honest tag table

| claim | status |
|---|---|
| 429,832,612,994 weight-25 integers (77.1127%) top out at exactly 279 | COMPUTER-ASSISTED |
| best of this tranche: H = 262 | COMPUTER-ASSISTED |
| H_max(25) | OPEN (946 roots left, 618 running) |
| 279 likely stands | HEURISTIC |
