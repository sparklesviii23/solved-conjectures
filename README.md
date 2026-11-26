# Biology Proofs

Proofs and reproducible computational certificates for mathematical problems motivated by biology.

## Phylogenetics

The [score-three case of Fischer’s Conjecture 2](Final_Proof_k3.md) establishes that a labelled unrooted binary tree with at least 12 leaves is uniquely recovered by maximum parsimony from the alignment of all binary characters that score exactly three on it.

Exact certificates cover 12–21 leaves. A counting argument and a shared-cherry induction extend the result to all larger trees. The [replay guide](Replay_k3.md) gives commands for the Python and C++ programs and the four Lean 4 modules. Lean checks supporting lemmas. The theorem combines written mathematics and exact computation.

The [balanced quartet result](Quartet_Blocks.md) proves the sharp cutoff for all positive k for pairs that differ by re-pairing disjoint pendant balanced quartets. The conjecture for arbitrary tree pairs with k ≥ 4 remains open.

Download the [complete replay archive](fischer-parsimony-replay.zip) for the Python and C++ sources, certificate data, and original directory layout. The Lean modules are also available directly in this repository.
