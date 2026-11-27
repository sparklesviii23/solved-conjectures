# Replaying the k=3 proof

Run these commands from Fischer_Handoff. They use Python 3 and a C++17 compiler. Assertions are part of the verifier.

```sh
c++ -std=c++17 -O3 research/score_two_profiles.cpp -o /tmp/fischer_profiles
for n in 15 16 17 18; do
  /tmp/fischer_profiles "$n" > "research/score_two_profiles_$n.txt"
done
for n in 15 16 17; do
  /tmp/fischer_profiles "$n" --three > "research/score_three_profiles_$n.txt"
done
for n in 15 16; do
  /tmp/fischer_profiles "$n" --by-shape > "research/score_two_by_shape_$n.txt"
  /tmp/fischer_profiles "$n" --three --by-shape > "research/score_three_by_shape_$n.txt"
done
for n in 15 16 17; do
  python3 research/k3_ambiguous_credit.py "$n" \
    --profiles "research/score_two_profiles_$n.txt" \
    --triples "research/score_three_profiles_$n.txt" \
    > "research/k3_ambiguous_credit_${n}_run.txt"
done
python3 research/k3_ambiguous_credit.py 18 \
  --profiles research/score_two_profiles_18.txt > research/k3_ambiguous_credit_18_run.txt
python3 research/k3_ambiguous_credit.py 19 > research/k3_ambiguous_credit_19_run.txt
python3 research/k3_ambiguous_credit.py 20 > research/k3_ambiguous_credit_20_run.txt
for n in 15 16; do
  python3 research/k3_shape_pair.py "$n" "research/k3_ambiguous_credit_${n}_run.txt" \
    > "research/k3_shape_size_${n}_run.txt"
done
```

For a fresh exact replay, use separate output names to preserve the retained ledgers.

```sh
c++ -std=c++17 -O3 frontier/fifteen.cpp -o /tmp/fischer_fifteen
c++ -std=c++17 -O3 frontier/sixteen.cpp -o /tmp/fischer_sixteen
python3 research/replay_residual.py 15 /tmp/fischer_fifteen \
  research/k3_shape_size_15_run.txt /tmp/fischer_fifteen_replay.txt --jobs 3
python3 research/replay_residual.py 16 /tmp/fischer_sixteen \
  research/k3_shape_size_16_run.txt /tmp/fischer_sixteen_replay.txt --jobs 1
python3 research/verify_k3_coverage.py
python3 frontier/check_counting.py
```

The retained data for \(n=12,13,14\) include their source, exact ledger, scalar Sankoff program, and original verification files in the three named archives under `previous/`. Extract each into its own directory to replay those programs.

On this Mac the available Lean toolchain was used explicitly.

```sh
for source in research/Cumulative.lean research/Scoring.lean research/Profiles.lean research/Quartet.lean; do
  lean +leanprover/lean4:v4.34.0-rc1 "$source"
done
```
