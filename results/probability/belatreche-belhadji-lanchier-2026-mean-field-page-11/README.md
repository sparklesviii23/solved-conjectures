# 202 · Belatreche, Belhadji and Lanchier, page 11 - A nonzero stationary distribution for the two-type mean-field chain

**Status: Proved**

For every finite capacity and every nonnegative conversion rate, the two strict diagonal inequalities imply a stationary distribution with positive mass outside the empty state.

## Proof

Expected occupation times before the first return to the empty state give a scalar criterion.
A comparison of the two types at each level gives the required lower bound.
The proof also gives the stationary probabilities and the limits of the criterion as the conversion rate tends to zero or infinity.

The result concerns the mean-field equation. The spatial process and convergence to equilibrium are outside its scope.

## Files

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Exact arithmetic checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` in this folder.
The program checks each coordinate of the stationary equation for 384 parameter choices.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
