# Bermond’s Lobster Conjecture

Credit: **sparklesviii**

## Status

Open. This snapshot records results with a stated scope and work that remains. It does not claim a full proof or disproof. [Research issue #71](https://github.com/sparklesviii23/solved-conjectures/issues/71).

## Original question

Graceful labeling of every finite lobster. [Bermond’s problem as stated in Krop’s work](https://arxiv.org/abs/1402.3994).

The maximum-degree-four result is in [#59](https://github.com/sparklesviii23/solved-conjectures/issues/59). This issue tracks the unrestricted problem.

## Results in this snapshot

- **Labeling one branch per spine site.** The isolated-site checker covers arbitrary spine lengths, arbitrary gaps and independent positive branch sizes. The mixed version allows a site to carry one direct leaf instead. The direct-run extension permits adjacent direct-leaf sites, with a bare vertex between each head site and other decorated sites. The construction passed a separate review and replay.
- **Labeling consecutive branch sites.** Join tables handle arbitrary-length runs of heads. The guarded version allows positive widths subject to local conditions. The all-run version removes these conditions when each head has at least three children and exactly one bare vertex separates consecutive runs. The proof uses a finite construction-state check, not a bound on tree order.
- **Direct leaves and wider branching.** The three-site construction permits arbitrary direct-leaf counts at all three head sites. Separate labeling methods cover dense direct-leaf supplies, large head abundance and particular stretched spines. These methods have hypotheses on supplies, placement or arithmetic. They do not form a coverage proof for all lobsters.
- **External asymptotic construction.** The quantitative note extracts a fixed-suppressed-chain cutoff from [Younso’s archived preprint](https://github.com/Aky-lab/graceful-asymptotic-preprint/releases/tag/v1.6). It does not verify the full preprint or give a universal all-tree cutoff. An uncovered pattern in a labeling method is not an ungraceful tree.

## Files

- [Progress log](UPDATES.md). Read this file for the order and scope of the main results.
- [Evidence and replay index](REPLAY.md). Read this file to find the proof notes, exact checks and tests.

The [degree-four result](../../results/graph-theory/bermond-degree-four/README.md) includes its existing Lean arithmetic checks. No new Lean formalization is claimed for this snapshot. No priority claim is made. The checks are not external peer review.

[Verification](verification.md) records the release checks.

## Work that remains

Remove width and spacing requirements in the single-head constructions. Then address multiple heads and arbitrary direct leaves at the same sites.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../README.md#ledger)
