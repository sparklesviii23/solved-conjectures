# ALGEBRA-2: Conjecture (end of Section 2, unnumbered)

## Stanley depth of every power of the homogeneous maximal ideal

**Pomirleanu Vlad-Andrei** · **Proposed proof**

The Stanley depth of a monomial ideal measures how many variables can remain free in each piece of a decomposition. A circular marking rule partitions the monomials in every power of the homogeneous maximal ideal. The proposed formula is the number of variables divided by one more than the power, rounded up.

[Paper (PDF)](report/paper.pdf) · [Read online](report/paper.md) · [LaTeX source](report/paper.tex) · [Report files](report/)

[Original question](https://arxiv.org/abs/0808.2657) · [Bucharest reports](../../../research/bucharest-reports/README.md)

---

Source: Mircea Cimpoeaş, *Some remarks on the Stanley depth for multigraded modules* (2008), [arXiv:0808.2657](https://arxiv.org/abs/0808.2657). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> We conjecture that sdepth(m^k) ≤ ⌈n/(k+1)⌉. Using the computer, see [14], one can prove that this conjecture is true for small n. Also, the conjecture is true for k = 1, from [9], [5]. [Intro form: 'We conjecture that sdepth(m^k) = ⌈n/(k+1)⌉, for any positive integer k.'; m = (x1,...,xn); ceiling brackets lost in PDF text]

## Earlier result

The conjecture sdepth(m^k) = ceil(n/(k+1)) is proved for every n and k with ceil(n/(k+1)) <= 9 (by hand when it is <= 4, with certificates checked by independent checkers for 5..9). Method: splitting off a variable reduces to n = (k+1)(d-1)+1; a cycle-lemma decomposition gives each degree-k monomial u the cone u K[x_G(u)] on its d cycle-lemma starting points (disjoint, by a laminarity lemma on cuts), and the remaining 'cores' reduce the theorem to a hitting-set statement HS(d, j) about interval partitions of a cyclic Boolean family on d + j(d-1) points with tops >= d; HS(d, j) is trivial for j >= d-2, proved for j = d-3 (Hall, and a Hall-free proof) and for j = d-4 for every d >= 6 (an explicit bracket-weight construction), and certified for all d <= 9 and for HS(10, 2..6). Round 3: by the Bracket Lemma of ALGEBRA-3 applied directly on the cycle (minimal hitting sets have size j+2), HS(d, j) holds whenever 2j >= d-2. A barrier is proved: when 2(d-2) > j(j+3) no statement about all up-sets can give HS(d, j) (this includes j = 1, d >= 5). Open: HS(10, 1) and HS(d, j) for d >= 11, 1 <= j <= floor((d-3)/2), hence the conjecture when ceil(n/(k+1)) >= 10. The upper bound is known (Hilbert depth).

## Earlier verification

Run from this folder:

```bash
read result.md and result_r2.md; bash cyc/replay.sh && bash r2/replay.sh && bash r3/replay.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
