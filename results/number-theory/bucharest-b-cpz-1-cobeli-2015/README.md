# B-CPZ-1: Conjecture 1

## Finite, separated Z-game solitons for every prime

**Pomirleanu Vlad-Andrei** · **Proposed proof**

Mark each cell of the Z-game triangle where the square of a chosen prime divides the entry. The marked regions are finite and each contains exactly one starting cell. The proof controls their lifetime and separation even when diagonally adjacent cells count as neighbors.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/1511.04315) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Cristian Cobeli, Mihai Prunescu, Alexandru Zaharescu, *A growth model based on the arithmetic Z-game* (2015), [arXiv:1511.04315](https://arxiv.org/abs/1511.04315). Field: Number Theory & Combinatorics.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> Two distinct solitons S(p, g1), S(p, g2), neither overlap nor touch each other.

## Earlier result

Conjecture 1 (distinct Z-solitons S(p,g1), S(p,g2) neither overlap nor touch), read as: the connected component of {v_p >= 2} containing the first-row cell p^g is finite and contains no other first-row cell (hex adjacency of the brick layout). Proved for p = 2 and all g (S(2,g) has 3^{g−1} cells and depth 2^{g−1}, from the paper's Theorem 1). Exact certificates for every odd prime p <= 47 and every g <= 250 (13,916 cases, thresholds v_p >= 2 and >= 3, hex and 8-neighbourhood adjacency), and for the full 262,144-row triangle every component of {v_p >= 2} has exactly one root (p <= 47 all readings; p = 53..509 hex). General lemmas: every cell with v_p >= 2 has a parent with v_p >= 2; soliton edges follow R_{j+1} = |R_j − W_j|; if no soliton ever contains a second first-row cell then no p^2 divides a west-edge term (the p-part of the paper's Conjecture 2), so the full conjecture is at least as hard as Conjecture 2. The first 262,144 west-edge terms are squarefree. Open: odd p for all g.

## Earlier verification

Run from this folder:

```bash
read proof.md; cd code && cc -O3 -o zscan zscan.c && ./run_full.sh; python run_local.py <primes> 250 out.json
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
