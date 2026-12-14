# Four-color caterpillar reconstruction: Bingham et al., Conjecture 6.1

Credit: **sparklesviii**

## Status

Open. This snapshot records results with a stated scope and work that remains. It does not claim a full proof or disproof. [Research issue #70](https://github.com/sparklesviii23/solved-conjectures/issues/70).

## Original question

Determine whether the four-color refinement of the principal specialization distinguishes all caterpillar trees. [Bingham et al., Section 6](https://arxiv.org/html/2610.31785v1#S6).

Conjecture 6.1 retains a variable for the number of colors used. Conjecture 6.2 asks the stronger question after setting that variable to 1.

## Results in this snapshot

- **Separate the two source statements.** Conjecture 6.1 retains the number of colors used; setting its marker to 1 gives the stronger Conjecture 6.2. The small-spine result uses the full invariant. Different moments rule out a collision. Matching moments do not prove a collision.
- **Necessary conditions and exact cases.** A collision for the full invariant requires at least three independent near relations among degree-weighted independent-set sums. The required rank grows with the number of spine sites. For the larger-spine relation bound only the scalar specialization is needed. Separate proofs cover specified gap patterns, dense regions and widely separated exceptional sites; their restriction on the target or rival is stated in each proof.
- **Recover a segment from transfer data.** Given its four-color spectral transfer matrix up to row and column scaling, the ordered sequence on the segment is determined without a bound on its length or its pendant-leaf counts. The independent algebra review and exact replay checked the revised proof. This is a local inverse, not extraction from the published invariant in all cases.
- **Extract transfer data in restricted settings.** The long-run arguments recover the needed data under explicit separation or phase hypotheses. They include selected long runs with arbitrary joining segments, and one- and two-change regimes in the selected phase sequence. The scalar extraction for arbitrary caterpillars remains open.

## Files

- [Progress log](UPDATES.md). Read this file for the order and scope of the main results.
- [Evidence and replay index](REPLAY.md). Read this file to find the proof notes, exact checks and tests.

The full and scalar versions use different data. Check the statement of each note before applying it. No new Lean formalization is claimed for this snapshot. No priority claim is made. The checks are not external peer review.

[Verification](verification.md) records the release checks.

## Work that remains

Extract enough local transfer data from the given polynomial without assuming long or arithmetically separated runs.
