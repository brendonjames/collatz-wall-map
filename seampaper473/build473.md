# Build 473 — seampaper473: "The Bi-Ended Carry Seam", the flagship write-up in LaTeX and Markdown

**Folder:** `seampaper473/` · **Read-only deps:** `harness294/MASTER_BRIEF_278_444.md`, `key4synthesis419/KEY4_SPEC.md`, `key5arena450/KEY5_SPEC.md`, the reports of builds 336–472. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `BI_ENDED_CARRY_SEAM.tex` | The manuscript. About 17 pages at 11pt: 6,440 words, 14 numbered statements, 7 tables. |
| `BI_ENDED_CARRY_SEAM.md` | The Markdown edition, generated from the .tex. It uses dollar math and has 0 eponyms. |
| `scripts/md473.py` | tex → Markdown (pandoc for the body, plus the title block, abstract, bold status tags and section numbers). |
| `scripts/texcheck473.py` | Structural LaTeX check, because `pdflatex` isn't installed in this container. |
| `scripts/verify473.py` | `raw/verify.txt`, 12/12. |
| `raw/` | `verify.txt`, `texcheck.txt`, `harness.txt` (SELFTEST PASSED), `namescan.txt`. |

---

## What the paper says, in shop terms

The whole campaign comes down to one picture. Every machine we've been beating on (3x+1, the B₃,₂ relay, the 3/2 half tube, #406) eats a start x as a string of about m\* = ⌈log_q x⌉ input digits. It reads them from the bottom while its multiplier shoves carries up and grows the number from the top. Everything still open lives in the carry chains that run through the **middle** of that string and cross the point where the input runs out. That point is **the seam**.

Each of the three meters, size, 2-adic and 3-adic, sees one end of the string. None of them sees the middle. That's the **bi-ended seam thesis**, and it's tagged HEURISTIC as a whole. What the paper does is nail it down four times, once per standard way of decoupling the meters. Each is a theorem with a witness:

1. **Congruences and window potentials** (336, 394, 323, 362). The product modulus 3^m(3^L − 1) maps onto every low {0,1} trit string, so no congruence excludes any weight. Doubling-invariant window sums are identically zero in every base that isn't a power of 2. And v₂(3^L − 1) = v₂(L) + 2. PROVED.
2. **Enlarging the ring** (393). The 3-adic clock is a countdown: v₃ rises by exactly 2 per step, so ℤ[1/3] relays are just integer relays seen early. All the randomness lives in one 2-adic kick bit. PROVED.
3. **Real shadows** (401). Ratio 8/9 > 1/2, the two letter images overlap and cover [−2, 2], so no real-interval argument can force an exit. Every exit is 8-adic. PROVED.
4. **Cycle sizes and ghosts** (396, 447, 448, 460).
   - Every (L, U) with 2^L > 3^U has a rational cycle, so all a size argument buys is x_min < U·2^L/(3B).
   - Periodic-word fixed points sit in [−e_max, −e_min], so on B₃,₂ only the negative ghosts −5 and −9 run a periodic word forever. That immunity is pointwise: it says nothing about aperiodic words.
   - The log-oracle constant is 0.2188663·a_(k+1), which gives C₀ ≥ 13,044.40.
   - Tags: PROVED + COMPUTER-ASSISTED.

Then the paper covers:
- **The gauntlet**: the counterfeit twins C1–C4, TWIN98 and B32P.
- **The key ladder**:
  - Key 1 scores 0/4, Key 2-naive 1/4, Key 2.0's carry tax 4/4, Key 2D 3/4.
  - Keys 3.x add the fiber law, rank 7 and the golden window.
  - Key 4.0 adds the six-lock referee.
  - Key 5.0 scores 5/7 strict and 6/7 workshop.
