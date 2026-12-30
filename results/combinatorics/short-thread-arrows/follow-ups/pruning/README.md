# Arrow question 11.4: branched decorations that universally free their hub

Notation: i is a fresh pendant path of length i at hub h, and d[ab] is a length-d path from h to a new satellite v, with two fresh pendant paths of lengths a,b at v. Tips are free, every other new vertex neutral. Only h may meet the exterior. These are normal-play equivalences in arbitrary legal exterior states, not just outcome checks for trees.

**Six-edge theorem.** In an arbitrary exterior, the decoration (1,1[13]) can be deleted if h is made free. The reduced game has the same Grundy number. This has no identical siblings or three distinct direct leaf arms. Unlike a twin it is not symmetric about its marked root. Independent verifier audit.py reconstructs 36 safe response positions and checks all 118 first-move/reply pairs using raw incident-edge orientations. fork6.json is that complete finite witness.

**Verification principle.** Initially treat h as free; play only on the decoration. A position is safe if a proximal edge remains unmarked or the marked proximal edges include both orientations at h. Define P as the set of safe positions s for which every legal one-mark successor t has a legal successor u in P. Well-foundedness follows by the strictly diminishing number of unmarked edges. An initial P-state guarantees the claimed equality: play original plus reduced. Mirror every exterior move; safety gives legality in both directions. Answer an interior challenge by a certified reply; the reply is legal in the actual game since the resulting safe state cannot saturate h monochromatically and all other vertices were checked. This is a second-player strategy in their disjunctive sum.

**Implementation lemma.** P implies that the Grundy number at a free h is zero: every option is nonzero since it has a P option, and terminal P states have value zero. Thus when constructing P we may safely skip nonzero xor of the free-hub arms. This filter is optional; audit.py verifies the six-edge certificate without it. Branch states are stored as disjoint plus/minus masks; single-arm move legality is checked only at endpoints that could have become fully marked. A failed P test is not a counterexample to universal equality.

**Catalogue.** Among subsets of nine distinct arm types (lengths 1,2,3 plus either connector 1 or 2 into any of the three leaf pairs 12,13,23), audit.py finds sixteen inclusion-minimal protected subsets of at most twelve edges. These include the prior (1,2,3); see audit.out. The procedure ignores a superset as soon as it contains a protected subset, because then the hub is already free after deleting the protected subset; leftover arms separate, with exactly known Grundy numbers equal to their edge parities. The other fifteen are thus additional local reduction patterns in this catalogue, not priority claims. Starting with the 448 star-skeleton signatures surviving the previous three-leaf/twin reductions (degenerate cases included), 275 contain at least one of the additional patterns. This leaves 173, with at most 33 edges instead of 38. This does not resolve all signatures or the general conjecture. The six-edge representative independently checks the general minimax implementation; the other patterns are exact checks but do not have a second independent implementation here.

Replay: python3 -B audit.py (writes fork6.json); python3 -B forks.py 12 (checks all xor-zero candidates through 12 edges except nonminimal supersets of 123). No nonstandard dependencies.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../README.md#ledger)
