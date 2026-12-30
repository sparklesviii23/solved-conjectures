# Forcing long paths in minimum Wiener index orientations

**Original question.** For every k ≥ 3, is there a 3-colorable graph in which every minimum-Wiener orientation contains a directed path of length at least k?

**Source:** [Gao 2017](https://doi.org/10.1016/j.dam.2017.07.007)

**Research thread:** [Research thread #4](https://github.com/sparklesviii23/solved-conjectures/issues/4).

**Proved** · Full proof · Graph theory · Verified 2026-11-27

For every k ≥ 3, a finite 3-colorable graph forces a directed path of length k in every minimum Wiener index orientation.

[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Notes](notes/) · [Code and data](replay/)

Question posed by Yibin Fang, Yubin Gao in [Counterexamples to the conjecture on orientations of graphs with minimum Wiener index](https://doi.org/10.1016/j.dam.2017.07.007), Discrete Applied Mathematics (2017), Conjecture 19 in the 2024 survey.

## Statement

For every k ≥ 3, a finite 3-colorable graph forces a directed path of length k in every minimum Wiener index orientation.

## Verification

Lean 4.34.0-rc1 (Lean core and Std) compiles every module with warnings as errors. Lean scope: full existential statement.

```text
'ForcedPath.Vertex.forcedPath' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Replayed by Lean and leanchecker. A separate Python program reproduces finite checks.

Review status: Not yet independently refereed.

## Reproduce

From the repository root:

```sh
bash results/graph-theory/forced-path/verify.sh
```

[Back to the catalog](../../../README.md)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
