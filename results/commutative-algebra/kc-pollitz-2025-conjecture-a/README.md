# 266 · KC and Pollitz, Conjecture A - A finite residue field counterexample to the Loewy Length Conjecture

**Status: Disproved**

Conjecture A on page 2 allows a finite residue field.
For each prime power $q$, let

$$
R=\mathbf F_q[[x,y]]/(x^q y-xy^q).
$$

The generalized Loewy length of $R$ is $q+2$.
There is a nonzero finite $R$-module of projective dimension one and Loewy length $q+1$.

Over the ground field, every linear form divides the defining polynomial.
A quadratic field extension supplies a linear form that does not divide it.
Taking the quotient there and restricting the scalars gives the required module.

The argument leaves the case of infinite residue fields open.
Conjecture 3.1 in the source explicitly assumes infinite residue fields.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite check](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and shasum.
The script checks every possible parameter through degree three for $q=2$.
It also checks the powers of the maximal ideal on the example module.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
