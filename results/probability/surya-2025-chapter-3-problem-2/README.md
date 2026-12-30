# 249 · Surya, Chapter 3 Problem 2 - Maximum common induced subgraphs of random graphs of unequal orders

**Status: Proved**

Let $n\le N$ be the two graph orders. Let $p_1$ and $p_2$ be the respective fixed edge probabilities. Theorem 1 gives the typical maximum order for every relative growth rate. The formula maximizes a function of one variable, the edge density of the common graph.

For example, if $\log n=o(\log N)$, the maximum order divided by the following quantity tends to one in probability.

$$
\min\left(n,\frac{2\log N}{-p_1\log p_2-(1-p_1)\log(1-p_2)}\right)
$$

The proof also gives more precise results.

- If $\log n>(\log N)^{1/3}$, two consecutive integers suffice with probability tending to one.
- For smaller $n$, a finite linear program gives a deterministic location with bounded error in probability. Its evaluation can require a sum over all graphs of order $n$.
- If $p_2\ne 1/2$ and $n$ is asymptotic to a fixed multiple greater than one of the fraction above, every interval of fixed length misses the answer with probability bounded away from zero.

The proof concerns fixed edge probabilities. It gives no limiting distribution in the last case.

- [Question and reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite check](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The check compares two counts on all 65,536 pairs of labelled graphs of orders four and five. It tests the conditional moments and the constraints in the proof for three subgraph orders. The asymptotic arguments are in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
