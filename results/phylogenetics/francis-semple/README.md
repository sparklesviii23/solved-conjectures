# Francis–Semple Conjecture 1.4: reviewed proof packet

**Original question.** Do displayed rooted triples determine binary normal phylogenetic networks without near-sibling reticulations, while allowing near-stack reticulations?

**Source:** [Francis–Semple 2026](https://doi.org/10.1007/s00285-026-02483-2)

**Research thread:** [Research thread #10](https://github.com/sparklesviii23/solved-conjectures/issues/10).

**Statement.** Binary normal phylogenetic networks on the same leaf set, with no near-sibling reticulations but allowing near-stack reticulations, are determined up to label-preserving isomorphism by their sets of displayed rooted triples. Source: Francis–Semple, J. Math. Biol. 93 (2026), 69, [Conjecture 1.4](https://doi.org/10.1007/s00285-026-02483-2).

**Read first:** PASS05-LEGAL-REATTACHMENT.md assembles the final induction argument. A genuine ordered reticulated cherry with source leaf a, reticulation leaf b and other-parent visibility W has the extra observable condition bx|c ⇒ ax|b for exterior x and c∈W. The strengthened detector localizes false records to a specified near-stack. If its upper parent u does not dominate the lower attachment q, the displayed triples contradict the new implication. If u dominates q, the false record yields a smaller admissible binary realization, using triple-preserving compression. In a minimum counterexample that reduced network must be the same as the genuine reduction. However a genuine reattachment there would create forbidden near-siblings. For two genuine records, reattachment is unique by visibility and the fixed branch witnesses of eligible heads.

**Dependencies.** PASS03-INTERNAL-ATTACHMENT.md provides the structural detector classification. PASS04-OBSERVABLE-SELECTION.md §3 provides the compression, with exact admissibility checked in PASS06-INDEPENDENT-CHECK.md. PASS07-INDEPENDENT-PATH-AUDIT.md independently checks the switching choices, quartet argument, visibility and false-record classification, and the final two-branch elimination. Earlier provisional filters inside the historical notes are not substitutes for the corrected PASS05 implication.

**Verification level.** Structural written proof with independent in-project review, not an external referee report or full Lean formalization. Finite enumeration is diagnostic only and not a premise. No priority claim.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
