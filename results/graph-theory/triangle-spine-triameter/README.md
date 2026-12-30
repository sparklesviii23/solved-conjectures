# Triangle-Spine Triameter
**Status: disproved.** [Original arXiv preprint](https://arxiv.org/abs/2609.03478) · [companion catalogue, line 2224](https://github.com/JanPastorek/AutoGraphForge/blob/4d1a8afc99447cacd2328cca20e47b6493e8dbc5/results/survivors_by_touch_normalised.txt#L2224)

The catalogue predicts that every nontrivial chordal claw-free graph has triameter at most twice its outer-connected domination number plus seven. Triameter is the largest sum of the three pairwise distances of a triple. An outer-connected dominating set dominates all vertices outside itself, and the induced subgraph outside it is connected.

Use three triangles on {2,5,6}, {0,8,9}, {3,7,10}, with connecting edges 6–8 and 9–10. Add tails 5–12–4 and 7–11–1. This connected 13-vertex graph has no cycles except the triangles: all intertriangle and tail edges are bridges. Thus it is chordal. Its maximum degree is three, and every degree-three vertex has two adjacent neighbors in its triangle, so the graph contains no induced claw.

Take S = {0,1,2,3,4}. Its complement induces the path 12–5–6–8–9–10–7–11. Every vertex of the path has a neighbor in S: 12 has 4, 5 and 6 have 2, 8 and 9 have 0, 10 and 7 have 3, and 11 has 1. Thus the outer-connected domination number is at most 5. The terminal triple (1,3,4) has pairwise distances 3, 9, and 7, respectively for pairs (1,3), (1,4), and (3,4). These distances follow from the forced bridges and the single-edge distances between ports in each triangle. So the triameter is at least 19 while the proposed upper bound is at most 17. These one-sided inequalities already disprove the conjecture. The independent Python replay computes the exact values, 19 and 5.

Replay: `python3 checks/replay.py`; finite Lean certificates: `lean Proof.lean` (Lean 4.19.0, Std). The Lean certificates check a perfect elimination ordering, absence of an induced claw, the connected remainder and domination, and distance lower bounds from two integer functions changing by at most one across edges. The text connects those facts to the graph-theoretic statement. The title is descriptive. No publication-priority claim.

## Follow-up

[A ten-vertex counterexample and the sharp replacement bound](sharp-bound.md): for connected claw-free graphs, triameter is at most six times the domination number minus one. For each outer-connected domination number, a chordal claw-free graph attains the corresponding bound. The original thirteen-vertex Lean certificate is unchanged.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
