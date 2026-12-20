# Ω²-Net preflight handoff

(c) 2026 Vlad-Andrei Pomirleanu

## Goal and assumptions
Test the requested four-round factorization with unit initial column scales, positive channels and a positive denominator offset.

## Result and failed attempt
The specified capacity inequality fails even in exact arithmetic. The alternative symmetric rescaling passed on the witness. The integrated model received 128 development updates. The fixed checkpoint and initialized weights use the same execution paths. See the qualification table for the current gate. The earlier pooled reduction missed the derivative limit on both L4 and MLX CPU.

## Evidence and replay
See [results](RESULTS_OMEGA2.md), [proof](MATHEMATICS_OMEGA2.md) and [research record](research.md). From the project root use the original numerical environment.

~~~sh
export PYTHONPATH=scripts:src:base/src:base/protocol
python -B -m pytest -p no:cacheprovider -q tests/test_certificate.py
for device in cpu mlx metal
do
    python -B -m pytest -p no:cacheprovider -q tests/test_operators.py --engine "$device"
    python -B scripts/gate.py "$device" | cmp - "results/gate_$device.json"
done
python -B scripts/phase.py cpu mlx metal
python -B scripts/verify_omega2.py
~~~

## Next test
Use the approved symmetric projection on both factored and dense matrices. Test both scaling paths on unequal capacities and sparse packet support. Keep the benchmark phase closed until all required execution paths pass.

## Locked evaluation

Use [the combined report](RESULTS_OMEGA2_COMPLETE.md) for all measurements. The [first report](RESULTS_OMEGA2.md) describes the original execution plans. The additional manifests preserve the original source lock. The initial L4 process timed out. The retry retained prepared training observations on the host. A100 completed order 65,536. The frozen fresh split failed after exclusions. No fresh comparison was made.

For replay, set PYTHONPATH to scripts:src:base/src:base/protocol from this directory. Use the numerical environment for the first three commands. Use the sequence metadata environment for the last command.

~~~
python scripts/verify_omega2.py
python analysis/final.py
python analysis/plots.py
python analysis/split.py
~~~

The next test requires a new untouched pool with coordinate coverage metadata available before selection. Freeze the split before reading test coordinates.
