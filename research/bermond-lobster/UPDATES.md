# Progress log

## 2026-12-14

### Labeling one branch per spine site

The isolated-site checker covers arbitrary spine lengths, arbitrary gaps and independent positive branch sizes. The mixed version allows a site to carry one direct leaf instead. The direct-run extension permits adjacent direct-leaf sites, with a bare vertex between each head site and other decorated sites. The construction passed a separate review and replay.

[Isolated heads with arbitrary gaps and arbitrary positive widths](evidence/bermond_full_04_isolated.md) · [Nonadjacent decorated sites, without a degree or spacing cap](evidence/bermond_full_04_nonnegative.md) · [Isolated positive heads and arbitrary runs of direct leaves](evidence/bermond_full_04_directrun.md)

### Labeling consecutive branch sites

Join tables handle arbitrary-length runs of heads. The guarded version allows positive widths subject to local conditions. The all-run version removes these conditions when each head has at least three children and exactly one bare vertex separates consecutive runs. The proof uses a finite construction-state check, not a bound on tree order.

[One bare vertex between nonempty runs: a local contact theorem](evidence/bermond_full_02_contacts.md) · [Two-sided width-independent insertion at a bare terminal](evidence/bermond_full_02_runpump.md) · [Every pattern of adjacent heads, when every true width is at least three and bare sites are isolated](evidence/bermond_full_02_runs.md) · [Mixed α block with a five-head interior](evidence/bermond_full_02_mix.md) · [Exact odd-width interface for three isolated sites](evidence/bermond_full_02_oddports.md) · [One bare site between runs of stars: a sufficient parity language](evidence/bermond_full_04_runs.md) · [Three odd runs with a singleton middle run and at least one longer outer run](evidence/bermond_full_04_outer.md)

A further frozen construction covers bare gaps of length one or at least four, still with widths at least three. Its author replay passed; separate review was pending at the snapshot. Gaps of length two and three are outside this result. [Gap construction](evidence/bermond_full_02_gaps.md).

### Direct leaves and wider branching

The three-site construction permits arbitrary direct-leaf counts at all three head sites. Separate labeling methods cover dense direct-leaf supplies, large head abundance and particular stretched spines. These methods have hypotheses on supplies, placement or arithmetic. They do not form a coverage proof for all lobsters.

[Three isolated heads with independent direct leaves at their supports](evidence/bermond_full_04_triple.md) · [An explicit alternating-site construction with arbitrary positive head widths](evidence/bermond_full_04_apron.md) · [A bare internal site removes the singleton-head condition](evidence/bermond_full_04_onehole.md) · [Residue transport through a junction of arbitrary width](evidence/bermond_full_04_exclusion.md) · [A stronger junction criterion, including a prime-modulus class with no width congruence](evidence/bermond_full_04_prime.md) · [Two junctions facing one another](evidence/bermond_full_04_faces.md) · [Unrestricted two-level attachments once the head count is linear](evidence/bermond_full_02_dark.md) · [Long total spine with only a bounded number of marked sites](evidence/bermond_full_02_marked.md)

### External asymptotic construction

The quantitative note extracts a fixed-suppressed-chain cutoff from [Younso’s archived preprint](https://github.com/Aky-lab/graceful-asymptotic-preprint/releases/tag/v1.6). It does not verify the full preprint or give a universal all-tree cutoff. An uncovered pattern in a labeling method is not an ungraceful tree.

[An explicit cutoff for a fixed number of chains, and a v1.6 audit](evidence/bermond_full_04_v16.md)

### Open at this snapshot

Remove width and spacing requirements in the single-head constructions. Then address multiple heads and arbitrary direct leaves at the same sites.
