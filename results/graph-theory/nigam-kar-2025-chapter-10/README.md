# 261 · Nigam Kar, Chapter 10 - Quantum automorphism groups of 3-connected planar graphs in O₃⁺

**Status: Proved**

For a finite simple 3-connected planar graph $X$, the quantum automorphism group $\operatorname{Qut}(X)$ is a closed quantum subgroup of the free orthogonal quantum group $O_3^+$.

The proof finds an invariant real subspace of dimension at most three. Its coordinate functions separate the vertices. Polynomial interpolation then recovers every entry of the original magic unitary.

The argument uses the geometric constructions of García, Montealegre, Ríos-Wilson and Valenzuela for stable pair colors. For cycle supports, an extra step recovers invariant matrices on the edges. Any nonzero residual entry would force a copy of $K_{4,4}$ in the graph.

- [Conjecture and references](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Example checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The tests check six finite examples across the three types. They also check the linear equations for the wheel and prism. The general result relies on the cited geometric lemmas.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
