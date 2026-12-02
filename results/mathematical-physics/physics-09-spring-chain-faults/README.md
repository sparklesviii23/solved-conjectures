# Mass versus spring faults in an SSH chain

**Original question.** Can the specified calibrations and edge-mode measurements distinguish a single mass fault from a single spring fault in an SSH chain?

**Research thread:** [Research thread #28](https://github.com/sparklesviii23/solved-conjectures/issues/28).

**Original physics list:** #9.
**Status:** Proved in the calibrated single-fault model.

Two tracked in-gap peaks with calibrated endpoint ratios distinguish positive-component-preserving mass and spring faults.

This entry is scoped to its written hypotheses. It makes no claim of experimental detection, peer review, or priority.

## Proofs and manuscripts

- [09-GLOBAL-TWO-EDGE-PEAK-THEOREM.md](09-GLOBAL-TWO-EDGE-PEAK-THEOREM.md)
- [09-SSH-EXACT-PEAK-INVERSE.md](09-SSH-EXACT-PEAK-INVERSE.md)

## Replay

The scripts check the cases described in the proofs; they do not replace the written arguments. Numerical diagnostics are not exhaustive certificates.

- [verify_09.py](verify_09.py): `python3 verify_09.py`
- [verify_09_global.py](verify_09_global.py): `python3 verify_09_global.py`
