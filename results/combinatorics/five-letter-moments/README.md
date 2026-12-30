# Five-Letter Moments: the overlap-two case

**Result: proved for the stated packing sequence, for every moment order.** The sequence shared by the patterns `13524` and `24513` at overlap two is a Stieltjes moment sequence. This is the remaining length-five case identified in §10 of Natasha Blitvić, Mohammed Slim Kammoun and Einar Steingrímsson's [*Permutations, Pattern Covers, Posets and Positivity, Part II*](https://arxiv.org/html/2611.12829v1#S10).

For clarity, Proposition 10.3 of the source already gives the enumeration and recurrence. What is proved here is the positive-measure representation for the resulting **row sums**, not merely for the diagonal of the recurrence. Combined with the source's other length-five results, it completes the classification through length five, not the broader questions in the paper about larger patterns.

- [Written proof](proof.md): a spherical Poisson semigroup gives a positive law for the diagonal; a characteristic equation transfers this to the row sums.
- [Exact replay](verify.py): checks the recurrence, the independent semigroup coefficient recursion, the normalization of the diagonal law, and leading Hankel determinants. Run `python3 verify.py` with no third-party packages.
- [Research and verification log](LOG.md): milestones, scope, and check output.

The computation is a reproducibility check, not the all-orders argument. No Lean formalization, external peer review, or priority claim is asserted.

[Research Issue #47](https://github.com/sparklesviii23/solved-conjectures/issues/47)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
