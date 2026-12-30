# Optimal fixed-window calibration of axion conversion profiles

**Original question.** What is the optimal calibration accuracy for a broad Lipschitz taper class using a fixed open detuning and quadrature window in the stated weak-mixing model?

**Research thread:** [Research thread #29](https://github.com/sparklesviii23/solved-conjectures/issues/29).

**Axion research queue #2:** finite sampling and unknown fields/calibration. This is a follow-up to the [axion mass-identifiability results](../axion-identifiability/README.md), not physics-list item #2.

**Result:** Proved in the declared, calibrated weak-mixing observation model. For a broad bounded Lipschitz taper class and any fixed open rectangle of detuning and quadratic phase controls, the optimal worst-case scale for certifying that two profiles agree up to an overall phase is **log log T / log T** at fixed confidence, where T is total Poisson exposure. Both a constructive upper bound and an adaptive lower bound are proved.

- [Statement, assumptions, and full written proof](PROOF.md)
- [Exact algebra replay](verify.py): run `python3 verify.py` with Python's standard library.
- [Verification and scope](verification.txt)

The phase-gradient controls are assumptions of the model. This is not an axion detection, an instrument validation, or a claim to settle all of axion queue #2. The replay checks algebraic identities, not the analytic proof in a proof assistant. No priority or peer-review claim.
