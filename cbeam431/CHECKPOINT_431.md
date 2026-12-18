# Build 431 checkpoint (paused before any run)

Paused at the coordinator's request so the queue runs one squad at a time.

State:
- `scripts/cbeam431.c` is a DRAFT. It has the all-C one-bit fuel-gauge beam: exact full states per member, a 768-bit window for child walks with exact fallback, top-W cut by (S, L1, x), an optional two-bit polish, and a `dump` mode for the P0 feature dataset.
- Still to do: write the K+1 record line correctly (L and bits from the `rb` index, computed before the compaction step reorders `C`), compile it, and run the replica check against `lineage408/raw/lin_one256h.txt` and `lin_one1024h.txt`.
- Nothing has been compiled or run yet. `raw/` is empty. No archive folder was touched.

Plan on resume: P0 (dump + fit) -> E1 runs at W = 64, 256, 1024, 4096, 16384 (+ polish) -> E2 (verify345 certificates + slope(W)) -> Builds 432, 433.
