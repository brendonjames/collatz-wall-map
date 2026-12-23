#!/bin/bash
# Build 624 runs (engine compiled to /tmp/b624_w/mitm from scripts/mitm624.c).  Five slices, one engine each, run in parallel, 3000 MB cap each:
# the 589 leftover (5x+1, L = 63, U = 28) and all four floor/ceil slices at L = 64.  Each appends one line to raw/E2_cycles_L63_64.txt.
R=$(cd "$(dirname "$0")/../raw" && pwd); S=$(cd "$(dirname "$0")" && pwd); W=/tmp/b624_w
printf '5 63 28\n3 64 40\n3 64 41\n5 64 27\n5 64 28\n' | xargs -P ${PAR:-5} -L 1 sh -c 'PYTHONDONTWRITEBYTECODE=1 timeout ${WALL:-4000} python3 -I -B '"$S"'/cycles624.py '"$W"'/mitm $0 $1 $2 3000 >> '"$R"'/E2_cycles_L63_64.txt'
