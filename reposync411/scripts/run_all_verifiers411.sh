#!/usr/bin/env bash
# Build 411 E2: the 7-suite Volume 4 verifier gate. Run from the repository root:
#   bash reposync411/scripts/run_all_verifiers411.sh
# Writes nothing besides stdout; no bytecode caches are left behind.
export PYTHONDONTWRITEBYTECODE=1
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT" || exit 2
SUITES=(
  "harness294/blindspot_harness.py --selftest|32"
  "xray322/universal_seam.py --verify|45"
  "threeswitch335/scripts/verify_threeswitch.py --verify|50"
  "skewspec356/scripts/skew_adic.py --verify|35"
  "partypooper367/shtuka_gauntlet.py --verify|20"
  "key2audit400/scripts/key2_scoreboard.py --verify|24"
  "skewring410/scripts/skewring_key2d.py --verify|24"
)
TOTAL=0; EXPECT=0; FAILSUITES=0
for s in "${SUITES[@]}"; do
  cmd="${s%|*}"; want="${s##*|}"; EXPECT=$((EXPECT + want))
  t0=$(date +%s.%N)
  out=$(python3 $cmd 2>&1); rc=$?
  t1=$(date +%s.%N)
  dt=$(python3 -c "print(f'{$t1-$t0:.1f}')")
  # pass count: the suite's own summary line ("N of M checks", "N/M checks passed", "N/M passed");
  # the blindspot harness prints no total, so its [ok] lines are counted and "SELFTEST PASSED" is required
  if [[ "$cmd" == *--selftest* ]]; then
    nok=$(printf '%s\n' "$out" | grep -cE '^[[:space:]]*\[ok\]')
    nbad=$(printf '%s\n' "$out" | grep -ciE '^[[:space:]]*\[(fail|FAIL)\]')
    printf '%s\n' "$out" | grep -q 'SELFTEST PASSED' || nbad=$((nbad+1))
    got="$nok/$((nok+nbad))"
  else
    got=$(printf '%s\n' "$out" | grep -oE '[0-9]+ of [0-9]+ checks|[0-9]+/[0-9]+ (checks )?passed' | tail -1 | grep -oE '[0-9]+' | paste -sd/)
  fi
  pass=${got%/*}; of=${got#*/}
  status=OK
  if [ "$rc" -ne 0 ] || [ "$pass" != "$want" ] || [ "$of" != "$want" ]; then status=FAIL; FAILSUITES=$((FAILSUITES+1)); fi
  TOTAL=$((TOTAL + ${pass:-0}))
  printf '%-58s rc=%d  %s (expected %s/%s)  %6ss  %s\n' "$cmd" "$rc" "${got:-?}" "$want" "$want" "$dt" "$status"
  printf '%s\n' "$out" | tail -3 | sed 's/^/      | /'
done
echo "GATE: $TOTAL / $EXPECT PASSED, failing suites: $FAILSUITES"
[ "$FAILSUITES" -eq 0 ] && [ "$TOTAL" -eq "$EXPECT" ]
