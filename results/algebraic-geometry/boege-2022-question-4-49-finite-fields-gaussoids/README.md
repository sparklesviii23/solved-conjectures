# 322 · Boege, Question 4.49 - Finite forbidden minors for Gaussian conditional independence over finite fields

**Status: Partially proved**

For each prime $p$, algebraic realizability over $\mathbb F_p$ has a finite forbidden-minor characterization. The proof bounds the size of each connected component in the marginal dependence graph. The bound can depend on $p$.

Over $\mathbb F_4$, components can have any size. A different argument proves that checking all minors on at most four variables suffices. A path on four vertices shows that the bound is sharp.

The proof leaves the other nonprime finite fields open.

## Files

- [Question, definitions and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Enumeration over the four-element field](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and `shasum`. The script uses exact finite-field arithmetic. It checks normalized matrices through order four and every proper labelled minor of the path example.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
