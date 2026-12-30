# 318 · Holroyd–Janson–Wästlund, question after Theorem 7 - Perfect minimum-length matching of two planar Poisson processes

**Status: Proved**

Almost surely, the red and blue points admit a perfect matching for which no finite change reduces total Euclidean length. The two processes are independent and have the same intensity. The proof gives existence without a translation-invariant choice.

A function with Lipschitz constant one gives a lower bound for the length of every pair. The proof adjusts boundary values on disks and passes to a limit. It then uses counts in parallel strips and a comparison of two functions to obtain a matching that attains the bound on every pair.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.10 or later and `shasum`. The exact checks cover 256 finite assignments with boundary prices, 2,064 random walk counts and 136 pairs of crossing chords. The passage to the infinite plane is in the written proof.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
