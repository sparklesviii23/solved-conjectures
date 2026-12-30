# 105 · Charvin–Catenacci Volpi–Polani, Conjecture 1 - Uniqueness and injectivity in the information bottleneck

**Status: Disproved**

A strictly concave information curve can have two optimal canonical bottlenecks at the same rate. Their output probabilities differ even after relabeling. Their common posterior channel maps two different probability distributions to the same input law.

The input is uniform on the vertices of a regular polygon. At a small positive rate the optimal posterior means point toward the sides. Reflection symmetry then permits two choices of output probabilities. Each choice uses exactly as many symbols as the input.

The proof applies to all sufficiently large even input sizes. For each such size the channel uses a sufficiently small positive perturbation. The proof gives no minimum alphabet size. It establishes strict concavity on the full rate interval.

The question is from Appendix D of *Exact and Soft Successive Refinement of the Information Bottleneck* by Hippolyte Charvin, Nicola Catenacci Volpi and Daniel Polani.

- [Problem and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Algebra checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover selected coefficients and the dependence among the rotated distributions. The proof of optimality is analytic.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
