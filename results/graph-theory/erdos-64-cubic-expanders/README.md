# Power-of-Two Cycles in 3-Connected Cubic Expanders

**Original question.** Does every graph of minimum degree at least three contain a cycle of power-of-two length? The available manuscript tackles sufficiently large 3-connected cubic graphs with fixed positive expansion.

**Source:** [Erdős Problem 64](https://www.erdosproblems.com/64)

**Research thread:** [Research thread #16](https://github.com/sparklesviii23/solved-conjectures/issues/16).

**Author:** Pomirleanu Vlad-Andrei  
**Status:** Written proof draft for independent review. The full [Erdős–Gyárfás conjecture (Erdős Problem 64)](https://www.erdosproblems.com/64) is not resolved here.

The manuscript shows that for every fixed positive edge-expansion bound, every sufficiently large 3-connected cubic graph satisfying that bound contains a simple cycle of power-of-two length. A second theorem allows avoidance of a prescribed polylogarithmic vertex set, which also gives a version with arbitrary subdivisions on polylogarithmically many exceptional edges.

- [Paper (PDF)](paper.pdf) · [LaTeX](Paper.tex) · [Markdown](paper.md)
- [Lean arithmetic companion](Lean/ResidueAndDyadic.lean) · [Graph statements](Lean/GraphStatements.lean) · [Kernel audit](Lean/verification.txt)
- [Replay scripts and outputs](Replay/)

Lean 4.11.0 checks 11 arithmetic lemmas. The graph-statement definitions type-check without asserting the graph theorems. The routing and probabilistic estimates are written proofs, not Lean-verified. The Python replays check finite diagnostics; the argument does not rely on finite enumeration.

To reproduce the checks, run `sh Lean/check.sh` with Lean 4.11.0 on your PATH, and run both `*_replay.py` scripts in `Replay/` with Python 3.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
