# 251 · Bašić et al., Conjecture 18 - Two cleaners of visibility one can clean ten vertices at once

**Status: Proved**

Two cleaners can clean at least ten vertices at the same time on every connected graph of order at least ten. They can clean the entire graph if it has fewer vertices. The count is taken after a move and before the gas spreads.

The bound is sharp. On the Heawood graph, each vertex that leaves sight gets gas again. Incidence in the Fano plane limits the number of clean vertices to ten.

The lower bound has a computer-assisted proof. A stationary cleaner protects the components outside its closed neighborhood. The proof reduces possible counterexamples to four finite families of graphs of maximum degree three. The program finds a strategy on every graph in the lists.

- [Question and reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite search](finite.cpp), [replay script](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 and a C++17 compiler. The search checks 196,871 graphs, including repeated labelings. A separate search checks all 105 reachable states on the Heawood graph.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
