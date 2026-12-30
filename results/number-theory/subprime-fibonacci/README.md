# Subprime Fibonacci: no two-run cycles

**Original question.** Does every positive Subprime Fibonacci starting pair eventually cycle? The cataloged result addresses the separate question of nonconstant cycles with exactly two even terms.

**Source:** [Guy–Khovanova–Salazar, Conjecture 13](https://arxiv.org/html/1207.5099v2#S7) · [Guy–Khovanova–Salazar, Conway’s subprime Fibonacci sequences](https://arxiv.org/abs/1207.5099v2)

**Research thread:** [Research thread #41](https://github.com/sparklesviii23/solved-conjectures/issues/41).

**Result.** No nonconstant positive cycle has exactly two even terms in its least period. This resolves [Conjecture 13 of Guy, Khovanova and Salazar](https://arxiv.org/html/1207.5099v2#S7), not Conway's broader question of whether every positive starting pair eventually cycles.

- [Paper](PAPER.md) · [LaTeX source](paper.tex)
- [Exact replay](verify.py) · [Verification output](verification.txt)
- [Research log](RESEARCH-LOG.md)

Run `python3 verify.py` from this folder. The script uses only the Python standard library. The analytic part reduces arbitrary periods to a finite determinant check and two infinite formal families, both excluded by the least-divisor rule. The exact replay finds 36 ordered determinant candidates and zero valid cycles. No Lean certificate or external peer review is claimed.

[Back to the catalog](../../../README.md)

## Follow-up · Exact divisor signatures

[Inverse-lattice proof and replay](divisor-signatures/README.md): periodic actual labels force cycling; a fixed formal label word has an exact test and density for primitive integral seeds. Conway’s conjecture stays open.

## Separate result: Conjecture 10 on exact two-cycles

[Written proof and exact replay](two-cycle-divisibility/README.md). In the 2026 Monthly paper’s setting, one entry divides the other in every exact two-cycle. The proof requires only the most-recent-term coefficient to be nonzero. This is separate from the two-even-term restriction and does not settle general eventual cycling.

## Signed variants and exact periods

[Full three- and six-cycle classifications, and 52 exact period witnesses](signed-periods/README.md). Every nonzero seed cycles at the specified signed coefficients. The witness table includes every period from 1 to 15 but does not settle the all-periods question or Conway's original recurrence.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
