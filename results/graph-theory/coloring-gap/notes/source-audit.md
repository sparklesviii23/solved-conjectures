# Checked formal target for independent review

Theorem `ColoringGap.conjecture20` in ColoringGap.lean quantifies over every natural k ≥ 3. It produces a vertex type with an exhaustive duplicate-free finite enumeration, a symmetric irreflexive graph relation, and a proper coloring into Fin 3. For every proper coloring into Fin k, the theorem refutes the assertion that the induced orientation has score at most the score of every orientation. Using an enumerated type expresses the same finite-graph condition as labeling the vertices by Fin n.

IsOrientation requires exactly one direction per edge and forbids arcs between nonneighbors. directedW sums distance over the Cartesian square of the vertex enumeration. DistanceCount.lean defines distance by the least directed walk length on reachable pairs and zero otherwise. Colors strictly decrease along induced arcs.

The direct comparison is strictGap. Its competitor forward is independent of the coloring. The checked construction uses M = k(k+1)²+1. On at most (k+1)² ordered path-vertex pairs, the competitor's distance is at most k. Every other reachable pair of distinct vertices is an arc. This gives an upper bound m+k(k+1)², enough for strict comparison with m+2M. The sharper copy count in candidate.md uses an exact distance sum and is unnecessary for the checked theorem.

## Source correspondence

Section 4 sums directed distances over ordered pairs and gives unreachable pairs weight zero. Its minimum ranges over all orientations. The definition of an induced orientation sends each edge from the higher color to the lower one. The ordinary undirected index in the introduction uses unordered pairs. [Source, §4, printed p. 7](https://arxiv.org/pdf/2303.11405#page=7) · [Color rule and Conjecture 20, printed p. 9](https://arxiv.org/pdf/2303.11405#page=9)

SourceAudit.lean proves that the walk-based distance equals shortest simple-path length when reachable, including zero on the diagonal. It proves that a proper coloring induces a legitimate orientation and that the constructed graph admits a proper Fin k coloring for every k ≥ 3. Finally, attainedGap produces one minimizing orientation before quantifying over colorings and proves strict separation from each induced score. Fin k allows unused colors, so a requirement to use all k colors would only restrict the colorings covered.

## Reproduce the verification

Run from this directory with the installed Lean toolchain.

```sh
set -eu
export ELAN_TOOLCHAIN=leanprover/lean4:v4.34.0-rc1
export LEAN_PATH="$(mktemp -d)"
for module in Review DistanceCount Expanded Competitor ColoringGap SourceAudit; do
  lean -o "$LEAN_PATH/$module.olean" "$module.lean"
done
"$(lean --print-prefix)/bin/leanchecker" -v Review DistanceCount Expanded Competitor ColoringGap SourceAudit
printf '%s\n' 'import SourceAudit' '#print axioms ColoringGap.conjecture20' '#print axioms ColoringGap.distanceAsSimplePath' '#print axioms ColoringGap.attainedGap' | lean --stdin
```

All six modules compiled from source and passed kernel replay. The axiom report lists only propext, Classical.choice, and Quot.sound. The problem supplies no fixed runner template. The checked statement and source correspondence are ready for independent human review.
