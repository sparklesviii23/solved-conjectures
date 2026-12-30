# WAVE2_IMAR-19: Question 11.8

## Excluding four surviving modular dimension types of size 57600

**Pomirleanu Vlad-Andrei** · **Partial result**

A hypothetical small perfect modular fusion category must obey stringent arithmetic restrictions on the dimensions of its simple objects. A character argument rules out four candidate lists of total dimension 57,600. Other possibilities remain in the low-rank problem.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2302.07604) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Sebastian Burciu, Sebastien Palcoux, *Burnside type results for fusion categories* (2023), [arXiv:2302.07604](https://arxiv.org/abs/2302.07604). Field: Algebra & Yang-Baxter.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Question 11.8. Is there a non-trivial perfect integral modular fusion category of rank less than 22, or FPdim of less than 3600?

## Earlier result

Question 11.8: Answered for the FPdim part, open for the rank part. Proved: every non-trivial perfect integral modular fusion category has FPdim >= 3600 (Deligne's theorem and the absence of perfect groups of order < 60 exclude symmetric subcategories, a minimal counterexample has no proper fusion subcategories, a Burnside-type character lemma excludes prime powers, and S-matrix orthogonality excludes the six remaining dimension types at FPdim 1800, 2700, 3528); at FPdim 3600 the rank is >= 22 (twisted doubles of A5 have rank 22; two other types would have rank 26 or 29); rank < 22 forces FPdim >= 14400 except possibly one rank-21 type at FPdim 10800, [[1,1],[6,1],[10,1],[12,2],[15,3],[20,4],[30,9]]. Some cited standard results are quoted by number from memory. Round 2 (independently checked, with an independent rerun of the sweep): the rank-21 type at FPdim 10800 is excluded by hand (its unique simple of dimension 6 has an integral S-matrix row, and orthogonality forces a non-integral fusion coefficient), and an extended sweep shows that rank < 22 forces FPdim >= 28224 = 168^2 (non-simple cases by hand plus GAP facts; 482 simple types excluded by exact tests); open: rank < 22 with FPdim >= 28224.

## Earlier verification

Run from this folder:

```bash
read answer.md; see its section 9; answer_r2.md with r2_* scripts
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
