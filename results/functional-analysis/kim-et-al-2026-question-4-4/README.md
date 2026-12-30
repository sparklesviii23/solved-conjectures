# 212 · Kim et al., Question 4.4 - The Bishop–Phelps–Bollobás property for numerical radius does not imply property (nu)

**Status: Disproved**

There are counterexamples over both the real and the complex field. Each space is uniformly convex and uniformly smooth and has positive numerical index. It has the Bishop–Phelps–Bollobás property for numerical radius (BPBp-nu) and fails property (nu).

The construction changes the squared norms of finite-dimensional blocks by small periodic terms. If a contraction close to a given operator fixed a nearby unit vector, those terms would have to be symmetric under a reflection. Two trigonometric identities exclude that symmetry at every possible center.

The result concerns the implication without the numerical-index-one hypothesis in Theorem 4.3 of the source paper.

- [Question and definitions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The finite checks cover the phase identities, the change in local coordinates and constants in the numerical-index estimate.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
