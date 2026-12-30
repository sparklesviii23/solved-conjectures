# A subcubic counterexample to the short-thread parity question
[Research Issue #49](https://github.com/sparklesviii23/solved-conjectures/issues/49)

**Answer to Question 11.4: no.** In [Muchen Xu, *Nim heaps in the Game of Cycles: the parity conjecture fails on trees*, arXiv:2610.15145v1](https://arxiv.org/html/2610.15145v1#S11), the remaining question asks about pieces with internal threads of length at most two and leaf threads of length at most three. The tree below satisfies both restrictions. Its 38 markable edges are even, yet it is a first-player win. This is a computer-assisted disproof of that precise restricted statement, not a new disproof of the earlier unrestricted parity conjecture, and no minimality or priority claim is made.

## Construction

A half-piece A has vertices 0 through 18, and an edge for each pair on this list:

```text
0–3  3–1  1–2  0–4  4–5  5–6  1–7  7–8  2–9
2–10  10–11  11–12  5–13  13–14  14–15  13–16  16–17  17–18
```

Make B from a separate copy of A by subdividing its edge 5–13 once. Join the two vertices labelled 0 by a single bridge, leaving all edges initially unmarked and all leaves free. The markable piece has 39 vertices and 38 edges. The internal threads have length multiset `1×4, 2×5`; the leaf threads have length multiset `1×4, 2×4, 3×4`. Its maximum degree is three.

For an ordinary tree in Xu's conventions, add one new pendant edge to each of the 12 piece leaves. Those 12 new edges are precisely the unmarkable ones: each old leaf now has degree two and is special, and the 38 original piece edges remain non-pendant. The resulting tree has 51 vertices, 50 total edges, and exactly the one piece above.

## Winning opening and exact certificate

Orient the new bridge from A to B. Both endpoints initially have degree three, so the move is legal. The remaining games are the two disjoint halves with opposite single marks at their respective roots. Their sets of distinct follower nimbers are:

| Marked half | Edges | Follower nimbers | Grundy value |
|---|---:|---|---:|
| A, outgoing at root | 18 | 0,1,2,3,4,5,6,7,8,9,10,12 | 11 |
| B, incoming at root | 19 | 0,1,2,3,4,5,6,7,8,9,10 | 11 |

The minimum excluded nonnegative integer (mex) is 11 in each row. Their disjunctive sum has value `11 XOR 11 = 0`, so the opening wins. We do not need to compute the Grundy number of the entire fresh piece.

Each verifier enumerates literal legal edge orientations, with no clean-position, tandem-branch, or path shortcuts. In a connected residual component, an outward mark at an endpoint is permissible if another unmarked edge remains there, or an inward mark is already present; the inward rule is the reversal. A free vertex can be treated as having both signs from the start. Update the marks, cut the edge, evaluate the XOR of its two independent components, and take mex over all legal orientations. Induction on the number of unmarked edges proves the recursion. All computations use integers.

## Replay

Run either verifier with Python 3.10+ and no third-party packages:

```sh
python3 verify_q11_4.py
python3 verify_second.py
```

The first derives the realization as an ordinary tree and the legal winning opening; the second prints the exact follower sets. Both are independently written, and both passed. The second program reports 13,453 and 14,222 cached nontrivial subpositions; the first also counts the singleton base case in each table.

## Larger even sizes

This example yields a counterexample for every even markable size at least 38. At the free endpoint of a length-one leaf thread, replace its free status by two fresh length-one twin arms (the endpoint becomes a neutral hub). Xu's twin cancellation, Theorem 5.6 and its piece formulation, makes the hub free again after removing the two arms, hence preserves the game. The former leaf thread becomes a length-one internal thread; the new leaf threads also have length one. Repeat. This preserves the caps and maximum degree three, without claiming that 38 is minimal.

The archive also supplies `witness.json` (both the piece and ordinary-tree edge lists) and `verify_third.py`, an independent residual-edge-mask checker that prints results for both orientations of the opening. It also passed.

## Related cases

The [follow-up index](follow-ups/README.md) contains the low-branch census, star-skeleton theorem and local pruning checkers.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
