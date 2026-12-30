# 309 · Manthey and van Rhijn, Section 5 - Short improving paths for one-dimensional Hartigan–Wong k-means

**Status: Partially proved**

From any initial clustering on the line, a local optimum can be reached in $O(n^4(1+(D/\delta_4)^2))$ improving transfers. Here $D$ is the total span and $\delta_4$ is the shortest span of four observations. For fewer than four observations, omit the ratio.

This gives a polynomial bound when $D/\delta_4$ is polynomial in $n$. Pairs and triples can be arbitrarily close. Two other cases have polynomial bounds.

- For independent Gaussian perturbations of points in $[0,1]$ with common standard deviation $\sigma>0$, the expected path length is $O(n^8(1+\sigma^{-2}))$.
- For a binary hierarchy of intervals, the length is $O(n^6)$ if the gap to the rest of the sample exceeds $8n^2$ times the diameter of each proper interval in the hierarchy.

**Open case.** A bound that depends only on $n$ and $k$ for all real inputs is still missing.

## Proof

First separate clusters that overlap. Next, move boundary points between adjacent intervals. Each such move decreases an integer that counts edges on a fixed list of paths.

An improving transfer can also skip a cluster or use the other end of the source interval. A short sequence of transfers then isolates one point and merges two intervals. Its cost decrease is greater than one quarter of the square of the shortest four-point span.

## Source and checks

- [Problem statement](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact finite checks](verify.py) and [recorded output](verification.txt)
- Bodo Manthey and Jesse van Rhijn, [Worst-Case and Smoothed Analysis of the Hartigan–Wong Method for k-Means Clustering](https://doi.org/10.4230/LIPIcs.STACS.2024.52), Section 5, p. 52:14

Run `sh verify.sh` here with Python 3.10 or later. The checks cover 2,416 starting interval partitions and 4,352 overlapping pairs. They use exact arithmetic. The bounds depend on the written argument. Independent review is welcome.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
