#!/usr/bin/env bash
# Usage: bash tests/check.sh level1|level2
set -uo pipefail
cd "$(dirname "$0")/.."
lvl="${1:?level1 or level2}"
fail=0
case "$lvl" in
  level1)
    pw="$(python3 solutions/level1.py)" || { echo "solver crashed"; exit 1; }
    out="$(./targets/level1 "$pw")"; echo "$out"
    grep -q "Access granted" <<<"$out" || fail=1 ;;
  level2)
    for name in alice "Evangel Univ" agent-dev-0042 zzzz; do
      serial="$(python3 solutions/level2_keygen.py "$name")" || { echo "keygen crashed on $name"; fail=1; continue; }
      out="$(./targets/level2 "$name" "$serial")"
      printf '%-16s %s -> %s\n' "$name" "$serial" "$out"
      grep -q "Serial OK" <<<"$out" || fail=1
    done ;;
  *) echo "unknown level"; exit 2 ;;
esac
[ $fail -eq 0 ] && echo "PASS $lvl" || { echo "FAIL $lvl"; exit 1; }
