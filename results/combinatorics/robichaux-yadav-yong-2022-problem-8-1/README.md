# 254 · Robichaux, Yadav and Yong, Problem 8.1 - A positive equivariant Littlewood–Richardson rule for OG(n, 2n+1)

**Status: Proved**

The coefficient of a simple-root monomial in $O_{\lambda\mu}^{\nu}$ counts decorated triples. A triple consists of a subset of $[n]$, a set of positive roots and a word in commuting letters. A finite coloring test determines the excluded words. Each root in the triple supplies a choice of a simple root.

For example, the two words for $O_{(2),(2)}^{(2,1)}$ each contribute $t_2$. The answer is $2\gamma_1+2\gamma_2$.

The proof uses spin coordinates and a Gröbner degeneration of an incidence scheme. The implementation uses polynomial reduction to compute the same exclusions as the coloring test. The lists can be large. The rule gives a finite count and makes no polynomial-time claim.

- [Question and references](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Counting rule](rule.py), [tests](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.10 or later. This checks all 584 triples through rank three against the unit, symmetry and divisor identities. Run `python3 -B rule.py` for an example product.

An [optional rank-four test](rank4.py) uses Singular. Run `python3 -B rank4.py` to check the divisor identity for all 4,096 triples. The test uses commutativity and the unit to reduce the calculation to 430 systems.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
