# 328 · Pękała–Przybyło, Problem 12 - Minimum degree for strong 1/k-majority edge colouring

**Status: Proved**

For every integer $k\ge2$, the least sufficient minimum degree is $\delta_k=k^2+1$.

At this degree, $k+1$ colours suffice. The proof first bounds the colour counts at some vertices. It then uses alternating Euler tours to balance pairs of colours. A final change on selected edges moves the remaining excesses to vertices that can accept them.

The complete bipartite graph $K_{k^2,k^2+1}$ gives the lower bound. For $k=2$, each colour can cover at most six edges of $K_{4,5}$. Three colours cannot cover its 20 edges. This disproves Conjectures 10 and 11 in the cited version.

The source is Paweł Pękała and Jakub Przybyło, [On Strong Majority Edge Colourings with Few Colours](https://arxiv.org/abs/2608.04122v1), Sections 4 and 5. The general threshold question is Problem 12 on page 13 of version 1. The proof concerns finite simple graphs.

## Files and checks

- [Problem, source and numbering](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.10 or later. The program checks all 1,048,576 placements of one colour on $K_{4,5}$. It also checks the degree calculations for $2\le k\le500$ and the final recolouring on six graphs with adjacent destinations. The proof for all $k$ is independent of these tests.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
