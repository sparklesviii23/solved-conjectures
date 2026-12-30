# Cut complexes of circular and Möbius ladders: Question 9.2

Credit: **sparklesviii**

## Question and result

[Agarwal, Basak, Dubey, and Ghosh, Question 9.2](https://arxiv.org/pdf/2612.16996#page=32) asks about the remaining cut complexes of circular and Möbius ladders. Let the ladder have `n` rungs, with `n ≥ 5`. Use β for the value in the source at cut parameter `2n − 4`.

| Ladder | `2n − 4` cut complex | `2n − 3` cut complex |
| --- | --- | --- |
| Nonbipartite | Wedge of β three-spheres | One circle |
| Bipartite | One two-sphere wedged with β + 1 three-spheres | Two disjoint circles |

The table gives homotopy types. The written proof applies at every `n ≥ 5`.

## Check the result

- [PROOF.md](PROOF.md): Facets, rail graph, cocycles, and homotopy types.
- [RailCocycle.lean](RailCocycle.lean): Formal checks of rail connectivity and cancellation for pairs of closed walks. The identification with the original cut complex and the homotopy classification remain in the written proof.
- [verify-ladder.js](verify-ladder.js): Exact checks of the three- and four-vertex facet rules and the bipartite cocycle for 5 to 20 rungs. These finite checks are not part of the proof.
- [verification.txt](verification.txt): Reproduction results.
- [UPDATES.md](UPDATES.md): Research and verification record.

Run these commands in this folder. Use Node.js 22 or later and Lean 4.19.0 with Elan:

```sh
node verify-ladder.js
lake update
lake exe cache get Mathlib/Algebra/BigOperators/Group/Finset/Basic.lean Mathlib/Tactic/Abel.lean
lake env lean RailCocycle.lean
```

The result has not been externally refereed. No priority claim is made.

[Research thread #64](https://github.com/sparklesviii23/solved-conjectures/issues/64)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
