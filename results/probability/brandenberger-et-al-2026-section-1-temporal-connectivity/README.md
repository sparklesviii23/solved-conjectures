# 217 · Brandenberger et al., Section 1 - Sharp threshold for temporal connectivity of random geometric graphs

**Status: Proved**

For the unit torus in dimension $d\ge 2$, define

$$
v_K=\min_{\lambda>0}\frac{1}{\lambda}\int_{\mathbb R^d}K(\|z\|)e^{\lambda z_1}\,dz,
\qquad \kappa=\left(\frac{\sqrt d}{2v_K}\right)^{1/(d+1)}.
$$

At radius $a n^{-1/(d+1)}$, the probability of temporal connectivity tends to zero for $a<\kappa$ and to one for $a>\kappa$. The assumptions on $K$ are those of Theorem 1.1 in the source. They include the hard distance cutoff.

The upper bound on travel distance counts paths with increasing edge labels. For the other direction, a finite construction sends a group of reached vertices from one small cube to the next. It keeps one time label per edge. An estimate on the probability of failure applies to all ordered pairs of vertices.

- [Question, model and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The checks concern the discrete construction and single-label tests. The asymptotic result is in the proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
