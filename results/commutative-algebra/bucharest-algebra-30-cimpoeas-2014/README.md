# ALGEBRA-30: Conjecture 1.12

**Status: PROVED**

Source: Mircea Cimpoeaş, *On the Stanley depth of edge ideals of line and cyclic graphs* (2014), [arXiv:1411.0624](https://arxiv.org/abs/1411.0624). Field: Commutative Algebra.

## Statement

Text as it appears in the source (copied from the PDF text layer; formulas can be imperfect):

> sdepth(S/J_n) = ⌈n/3⌉, for all n ≥ 10 with n ≡ 1 (mod 3). [J_n = edge ideal of the n-cycle; bracket type lost in PDF text, read as ceiling: paper gives sdepth(S/J_10)=4, sdepth(S/J_13)=5]

## Result

Conjecture 1.12 holds: sdepth(S/J_n) = ceil(n/3) = (n+2)/3 for every n >= 10 with n = 1 (mod 3), J_n the edge ideal of the n-cycle. The upper bound is the source's Theorem 1.9(2). Lower bound: by Herzog-Vladoiu-Zheng, an interval partition of the independence complex of C_n with all tops >= (n+2)/3. Recursion (Theorem 2): inserting a path a-b-c between n and 1 turns a partition of Ind(C_n) with tops >= m into one of Ind(C_{n+3}) with tops >= min(m+1, ceil((n+5)/3)) (each size-m interval gains a or c, the faces containing b are doubled, and the new faces containing both 1 and n are covered by a path partition). Induction from the n = 10 partition gives every n = 1 (mod 3). Explicit partitions for n = 16, 19 (SAT) and the constructed ones up to n = 31 pass two independent checkers.

## Replay

Run from this folder:

```bash
read result.md; sh sat/replay.sh
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
