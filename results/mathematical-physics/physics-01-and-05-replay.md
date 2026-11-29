# Replay guide

Python 3; the packaged numeric environment used NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. On another stack small floating-point differences and binary hashes are possible. Run in a copy if you want to preserve the supplied CSVs byte-for-byte.

## Fast algebra and exact verification

Run each of these eight scripts from this directory:

    python physics-01-dark-matter-streams/replays/verify_01_phase_gauge.py
    python physics-01-dark-matter-streams/replays/verify_01_minimal_phase_design.py
    python physics-01-dark-matter-streams/replays/verify_01_boosted_self_calibration.py
    python physics-05-darboux-ringdown/replays/verify_05_darboux_ringdown.py
    python physics-05-darboux-ringdown/replays/verify_05_darboux_minimality.py
    python physics-05-darboux-ringdown/replays/verify_05_exact_noise_margin.py
    python physics-01-dark-matter-streams/replays/verify_01_05_calibration_drift.py
    python physics-01-dark-matter-streams/replays/verify_01_05_bad_readings.py

These scripts independently check example identities, numerical diagnostics or exact finite fixtures as specified inside the files; they are not replacements for the paper proofs and are not a claim of complete formal verification.

## #1 software experiments

Set `OPENBLAS_NUM_THREADS=1` for reproducibility. Change into the indicated subdirectory under `physics-01-dark-matter-streams/experiments/` first.

| Folder | Replay |
|:---|:---|
| earth-stream-sim | `python simulate.py` |
| two-site-stress | `python stress.py` |
| sidebands | `python notch.py` |
| solar | `python solar_focus.py` and `python solar_focus.py --eccentric` |
| blind | Follow the three-phase prepare / fit / score commands in its README, comparing the committed hashes. |
| worst-case | `python profile.py && python offgrid.py && python summary.py`. Optimization is seeded but not certified global. |
| candidate | Follow the three-phase commands in its README, including predeclared rule hash and reveal after prediction. |
| receiver | `python receiver.py "$(cat seed.txt)" && python gain_cal.py`. Software-generated digitized baseband only. |
| broad | `python broad.py`. Split independent null calibration and testing; no hardware. |

Regenerable, high-volume intermediate waveform arrays are not embedded; the source and recorded seeds regenerate them. No experimental instrument files exist for these projects.