- **Its two open sentences**: 5a, the post-seam free run, and 5b, the pre-seam depth-uniform bound. The paper points out that they are literally the two ends of the seam. A proof would bound each side and then glue them at m\*, and none of the four decoupled tools can see the glue.
- **The closures ledger** (#406, multi-bit, half tube, mirror tube, spines, merges, {2,3} units, scans), each row with its tag.
- **Appendix A**: the one-command gate from 472.

## Honesty notes (where the queue's wording is ahead of the archive)

The queue's outline names a few benchmarks the archive doesn't support yet. The paper states what's actually certified and tags the rest OPEN:

| queue wording | what the archive certifies | in the paper |
|---|---|---|
| #406 single-bit wt ≥ 52 | **≥ 50** for all n > 8 (421); ≥ 52 only on the 250 hardest of 9,323 cells (452) | ≥ 50 COMPUTER-ASSISTED; 52 OPEN with its price tag |
| ≤ D − 48 off-ray | **D − 44** (421); D − 48 needs a faster L = 108 kernel (452/453) | D − 44 COMPUTER-ASSISTED; D − 48 OPEN |
| C₀ > 1,804 | the single quotient 8,228 gives **1,800.92**; the whole certified expansion gives **13,044.40** (460) | both numbers, exactly as 460 has them |
| "infinite forbidden Δ" | Δ ≠ 12, 15 PROVED; 136 forbidden values ≤ 3000; infinitely many is CONDITIONAL on infinitely many runs of exactly 11 zeros (463) | CONDITIONAL, with the hypothesis spelled out |
| an eponymous word in the section title for "equations in integers" | not allowed by the house rules | retitled "the {2,3} systems" |

Other choices:
- The paper keeps build numbers as pointers. It uses no personal names besides the author line, and no named theorems.
- Every statement environment carries a tag (V9 checks this).
- The two open sentences and the thesis itself are tagged OPEN and HEURISTIC, not dressed up.

## How it was checked

- **Compiles?** `pdflatex` is absent (`which pdflatex` is empty), so `texcheck473.py` does a strict structural pass. It checks:
  - braces, with `\{ \}` escaped and comments and verbatim stripped;
  - every `\begin`/`\end` matched in order;
  - an even number of `$` per paragraph;
  - `\[ \]` balanced (a line break `\\[2pt]` is not counted);
  - every `\ref` having a `\label`;
  - the document skeleton.

  Result: PASSED. Lethal controls (V3): a crossed environment, an odd `$`, a dangling ref and a dropped brace each fail it. pandoc also parses the whole file cleanly into the Markdown edition, which is a second, independent parser.
- **Name scan:** 0 hits on the .md and 0 on the .tex. A planted line with two eponyms is caught (V5).
- **Numbers:** 15 quoted numbers (m₄₄, the decade-17 mirror record, c_closed and c_open digits, C₀, a₂₁₁₅₀, U₅(32), K(1) decimals, 726/35, the 2³⁰ census, the 1,258/1,258 gate, ≥ 50, D − 44) are each found both in the paper and in the build report they come from (V11).
- **Markdown is generated, not hand-forked:** V6 regenerates it into a temp file and checks that it's byte-identical to the shipped one.

## Status tags

| claim | tag |
|---|---|
| the .tex is structurally valid LaTeX (no compiler available here) | COMPUTER-ASSISTED (structural check + pandoc parse) |
| page count about 17 | HEURISTIC (word count ÷ 430 plus table space; not a compiled page count) |
| every mathematical claim in the paper | carries its own tag from the source build |

## Run it

```
cd /mnt/project-files
python3 -I -B seampaper473/scripts/texcheck473.py seampaper473/BI_ENDED_CARRY_SEAM.tex
python3 -I -B seampaper473/scripts/md473.py
python3 -I -B seampaper473/scripts/verify473.py
```

To get a PDF on a machine with TeX: `pdflatex BI_ENDED_CARRY_SEAM.tex` twice (the second pass fills in the table of contents and cross-references).
