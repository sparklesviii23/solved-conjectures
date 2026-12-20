# Σ-Net | Handoff

(c) 2026 Vlad-Andrei Pomirleanu

## Goal

Evaluate one local architecture for A and D. Quantify contact recovery, rigid geometry, numerical agreement and full-step scaling.

## Assumptions

Use the locked local archives, registered scoring conventions and the original split assignment. The new R1-Scratch assignment overlaps historical R1. The high-order memory result applies to graph A. Each seed has its own fit.

## Result

Σ-Net ranks **2 of 10** on A RMSD with 4.42072. Mean agreement is 0.48564. It ranks **1 of 10** on D distance error with 0.232112. The two best mean errors do not both belong to Σ-Net.

The joint threshold result is **FAIL**. The first-place result on both errors is **FAIL**. These conditions are separate. Ranks use unrounded means.

At 32,768 vertices the median forward pass takes 713.27 ms. The optimizer step takes 2.478 s and reaches 7.395 GB.

R1 has 52 long-range reference pairs per seed. Σ-Net recovers 0, 0, 0 in seed order. The pooled result is 0 hits in 314 calls. After grouping, 0 hits are below the uniform expectation of 0.304. The count comparison is descriptive. Repeated inputs and seeds do not give independent trials.

## Failed attempt

A stronger local spring corrector failed the strict fitted-gradient check during development. The retained two-step corrector passed. The uncapped four-sweep transport also exceeded its capacity. The symmetric projection satisfies the bound. The grouped hit count does not exceed the matched uniform expectation.

## Evidence

See `RESULTS_SIGMA.md`, `MATHEMATICS_SIGMA.md`, `research.md`, `results/sigma_measurements.json`, `results/replay.json` and `results/verification.json`. The code inventory is `results/sigma_code_lock/sha256_before_runs.txt`. The final inventory is `RELEASE.sha256`.

## Replay

Run `.cache/env/bin/python -B scripts/verify_sigma.py` from the project root. Add `--replay` for an independent prediction pass. Neither command fits the models again.

## Next test

Freeze a new set of input groups before the next study. Separate shortlist coverage, disjoint selection, rigid reachability and final contact precision. Report uncertainty over distinct inputs. Keep the current evaluation sealed.
