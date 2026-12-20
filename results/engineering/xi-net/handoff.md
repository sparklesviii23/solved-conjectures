# Ξ-Net handoff at termination

(c) 2026 Vlad-Andrei Pomirleanu

## Goal and assumptions

Measure numerical agreement, geometry error and resource use for the locked four-stage model. Compare only returned data at the registered clocks. Preserve the reference files and the original lock. Cloud work stopped on request.

## Result

Phase 1 passed 36 primary and 12 supplementary comparisons. All five paths passed 85 inherited and 40 additional tests. M4 Pro completed three A seeds, three D seeds and eight scaling orders. A missed its three accuracy targets. D passed all four targets with mean relative distance error 0.233653. At order 32,768 the forward median was 964.671 ms and the update peak was 8.491 GB.

## Failed and stopped work

The four uncapped sweeps violated the capacity bound. Early indexed GPU capture and local memory trials failed. Their evidence remains in the development inventory.

The L4 process log records completion of A seed 0. The stopped remote invocation returned no scores or checkpoint. All Phase 2 cloud comparisons have status **unexecuted (stopped by user)**. No public, scratch or cloud scaling job started. There are no scheduled restarts.

Application ap-lALoVlTuGvDCCWeB2ACFEh stopped at 21:22:57 UTC on 19 December 2026. Its posted charge was USD 0.20134237. The experiment total is USD 0.44773278. The open reservation is USD 0.00. The final container list is empty.

## Evidence and replay

[Results](RESULTS_XI.md), [mathematics](MATHEMATICS_XI.md), [ledger](results/modal_ledger.json), [stop record](results/closure/app.json), [containers](results/closure/containers.json), [verification](results/verification.json) and [original lock](results/xi_code_lock/sha256_before_runs.txt) contain the evidence.

~~~sh
.cache/env/bin/python -B scripts/verify_xi.py --precheck
.cache/env/bin/python -B closeout/verify_stopped.py
~~~

The original full-run verifier requires the cancelled rows. The second command reuses the locked functions on the returned records. It checks the termination receipts and reproduces the figure files. It submits no cloud work.

## Next test

The unresolved question is whether the A regression persists under a different validation selection rule. Such a comparison would require a separate preregistration. No further execution is authorized by this handoff.

