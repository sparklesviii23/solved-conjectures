# Matroid defect unimodality: Sinclair v2, Conjecture C

**Disproved.** Take the direct sum of `PG(3,19)` with one point deleted and `PG(7,2)` with one point deleted. This is a simple rank-12 matroid on 7,493 elements. Its defect coefficients in degrees 3, 4 and 5 are **148,717 > 104,394 < 200,788**. The ranks are characteristic-zero statements; finite fields specify the matroids, not the field for the Hilbert-space calculation.

[Original conjecture](https://arxiv.org/html/2608.18519v2#S1) · [Research Issue #50](https://github.com/sparklesviii23/solved-conjectures/issues/50) · [Proof](PROOF.md) · [Exact arithmetic replay](verify.py) · [Verification](verification.txt)

The proof obtains the classical and enlarged flat-layer dimensions exactly by a complement-incidence filtration and a direct-sum argument. The Python script checks the integer arithmetic in the construction, rather than computing the large flat matrices. The original, larger counterexample is also in the proof. Neither example requires numerical ranks or a census. The older v1 front-loading conjecture, revised Conjecture B on weighted log-concavity, and the connected-matroid restriction are different statements.

## Research updates

See [follow-ups](follow-ups/README.md) for conditional product formulas, positive subclasses, and the old graphic front-loading counterexamples which satisfy revised Conjecture C.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
