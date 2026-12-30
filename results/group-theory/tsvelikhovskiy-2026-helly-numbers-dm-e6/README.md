# 275 · Boris Tsvelikhovskiy, Section 4, Equation (20) - Helly numbers for parabolic subgroups of types D and E6

**Status: Proved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Root checks](verify.py)

For a connected almost simple complex algebraic group, the Helly number is $m+1$ in type $D_m$ for $m\ge4$. It is $7$ in type $E_6$.

The proof projects a minimal family with no common maximal torus to a Levi subgroup. A lifting lemma shows why the projected family still has no common maximal torus. At the larger of the two proposed values, repeated projections would force a collection of roots with pairwise inner product one. Neither root system admits the required collection.

Run **sh verify.sh** with Python 3 to check the determinants and enumerate the roots of $E_6$ and $D_4$ through $D_{10}$. The proof covers all $m\ge4$ without enumeration. External review is pending.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
