# 165 · Tidor, Conjecture 5.0.3 - Exponential correlation decay for nonclassical phases of Gowers norm one

**Status: Proved**

Fix a prime $p$ and an integer $k\ge p+2$. The phase in Tidor’s Theorem 5.0.2 has $U^k$ norm one. Its correlation with every classical polynomial phase of degree at most $k-1$ is at most $\exp(-C_{p,k}n)$ on $\mathbb F_p^n$, with $C_{p,k}>0$.

The proof gives a constant by a short recursion. It uses the highest additive derivative of the phase. A cyclic permutation of $p$ arguments isolates a squarefree coefficient in a product of multilinear forms. A count of monomials then bounds the probability that all these forms vanish.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder. The checks use small prime fields. The written proof applies to every prime.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
