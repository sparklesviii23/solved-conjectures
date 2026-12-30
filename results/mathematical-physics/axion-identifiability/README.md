# Axion mass identifiability in the weak-mixing observation model

**Original question.** Can an exact intensity spectrum distinguish the squared axion mass when the plasma profile is prescribed but the spatial field is unknown? Which additional assumptions restore identifiability?

**Research thread:** [Research thread #13](https://github.com/sparklesviii23/solved-conjectures/issues/13).

These are mathematical results about exact intensity spectra, not an axion detection or an instrument validation.

- [Affine-profile counterexample and curved-profile theorem](PROOF.md): a spatial translation of an unknown shared field and a mass shift leave all intensity spectra exactly unchanged for a nonconstant affine plasma profile. The same proof note gives a two-setting positive theorem under specific nonresonance, curvature and field-edge assumptions.
- [Three-setting adaptive identifiability theorem](PASS74-THREE-ADAPTIVE-WIDTHS.md): for a known increasing strictly convex or concave profile, two exact exterior widths and a third adaptively centered width identify both mass and support endpoints for the stated full-support model.
- [Adaptive width error bounds](PASS74-ADAPTIVE-WIDTH-ERROR.md): stable inversion given calibrated estimates of the three widths, not a uniform finite-photon guarantee.

- [Optimal fixed-window profile calibration](../axion-fixed-window-calibration/README.md): matching statistical upper and adaptive lower bounds for a separate spatial-profile certification question, using two calibrated phase controls.

Replay the exact examples with `python3 verify.py` and `python3 verify_pass74.py`. The written proofs establish the theoretical claims; the replays check examples and identities, not a general Lean theorem. General two-setting identifiability outside the stated hypotheses remains open in this work. No priority claim.

## 2026-12-02 · Sharp finite-dose precision under equal aperture variance

With independently variable profiles, equal variance and calibrated relative gain, a preset two-pressure design reaches the sharp minimax noise rates for fixed and boundary-access bands. Adaptive designs cannot improve those rates. [Proofs, scope and exact replay](equal-variance-precision/README.md).

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
