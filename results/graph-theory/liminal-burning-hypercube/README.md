# Liminal burning on hypercubes

**Status: proved for every fixed \(k\ge 2\).** Let \(b_k(Q_n)\) be the number of rounds under optimal play in the reveal-and-burn game of Bonato, Marbach, Marcoux and Mishura. With \(m=\lceil\log_2 k\rceil\), we prove
\[
 b_k(Q_n)=n-1\qquad\text{whenever }n\ge\max\{7,2k+2m\}.
\]
This explicit bound is sufficient, not claimed optimal. The proof uses the stated rule that the Arsonist picks from the current reveal menu.

The \(k=1\) case is an exception: the source already proves \(b_1(Q_n)=n\) for \(n\ge2\).

- [Proof with the smaller explicit threshold](proof.md)
- [Earlier marker construction at \(n\ge10k+30\)](original-marker-proof.md)
- [Exact replay](verify.py) and [verification log](verification.md)
- [Original question: §2 of *Between burning and cooling: liminal burning on graphs*](https://arxiv.org/html/2505.10727#S2). The upper bound uses the source's Theorem 5 and monotonicity in \(k\); the proofs supply explicit lower-bound strategies.

This package gives human-readable proofs and a finite integer-only replay, not a Lean formalization or a priority claim.

[Research Issue #45](https://github.com/sparklesviii23/solved-conjectures/issues/45)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
