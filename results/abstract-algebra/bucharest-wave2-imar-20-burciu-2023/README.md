# WAVE2_IMAR-20: Question 11.9

## Transfer of the formal-codegree-four obstruction to Hopf algebras

**Pomirleanu Vlad-Andrei** · **Partial result**

Conditions on a factorizable Hopf algebra transfer to its category of representations. An obstruction involving formal codegrees therefore excludes four proposed lists of irreducible dimensions. The argument leaves other possibilities for an algebra with few irreducible representations.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2302.07604) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Sebastian Burciu, Sebastien Palcoux, *Burnside type results for fusion categories* (2023), [arXiv:2302.07604](https://arxiv.org/abs/2302.07604). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 11.9. Is there a non-trivial finite-dimensional semisimple factorizable perfect Hopf algebra over C that has less than 22 irreducible representations (up to isomorphism), or a dimension of less than 3600?

## Earlier result

Question 11.9 (Hopf version): for a semisimple factorizable perfect Hopf algebra H, Rep(H) is a perfect integral modular category, so dim H >= 3600, attained by D(A5) with 22 irreducibles; fewer than 22 irreducibles forces dim H >= 14400 or dim 10800 with one exceptional type. Underlying category result: Answered for the FPdim part, open for the rank part. Proved: every non-trivial perfect integral modular fusion category has FPdim >= 3600 (Deligne's theorem and the absence of perfect groups of order < 60 exclude symmetric subcategories, a minimal counterexample has no proper fusion subcategories, a Burnside-type character lemma excludes prime powers, and S-matrix orthogonality excludes the six remaining dimension types at FPdim 1800, 2700, 3528); at FPdim 3600 the rank is >= 22 (twisted doubles of A5 have rank 22; two other types would have rank 26 or 29); rank < 22 forces FPdim >= 14400 except possibly one rank-21 type at FPdim 10800, [[1,1],[6,1],[10,1],[12,2],[15,3],[20,4],[30,9]]. Some cited standard results are quoted by number from memory. Round 2 (independently checked, with an independent rerun of the sweep): the rank-21 type at FPdim 10800 is excluded by hand (its unique simple of dimension 6 has an integral S-matrix row, and orthogonality forces a non-integral fusion coefficient), and an extended sweep shows that rank < 22 forces FPdim >= 28224 = 168^2 (non-simple cases by hand plus GAP facts; 482 simple types excluded by exact tests); open: rank < 22 with FPdim >= 28224.

## Earlier verification

Run from this folder:

```bash
read answer.md (covers both questions); answer_r2.md with r2_* scripts
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
