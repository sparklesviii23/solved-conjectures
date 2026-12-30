# Darboux-isospectral ringdown

**Original question.** Can paired complex ringdown residues distinguish potentials with shared Darboux poles under the specified detector and calibration conditions?

**Research thread:** [Research thread #22](https://github.com/sparklesviii23/solved-conjectures/issues/22).

**Original physics list:** #5.
**Status:** Proved for the stated residue model.

Paired-detector complex residues distinguish specified Darboux partners under exact gauge and calibration conditions; the manuscript gives sampling and error-margin criteria.

This entry is scoped to its written hypotheses. It makes no claim of experimental detection, peer review, or priority.

## Proofs and manuscripts

- [05-ringdown-paper.pdf](05-ringdown-paper.pdf)
- [manuscript.md](manuscript.md)
- [01-and-05-BAD-READINGS.md](proofs/01-and-05-BAD-READINGS.md)
- [01-and-05-CALIBRATION-DRIFT.md](proofs/01-and-05-CALIBRATION-DRIFT.md)
- [05-DARBOUX-MINIMALITY-AND-STABILITY.md](proofs/05-DARBOUX-MINIMALITY-AND-STABILITY.md)
- [05-DARBOUX-RINGDOWN-RESIDUE-RATIOS.md](proofs/05-DARBOUX-RINGDOWN-RESIDUE-RATIOS.md)
- [05-EXACT-NOISE-MARGIN.md](proofs/05-EXACT-NOISE-MARGIN.md)

## Replay

The scripts check the cases described in the proofs; they do not replace the written arguments. Numerical diagnostics are not exhaustive certificates.

- [verify_01_05_bad_readings.py](replays/verify_01_05_bad_readings.py): `python3 replays/verify_01_05_bad_readings.py`
- [verify_01_05_calibration_drift.py](replays/verify_01_05_calibration_drift.py): `python3 replays/verify_01_05_calibration_drift.py`
- [verify_05_darboux_minimality.py](replays/verify_05_darboux_minimality.py): `python3 replays/verify_05_darboux_minimality.py`
- [verify_05_darboux_ringdown.py](replays/verify_05_darboux_ringdown.py): `python3 replays/verify_05_darboux_ringdown.py`
- [verify_05_exact_noise_margin.py](replays/verify_05_exact_noise_margin.py): `python3 replays/verify_05_exact_noise_margin.py`

The common drift and bad-reading proof notes and replays are included in both folders.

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
