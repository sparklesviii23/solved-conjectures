# 178 · De Gaspari, Section 2.2 - Stability of noisy threshold consensus on regular hyperbolic tilings

**Status: Proved**

Start with all spins equal to one. Each spin needs at least $j$ neighbours with value one at the previous step. An independent error forces a zero with probability $\varepsilon$.

For triangular faces the result holds for $1\le j\le d-3$. For larger faces it holds for $1\le j\le d-2$. In both cases the probability of a zero is at most $C(d,f)\varepsilon$ for all sufficiently small error rates, at every vertex and time.

The proof uses geodesic lines through edge midpoints. A finite colouring gives functions that control paths back to the errors. For triangles, a correction on each distance shell supplies the required increase along those paths.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Angle bounds and finite shell checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
