set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
c++ -O3 -std=c++17 verify_candidate.cpp -o "$d/check"
"$d/check" > "$d/separator"
diff replay-separator.txt "$d/separator"
python3 core_optimum.py --table > "$d/dp"
diff replay-dp.txt "$d/dp"
python3 counterexample.py --full > "$d/bfs"
diff replay-bfs.txt "$d/bfs"
python3 branch_dp.py
export LEAN_PATH="$d"
for m in FormalTarget BranchWalks CounterexampleGraph; do
  lean +leanprover/lean4:v4.34.0-rc1 -o "$d/$m.olean" "$m.lean"
done
