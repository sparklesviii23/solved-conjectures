# 139 · Nabergall, Conjecture 8.9 - Triangle-free chord diagrams with one terminal chord

**Status: Proved**

Nabergall’s binomial sum counts the diagrams for every size $m\ge3$. The count concerns pairings of linearly ordered endpoints. A terminal chord has no outgoing crossing.

Two tableau rows enforce the triangle restriction. The row containing the largest entry detects terminal chords. A cycle of five substitutions gives a coefficient formula. A Laurent polynomial identity then yields the proposed sum.

- [Conjecture and source](problem.md)
- [Written proof with coefficient tables](paper.pdf) and [LaTeX source](paper.tex)
- [Integer certificate](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The first check verifies identities in three formal variables. This covers the full range of the coefficient calculation. A separate pairing search checks sizes three through seven.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
