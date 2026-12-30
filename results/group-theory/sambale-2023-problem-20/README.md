# 143 · Sambale, Problem 20 - Failure of the Gaschütz complement property for SmallGroup(144,187)

**Status: Disproved**

Let $N=(\mathbb F_3^2\rtimes Q_8)\times C_2$ with the natural quaternion action. There are finite groups $N\trianglelefteq G$ and $N\le H\le G$ such that $[G:H]=5$ and $N$ has a complement in $H$ but none in $G$.

A projection to one of five quaternion coordinates gives the local complement. A rotation in the full group forces the images of all five coordinates to agree and commute. The lifts of two commuting quotient elements then fail to commute.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks use matrices over the field of three elements, the five coordinate maps and the possible commuting generator images. The proof excludes every global section.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
