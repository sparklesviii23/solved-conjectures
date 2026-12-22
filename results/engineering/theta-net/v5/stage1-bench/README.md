# Two-Level Schur Operator benchmark

**Interrupted run.** Only N2 training and validation are complete. Read [the partial results](RESULTS.md). The instructions below describe the intended full workflow. The final figures, replay and release inventory are unavailable.

(c) 2026 Vlad-Andrei Pomirleanu

Use this directory to check a local comparison of learned numerical operators. It contains the source files, the protocol, the selected coefficient arrays and the measured results. Read [RESULTS.md](RESULTS.md) first.

## Scope

All models for a task use the same observations and the same number of updates. A learned linear head gives the prediction. The test score uses that prediction directly. A separate program computes the target values.

| Task | Input | Head output | Updates per seed |
|---|---|---|---:|
| N1 | Monomer type, chain and sequence information | 64 distance logits and one contact logit per pair | 3,000 |
| N2 | Positions, element numbers, prescribed charges and screening values | One potential and three force components per site | 4,000 |
| N3a | Perturbed positions and element numbers | Three displacement components per site | 4,000 |
| N3b | Molecular point set and pair features | 64 coefficients per pair | 3,000 |
| N4 | Fixed N2 inputs and selected N2 states | Forward cost, update cost, memory and numerical differences | Timing only |

The training schedule uses three seeds per model and task. It uses 12 variants on each learning task. The set of variants for N3b includes smaller pivot budgets. N4 uses the same three seeds. Its timed updates have no effect on a selected state.

**N1 has a data limitation.** No auxiliary R1 or Scratch sequence group passed the identity limit against all test chains. The N1 training data thus come from 1AON and 1XCK. The validation data come from 3WU2. Read the partition audit before you compare this result with a study that uses the auxiliary chains.

N2 is a numerical field prediction test. Its charge values are synthetic. N3a measures direct displacements. N3b measures a particular teacher on finite data. Use these results only within the stated scope.

## Files

| File or directory | Purpose |
|---|---|
| [RESULTS.md](RESULTS.md) | Main comparisons, costs and limits |
| [MATHEMATICS.md](MATHEMATICS.md) | Equations, approximations and score definitions |
| [research.md](research.md) | Data checks, numerical checks and interpretation |
| [handoff.md](handoff.md) | State of the experiment and file checks |
| [protocol/criteria.json](protocol/criteria.json) | Fixed models, inputs, schedules and resource limits |
| [results/code_lock/sha256_before_runs.txt](results/code_lock/sha256_before_runs.txt) | File hashes made before test access |
| [results/phase1/qualification.json](results/phase1/qualification.json) | Unit checks and corruption checks |
| [results/split.json](results/split.json) | Chain identity and group counts |
| [results/summary.json](results/summary.json) | Measurements grouped by case and model |
| results/fits | Selected arrays and validation records for each seed |
| results/evaluation | Scores from the selected arrays |
| results/systems | Timed N2 operations and comparison data |
| results/fields | Raw predictions for the field figure |
| figures | Four light vector pages and eight 300 dpi images |
| [RELEASE.sha256](RELEASE.sha256) | Publication file hashes |

## Local requirements

Use the original directory layout. This experiment uses an Apple M4 Pro with 24 GiB of unified memory. It uses the local Python environment in the adjacent theta-net-v2 cache. See [the machine record](results/phase1/machine.json) for versions. The native library needs the local C++ compiler, Metal, Foundation and Accelerate. The page checks need the local PDF programs and Helvetica Neue.

Keep all 11 prior directories in place. The code reads the original archives there. It does not need copies in this directory. The startup code blocks network access and directs temporary files to the local work directory. There is no download step.

Keep at least 6.5 GiB free on the volume. The workspace limit is 650 MB. The memory limit is 9.00 GB. GB and MB are decimal units. GiB is a binary unit. Do not start a second calculation while a guarded calculation is active.

## Check the publication

Open a terminal in this directory. Run the following command.

    ./verify_published.py

The check reads the inventory and the source lock. It verifies the evidence, the figure files and the protected directories. A successful check prints the release digest. Read the first error if the check stops. Keep all original files in place.

## Recalculate the scores

Use the following command for a full prediction replay.

    ./verify_release.py --replay

This operation can take a long time. It restores the selected coefficients. It checks the training schedules and the validation losses. It computes the test predictions again. It reports changes in prediction digests and the largest normalized score difference. It checks the stored timing and training records. It does not repeat the optimizer schedules or use repeated wall times as equality tests.

## Original execution sequence

The following commands describe the original run.

    ./verify_release.py --precheck
    ./verify_release.py --run
    ./verify_release.py --replay

On an unsealed copy, the first command checks the inputs, executes the numerical tests and writes the source lock. On this release it checks the existing lock. Keep that lock. The second command can continue an interrupted schedule from complete records. It leaves registered states in place. The third command checks the selected states and the results.

The publication step follows the score replay and visual checks. Use the publication verifier for routine checks. Do not replace coefficients, change a score, remove an original record or add a new file to a sealed release.

## Read the numbers

Use the same task, order and set of structures for each comparison. Small numbers are better for errors and elapsed times. Large numbers are better for precision and force cosine. A missing dense result above a memory limit has no score or speed ratio.

The prepared update time includes the forward calculation, the backward calculation and AdamW. Add the common preparation time and the model construction time for a new geometry. A fresh geometry changes the neighbor list and can change the pivots.

The active memory count covers device arrays. The combined count also charges resident host pages and cached device allocations. Some unified pages can appear in both counts. Use the combined count for the resource limit.

Do not infer a general accuracy ranking from one graph or one seed. The source split, fixed kernel, query sampling and arithmetic affect this comparison. The reports retain unfavorable measurements and failed numerical targets.
