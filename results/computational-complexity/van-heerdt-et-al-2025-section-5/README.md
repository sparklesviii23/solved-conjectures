# 148 · van Heerdt et al., Section 5 - Undecidability of equivalence for unary nondeterministic probabilistic automata

**Status: Proved**

No algorithm decides whether two such automata give equal initial-state values at every word length. This holds for maximum and minimum semantics. For maximum semantics the automata can share one transition system and use only zero and one as terminal weights.

Two states encode each counter or instruction indicator by a scaled difference. The maximum over stochastic rows implements a conditional decrement. The two designated states give different values exactly when the simulated program has reached its halt instruction.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Example compiler](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks use exact integer numerators for three programs, including a halted program, a loop and an unbounded counter.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
