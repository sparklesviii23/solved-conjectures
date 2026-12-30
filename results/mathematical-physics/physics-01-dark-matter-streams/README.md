# Dark-matter mass recovery by differential spectroscopy

**Original question.** When does differential spectroscopy identify mass in the stated dark-matter stream models, and which uncalibrated measurements leave an exact ambiguity?

**Research thread:** [Research thread #17](https://github.com/sparklesviii23/solved-conjectures/issues/17).

**Original physics list:** #1.
**Status:** Proved and disproved for separate ideal models.

A static uncalibrated phase network has a common-velocity gauge. Calibrated projections and two-site frequency or centroid differences yield recovery under the stated cold-stream, focusing, and symmetry assumptions.

This entry is scoped to its written hypotheses. It makes no claim of experimental detection, peer review, or priority.

## Proofs and manuscripts

- [01-dark-matter-paper.pdf](01-dark-matter-paper.pdf)
- [manuscript.md](manuscript.md)
- [01-BOOSTED-SELF-CALIBRATION.md](proofs/01-BOOSTED-SELF-CALIBRATION.md)
- [01-MINIMAL-PHASE-DESIGN.md](proofs/01-MINIMAL-PHASE-DESIGN.md)
- [01-TWO-STREAM-PHASE-GAUGE.md](proofs/01-TWO-STREAM-PHASE-GAUGE.md)
- [01-and-05-BAD-READINGS.md](proofs/01-and-05-BAD-READINGS.md)
- [01-and-05-CALIBRATION-DRIFT.md](proofs/01-and-05-CALIBRATION-DRIFT.md)

## Replay

The scripts check the cases described in the proofs; they do not replace the written arguments. Numerical diagnostics are not exhaustive certificates.

- [verify_01_05_bad_readings.py](replays/verify_01_05_bad_readings.py): `python3 replays/verify_01_05_bad_readings.py`
- [verify_01_05_calibration_drift.py](replays/verify_01_05_calibration_drift.py): `python3 replays/verify_01_05_calibration_drift.py`
- [verify_01_boosted_self_calibration.py](replays/verify_01_boosted_self_calibration.py): `python3 replays/verify_01_boosted_self_calibration.py`
- [verify_01_minimal_phase_design.py](replays/verify_01_minimal_phase_design.py): `python3 replays/verify_01_minimal_phase_design.py`
- [verify_01_phase_gauge.py](replays/verify_01_phase_gauge.py): `python3 replays/verify_01_phase_gauge.py`

The common drift and bad-reading proof notes and replays are included in both folders.

The `experiments/` directory contains synthetic test code and data. It is separate from the proof and contains no physical observations.

## Extended research archive

- [Joint technical research log](../physics-01-and-05-research-log.md)
- [Joint replay guide](../physics-01-and-05-replay.md)
- [Complete original research archive](../physics-01-and-05-research-archive.zip), including original follow-up packages and checksums.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
