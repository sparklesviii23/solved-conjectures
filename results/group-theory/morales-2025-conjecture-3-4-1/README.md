# 164 · Morales, Conjecture 3.4.1 - A retract of a limit group can fail Hughes-free homology injectivity

**Status: Disproved**

A limit group $L$ has a retract $H$ that is free of rank four. For every field $K$, let $D$ be the Hughes-free division ring of $K[L]$. The inclusion map on first homology has a source of dimension three and a target of dimension two over $D$. It cannot be injective.

The example uses two copies of a free product of two free abelian groups of rank two. A cyclic amalgamation identifies one word in the two copies. The retraction kills this word in both copies.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder. The script checks the defining relations, some normal forms and the structure of the boundary matrix. The proof covers all finite sets of elements and all fields.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
