# 152 · Berthon–Katoen–Winkler, Section 6 - Deciding sure parity with multiple probability thresholds for parity objectives

**Status: Proved**

For a finite rational Markov decision process, it is decidable whether one policy satisfies a parity objective on every possible path and meets all the other parity thresholds in probability. The policy can use random choices and unbounded memory.

The procedure computes the closure of the attainable probability vectors. A point on its boundary can be impossible to attain. A test for equality on each relevant face removes actions and adds a condition that must hold with probability one. Each recursive call decreases the dimension.

- [Question and sources](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact examples](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check two examples with the same closed interval of probabilities. Only one example attains the upper endpoint.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
