# 160 · Suwama, Question 1.3.11 - Trace-zero noncommutators of every size over one regular local ring

**Status: Disproved**

The ring $\mathbb Q[x,y,z]_{(x,y,z)}$ has embedding dimension three. For every $n\ge2$ it admits a trace-zero matrix of size $n$ that is not a single commutator.

The first diagonal entry is $z$. The off-diagonal entries in the first row and column are distinct monomials of the same degree in $x,y$. Two trace identities force the corresponding entries of both factors into the maximal ideal. Their products cannot give $z$.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Coefficient checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check the coefficient argument for sizes 2 through 100. The proof applies to all sizes from two onward.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
