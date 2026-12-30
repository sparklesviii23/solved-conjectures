# The chordal zombie damage bound

**Original question.** On connected chordal graphs, do the cop and zombie damage numbers agree, and does Davila’s proposed half-domination bound hold?

**Source:** [Davila 2026](https://arxiv.org/html/2607.16382v1#S7)

**Research thread:** [Research thread #39](https://github.com/sparklesviii23/solved-conjectures/issues/39).

**Result: Conjecture 21 is false as stated.** The ordinary and zombie damage
numbers are equal on connected chordal graphs, but the proposed upper bound
of half the connected domination number (rounded down) is false.

A 12-vertex chordal graph has connected domination number 3 and both damage
numbers equal to 2. The sharp replacement is the connected domination
number minus one; an explicit family attains it.

**Source:** Randy Davila, [The Zombie Damage Number of a Graph, Conjecture 21](https://arxiv.org/html/2607.16382v1#S7).

- [Full proof and counterexample](proof.md)
- [Exact minimax replay](replay.py) and [output](verification.txt)

The universal results have written proofs. The independent replay checks
the 12-vertex witness. No Lean formalization, external refereeing, or
priority claim.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
