# 120 · Smith, Conjecture 6.1.4 - Operator algebras from normalized unconditional bases

**Status: Proved**

Let $X$ have a normalized 1-unconditional basis over the real or complex field. Give $X$ coordinatewise multiplication. Then $X$ is isomorphic as a Banach algebra to a closed subalgebra of the bounded operators on a separable Hilbert space over the same field.

Each finite matrix block uses a norming functional. One matrix entry recovers its value on the input. The other entries ensure that the matrices multiply correctly. A common scale makes the product of the norm of the representation and the norm of its inverse as close to one as desired.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact matrix checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks use integer and Gaussian integer entries. The proof gives bounds that do not depend on the block size.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
