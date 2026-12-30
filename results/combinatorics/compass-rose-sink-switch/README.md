# Compass-Rose Sink Switch

**Answer: no.** [Shaviv’s Question 16](https://arxiv.org/pdf/2110.05416#page=21) asks if isomorphic double-rooted arrow boards are always related by universal symmetries and “trivial changes.” The source illustrates a trivial change by replacing an empty ray with another empty ray; it does not define the phrase more generally. The answer is negative under that interpretation, and even if **any single-cell change preserving abstract double-rooted graph isomorphism** is allowed. This is separate from [Conjecture 15](../compass-rose-mirror/README.md), which classifies universal symmetries.

## Four-edge witness (the stronger interpretation)

Use coordinates starting at 0. An arrow points to all cells on its ray. The northwest cell is the start and the center is the goal. The boards are:

    A                 B
    SE E  N           SE N  N
    W  W  E           W  W  N
    S  S  S           S  S  S

In both boards the start has arcs to (1,1) and (2,2), and the center has one arc to (1,0). In A the only other arc is (0,1) → (0,2); in B it is (1,2) → (0,2). Swapping (0,1) and (1,2) preserves the two roots and gives the full directed graph isomorphism. The start reaches the goal in one move.

**Invariant.** A change at one cell affects the outdegree of at most that cell. If the entire rooted graph remains isomorphic, the sum of all outdegrees is preserved, so the changed cell's outdegree must also remain unchanged. Consequently any sequence of such changes preserves the entire labeled outdegree vector, except that a universal main-diagonal reflection transposes the vector. The universal symmetry theorem in Conjecture 15 leaves no other operation. In B, (1,2) has outdegree 1; in A it has outdegree 0, and the same is true of its transpose (2,1). Thus no allowed sequence takes A to B.

Four edges are minimal among solvable 3-by-3 boards under this stronger interpretation. With at most three arcs, the start must have a nonempty ray of two arcs, and the center contributes one arc, so every other cell is a sink. Hence the start must point directly to the center and use SE. All empty arrows can first be made to agree with the target board, preserving the labeled graph. If the centers differ, a single change then reaches the isomorphic target board and is allowed.

## Even smaller with the literal empty-ray moves

    A                 B
    SE N  N           SE N  N
    W  N  E           W  NE E
    S  S  S           S  S  S

The start has the same two arcs; the center points to top-middle in A and top-right in B. Those two sinks can be swapped to give an isomorphism, but reflection would turn the central N to W, not NE. Empty-ray moves never change the labeled edge set. This three-edge example is minimal among solvable 3-by-3 boards by the two start arcs and one unavoidable center arc.

## All allowed odd sizes

For odd n≥3 let a=(0,n−2), b=(1,n−1) and c=(0,n−1). In A, start with S everywhere, then put SE at the start, N at c, and E at both a and b. In B change a and b to N. In A the only arc out of the pair {a,b} is a→c; in B it is b→c. No other arrow points to a or b: downward rays cannot hit a, and the only cell directly above b is c, whose ray is empty; the start diagonal hits neither. Thus swapping a and b is a rooted isomorphism. In both graphs the start reaches the center directly. The outdegree at b in B is 1, but at both b and its transpose (n−1,1) in A it is 0. The stronger invariant again rules out all allowed moves.

## Replay and scope

Run `python3 verify.py` and `lean Proof.lean` (Lean 4.19.0, Std only). Python rebuilds the rays, checks both small examples and checks the family at odd sizes 3, 5, 7, 9 and 21. Lean checks the four-edge witness's involution, edge preservation, roots, solvability and degree data. The all-size construction, move invariant and symmetry classification are mathematical arguments, not end-to-end Lean formalizations. No priority claim is made.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
