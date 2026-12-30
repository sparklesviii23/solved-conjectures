# A strict gap between minimum Wiener orientations and coloring-induced orientations

**Original question.** For every k ≥ 3, is there a 3-colorable graph whose proper k-colorings never induce a minimum-Wiener orientation?

**Source:** [Gao 2017](https://doi.org/10.1016/j.dam.2017.07.007)

**Research thread:** [Research thread #7](https://github.com/sparklesviii23/solved-conjectures/issues/7).

**Proved** · Full proof · Graph theory · Verified 2026-11-27

For every k ≥ 3, a finite 3-colorable graph has smaller minimum Wiener index than every orientation induced by a proper k-coloring.

[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Notes](notes/) · [Code and data](replay/)

Question posed by Yibin Fang, Yubin Gao in [Counterexamples to the conjecture on orientations of graphs with minimum Wiener index](https://doi.org/10.1016/j.dam.2017.07.007), Discrete Applied Mathematics (2017), Conjecture 20 in the 2024 survey.

## Statement

For every k ≥ 3, a finite 3-colorable graph has smaller minimum Wiener index than every orientation induced by a proper k-coloring.

## Verification

Lean 4.34.0-rc1 (Lean core and Std) compiles every module with warnings as errors. Lean scope: full existential statement.

```text
'ColoringGap.conjecture20' depends on axioms: [propext, Classical.choice, Quot.sound]
'ColoringGap.attainedGap' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Replayed by Lean and leanchecker. A separate Python program reproduces finite checks.

Review status: Not yet independently refereed.

## Reproduce

From the repository root:

```sh
bash results/graph-theory/coloring-gap/verify.sh
```

[Back to the catalog](../../../README.md)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
