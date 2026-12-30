# Matching Beats Domination
**Status: disproved.** [Original arXiv preprint](https://arxiv.org/abs/2609.03478) · [companion catalogue, line 1477](https://github.com/JanPastorek/AutoGraphForge/blob/4d1a8afc99447cacd2328cca20e47b6493e8dbc5/results/survivors_by_touch_normalised.txt#L1477)

The catalogue predicts that every nontrivial subcubic tree has matching number at most its total domination number. A total dominating set must give **every** vertex a neighbor in the set, including its own members. Subcubic means maximum degree at most three.

Take the path `3–0–1–5–2–4–9–8` and attach leaf 6 to vertex 1 and leaf 7 to vertex 4. It is a connected, ten-vertex subcubic tree. The pairs 03, 16, 25, 47, 89 are edges covering all ten vertices without repetition: the matching number is 5. The set {0,1,4,9} totally dominates the tree: 0 and 1 dominate one another, as do 4 and 9; all outside vertices have a neighbor in the set. Leaves 3, 6, 7, and 8 force respectively 0, 1, 4, and 9 into any total dominating set. Therefore the exact total domination number is 4, contradicting 5 ≤ 4.

For an unbounded gap, join k copies in a chain, adding an edge from vertex 2 of each copy to vertex 5 of the next. The degree bound is preserved because these distinct ports originally have degree two. Each join is a bridge, so the resulting graph is still a tree. The original perfect matchings and total dominating sets combine, and the same leaves still force every selected vertex. The exact gap is k.

Replay: `python3 checks/replay.py`; finite Lean certificates: `lean Proof.lean` (Lean 4.19.0, Std). The text proves the graph-theoretic disproof including the family; Lean checks the finite witness facts, not the general family. The title is descriptive. No publication-priority claim.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
