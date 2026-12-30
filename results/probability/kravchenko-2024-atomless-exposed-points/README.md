# 110 · Kravchenko, Section 1 - An exposed coherent distribution must have an atom

**Status: Proved**

For every Bernoulli mean strictly between zero and one, the answer to the atomless exposed point question is negative. If a continuous score has a unique maximizing joint law of two coherent forecasts, that law has a point mass.

The proof follows paths of forecasts that share one coordinate at each step. Finite changes on a path preserve both calibration equations. Applying a recurrence argument twice preserves the score and then the prescribed Bernoulli mean.

The result concerns exposed points. It does not imply that every extreme point has an atom. It also does not settle whether all exposed laws are purely atomic.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks test the finite changes and summation identities. The recurrence and fixed-mean arguments are in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
