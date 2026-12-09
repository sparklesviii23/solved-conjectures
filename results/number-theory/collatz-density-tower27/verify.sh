#!/usr/bin/env bash
# Replay the tower-27 Collatz density certificate from a clean upstream clone.
# Needs git, unzip, python3 (standard library only) and network access to GitHub.
# Exits nonzero on any failure.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
UPSTREAM="https://github.com/1337isnot1337/collatz"
BASE="cafac98aeb2c041a4ab7ba387fe6114056434382"
TREE="e77abaa1b1a554af09881f297c4d6f157e4c7dd6"   # tree of the patched commit a2964930
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

git clone -q "$UPSTREAM" "$WORK/collatz"
cd "$WORK/collatz"
git checkout -q "$BASE"
unzip -p "$HERE/replay/windowed-b3-7932.zip" windowed-b3-7932.patch > "$WORK/windowed-b3-7932.patch"
git apply --index "$WORK/windowed-b3-7932.patch"
test "$(git write-tree)" = "$TREE"
echo "patched tree $TREE on $BASE"

run() {
    echo "replay: $1"
    bash -c "$1"
    echo "PASS"
}
run "python3 -I scripts/b3_tables/combine_window.py results/b3-window-raw | cmp - results/lau-density-b3-window-tables.json"
run "python3 scripts/lau_density_b3_window_ladder.py | cmp - results/lau-density-b3-window-ladder.json"
run "python3 scripts/lau_density_b3_ceiling.py | cmp - results/lau-density-b3-ceiling.json"
run "python3 scripts/lau_density_b3_window_closing_ladder.py | cmp - results/lau-density-b3-window-closing-ladder.json"
run "cd scripts && python3 lau_density_w7933_signed_nested.py 0 0 --gate 30 --cover | cmp - ../results/lau-density-balanced-prefix-floor30.json"
run "cd scripts && python3 lau_density_w7933_signed_nested.py 77000000 8707000000 --gate 30 | cmp - ../results/lau-density-w7933-signed-nested-8707-77000000.json"

python3 - <<'EOF'
import json
d = json.load(open("results/lau-density-b3-window-closing-ladder.json"))
print("Fourier inputs DF_b:", d["DF_b"])
c = json.load(open("results/lau-density-w7933-signed-nested-8707-77000000.json"))
print("D_0 =", c["propagation"]["D0"], " L =", c["seed"]["L"], " k =", c["seed"]["k"],
      " tower K =", c["tower"]["K"], " log2^3 D_A <", c["seed"]["log2_3_DA_ub"])
EOF
echo "ALL REPLAYS PASSED"
