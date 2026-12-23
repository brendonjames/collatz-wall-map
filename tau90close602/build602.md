# Build 602: τ₉₀ closed at 56, and τ₉₁ = 56 too

**Short version.** The (90, 55) search is finished. I resumed 599's checkpoint (147,778 of 262,137 cones) with 599's certifier, unchanged, on 4 threads. **All 262,137 cones are now exhausted, and no path of cost 55 survives 90 levels.** So **τ₉₀ ≥ 56** (COMPUTER-ASSISTED, one certificate line per cone). The driver then moved straight to (90, 56) and found a witness in under 5 minutes: **τ₉₀ = 56.** It went on to (91, 56) and found another witness: **τ₉₁ = 56.** (92, 56) is open, with 34 cones done when the wall came.

So the unconditional floor moves up one rung: **τ_d\* ≥ 56 for every d ≥ 90** (it was ≥ 55 from 591).

No 6/7 claim. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `tau90close602/`. Read-only deps: `tau90halftube599/` (certifier `freecap599.c`, driver `run_tau599.py`, checkpoint `cones_m90_K55.txt`), `tau95final591/` and `tau92push565/` (where the certifier and the k = 6 test come from), `reposync411/`, `harness294/`, `milestone600/`. The checkpoint was copied into `raw/cones/` and extended there; 599's copy is untouched. C was compiled and run only in `/tmp/b602_w` and `/tmp/b602_verify` (both deleted). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/freecap602.c`, `scripts/run_tau602.py` | 599's certifier and driver, byte for byte. |
| `scripts/frontdump602.c` | The certifier plus one "dump the depth-18 frontier" mode. Used once, to compare the two frontiers (see "A false start"). |
| `scripts/p602.py` | Chains the verdicts and re-checks both witnesses in big integers. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/verify602.py` | Fresh-code verifier, with a live re-search of three cones. |
| `raw/cones/cones_m90_K55.txt` | The full (90, 55) checkpoint: 599's 147,778 lines unchanged at the head, then this build's 114,359. |
| `raw/cones/cones_m90_K56.txt`, `cones_m91_K56.txt`, `cones_m92_K56.txt` | Checkpoints of the follow-on searches. |
| `raw/tau_close602_run1.txt`, `raw/tau_probe602.txt` | The driver logs of the two runs. |

---

## What's being searched (recap)

The B₃,₂ relay tree has one node per depth-d image z. At depth d the coin is c = (3 − z) mod 4. The two children use the octal digit t = c or c + 4, each costs popcount(t), and the next image is step(z + t·9^d), where step(y) = (9y + 5)/8 if y ≡ 3 mod 8 and (9y + 9)/8 otherwise. τ_m is the least total cost of a path that survives m levels. The digits of a path are the octal digits of a start y, its cost is y's binary weight, and y free-runs at least m steps. So τ_m is the lightest start that free-runs m steps.

## A. The run (COMPUTER-ASSISTED)

| search | cones | result | wall |
|---|---|---|---|
| (90, 55), resumed at 147,778 | 262,137 / 262,137 | **no path** | 2,905 s |
| (90, 56) | 6,210 / 262,140 | **witness** | 196 s + 288 s |
| (91, 56) | 6,209 / 262,140 | **witness** | 486 s |
| (92, 56) | 34 / 262,140 | open (wall) | 6 s |

The (90, 55) cones summed to 681,244,256,427 nodes. That's 432.9 billion from 591 + 599 and 248.3 billion from this build. (The driver's own total is exactly one node per cone higher, because it also counts each cone's root.) The rate was very uneven. The first 10,000 cones of the resume crawled at 2–7 a second. That's the dense stretch that stopped 599. After index ~160,000 it sped up to 35–55 a second and stayed there to the end. The tail of the frontier is thin.

**The two witnesses**, re-checked in Python big integers: every digit is a legal relay choice, and the start y = Σ t_j·8^j has binary weight exactly 56 and exact free run ≥ m.

- m = 90: y = 1389593910248104044288483219872969639096115865675006475031243720928413380739291, weight 56, free run exactly 90.
- m = 91: y = 475210794799672679973629330751096942178895785151328824125861953948326674556223707, weight 56, free run exactly 91.

The two witnesses share their first 55 digits, then split. It's the same family, pushed one level further.

## B. The verdict

- (90, 55) is exhausted, so **τ₉₀ ≥ 56**. The witness gives **τ₉₀ = 56.**
- A path that survives 91 levels survives 90, so τ₉₁ ≥ τ₉₀ = 56. The witness gives **τ₉₁ = 56.**
- τ is non-decreasing in d, so **τ_d\* ≥ 56 for every d ≥ 90.** That's the new all-d floor.
- The carry-tax ladder now reads τ₈₇ = τ₈₈ = 54, τ₈₉ = 55, **τ₉₀ = τ₉₁ = 56**. The tax jumped one rung at 89 and again at 90, then held at 91.

## A false start (reported, not used)

My first launch passed the k = 6 table flag (USE6 = 1). With that table the depth-18 frontier has 262,136 cones, not 262,137, so the resume quietly ignored 599's checkpoint (the cone count in each line didn't match) and started from cone 0. I killed it after 59 cones, removed those 59 lines (the remaining file was byte-identical to 599's), and relaunched with USE6 = 0, which is what 591 and 599 used. A frontier dump (`frontdump602.c`) showed why: the USE6 = 1 frontier is the USE6 = 0 frontier with its very last cone (index 262,136) pruned by the stronger table, in the same order. So the two numberings agree on every other cone. Nothing from the false start is in the certificates.

## Honest tag table

| claim | status |
|---|---|
| all 262,137 cones of (90, 55) contain no cost-55 path of length 90 | COMPUTER-ASSISTED (per-cone certificates; 3 cones re-searched live by the verifier) |
| τ₉₀ = 56 | COMPUTER-ASSISTED (exhaustion + big-integer-checked witness) |
| τ₉₁ = 56 | COMPUTER-ASSISTED (witness + monotonicity) |
| τ_d\* ≥ 56 for every d ≥ 90 | COMPUTER-ASSISTED |
| τ₉₂ = 56 or more | OPEN (34 cones of (92, 56) done, no witness yet) |
| 6/7 | not claimed |

## Next

Build 627 resumes from `raw/cones/cones_m92_K56.txt`. A witness at (92, 56) would make τ₉₂ = 56. If the search exhausts instead, τ₉₂ = 57.
