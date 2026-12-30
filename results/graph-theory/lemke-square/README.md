# Pebbling numbers of the eight-vertex Lemke products

Credit: **sparklesviii**. AI-assisted computational proof.

## Result

Let `G` and `H` be Lemke graphs with eight vertices. The Cartesian
product `G □ H` has pebbling number **64**. This holds for
each of the 253 unordered pairs from the 22 isomorphism classes.
See the [22 graph records](data/graphs.tsv) and the [253 pair records](data/pairs.tsv).
Pairs can contain two copies of the same graph. In particular, the
square of the original Lemke graph has pebbling number **64**.

A pebbling move removes two pebbles from one vertex and puts one
pebble on an adjacent vertex. The pebbling number is the least
number of pebbles that guarantees a pebble can reach any selected
target, for all initial placements. With 63 pebbles, put one at
each vertex other than the target. No move is possible. The upper
bound uses the exact checks and reductions listed below.

This result does not prove Graham's conjecture for other graphs.
Gu's [counterexample to the general conjecture](https://zenodo.org/records/25153601)
uses a different graph. This package makes no priority claim.

## Proof and replay

1. Read the [catalogue and hard-root reduction](notes/42.md).
   The catalogue completeness comes from the published classification
   in [Graph pebbling algorithms and Lemke graphs](https://doi.org/10.1016/j.dam.2019.02.028).
   The parameters come from [Doppelgangers and Lemke graphs](https://doi.org/10.1016/j.disc.2018.06.028).
2. For two roots of eccentricity three, use [42](notes/42.md),
   [42_xv](notes/42_xv.md), [43](notes/43.md), and [44](notes/44.md).
   Eccentricity is the greatest distance from a vertex.
3. For one root of eccentricity two and one root of eccentricity
   three, use [50](notes/50.md). Include the B6 correction.
4. For two roots of eccentricity at most two, use [49](notes/49.md).
   Its B6 supplement handles exceptional cases.
5. The [fixed-square final check](notes/27.md) gives a separate check
   at target (2,2) of the original Lemke square.

Run the exact JavaScript checks with Node.js:

```sh
node replay.mjs --quick
node replay.mjs
```

The first command checks the catalogue and the antipodal certificates.
The second command also runs the row and chain checks. Some checks can
take several minutes. No external JavaScript packages are necessary.
The checks support the proof notes. They do not enumerate all initial
placements as a single job. [Uyar's independent work](https://aliuyar.dev/math/graham-pebbling-lemke/)
gives earlier bounds and exact values at selected roots.

## Lean scope

`lean/LemkeSquare.lean` defines the graph and its move rule. It proves
that the 63-pebble placement fails at each target and states the
64-pebble upper bound. It does not prove the upper bound or the 253
products in Lean.

```sh
lean lean/LemkeSquare.lean  # Tested with Lean 4.19.0
```

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
