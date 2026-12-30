# B-MOT-3: Conjecture 3

## Lower bound on the stabilization exponent

**Pomirleanu Vlad-Andrei** · **Partial result**

As the exponent grows, the last partition number near a power is predicted to stabilize. The spacing of consecutive partition numbers forces any stabilization threshold to exceed a basic logarithmic estimate by a further logarithmic correction. Existence of the threshold remains open.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/2501.03754) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Mircea Merca, Ken Ono, Wei-Lun Tsai, *Do perfect powers repel partition numbers?* (2025), [arXiv:2501.03754](https://arxiv.org/abs/2501.03754). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> For each fixed non-negative integer d, there is an integer L_d for which M_k(d) = L_d for all sufficiently large k.

## Earlier result

Definitions as in the source: Delta_k(n) = min over integers m of |p(n) - m^k|; M_k(d) = the largest n with Delta_k(n) <= d; L(d) = the largest n with p(n) - 1 <= d. Statements 3 and 4 are proved equivalent to each other and to the finiteness of K(d) = {k : some p(n) > d+1 lies within d of some m^k, m >= 2}; any eventual value must be L(d), and the least admissible N_d is 1 + max K(d); unconditionally N_d >= floor(log2(d+1)) + 2, and N_d = O(log d) under an explicit uniform hypothesis. Restricted to n <= 10^5, the least N_d is computed exactly for all d < 10^60 (matching the source's Table 4). Open: finiteness of K(d) for any d, even d = 0.

## Earlier verification

Run from this folder:

```bash
read answer.md; replay in its section 8 (about 4 minutes)
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
