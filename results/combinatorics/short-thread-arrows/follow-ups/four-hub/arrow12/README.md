# Game of Arrows: four branching vertices per piece

Question 11.4 of [the original paper](https://arxiv.org/html/2610.15145v1) asks whether parity holds when internal threads have at most two edges and leaf threads at most three. A fresh piece has neutral interior vertices and free leaves. This is a finite subclass audit, not a proof of Question 11.4 for an unrestricted piece and not a Lean formalization.

**Target.** For every such fresh piece with at most four branching vertices, its Sprague–Grundy value equals its edge count modulo two. Hence the same parity conclusion applies to trees if every piece separately satisfies those assumptions, by XOR. No degree bound is imposed. The aggregate verified-results.tsv is created only once all signatures are present and checked. It is not a certificate for any five-hub piece.

**Exhaustion.** The paper's twin lemma (Theorem 5.6 and its explicit extension to pieces, §10.4) removes equal branches in pairs, makes the attachment free and preserves both the Grundy value and edge parity. Splitting the freed vertex gives an XOR of strictly smaller pieces. All new leaf threads in any piece retaining a branching vertex were old threads ending at the split vertex (or a shorter portion thereof); their lengths are therefore at most three. A resulting hub-free path is covered at every length by Theorem 4.3. No new branching vertex appears. One can thus induct on edges and suppose each hub has at most one leaf arm of each length 1, 2, 3. After adjoining identical branches back, the result covers arbitrarily many vertices.

In a reduced piece with b positive branching vertices, its b-1 interhub threads contribute at most 2(b-1) edges and the arms at most 6b edges. For b=1,2, all pieces are covered by the source's ≤22-vertex census after all twin reductions. For b=3 the same holds except the unique maximum 23-vertex piece; both end hubs with all three arms then have a length-two connection to the middle hub, so they are twin branches and reduce. When other (non-arm) twins exist, carry out that reduction before using the source's twin-free census, not after.

For b=4 the reduced hub skeleton is either P4 or the claw. Along P4, each endpoint hub must carry at least two arms (4 masks); each of the other two hubs needs at least one (7 masks). Each of three joining threads has either length 1 or 2. Hence 6,272 oriented descriptions; 112 fixed by reversal (4 endpoint masks × 7 inner masks × 2 outer-link lengths × 2 middle-link lengths), giving 3,192 reversal orbits. For a claw the center has 8 possible arm masks and each satellite has 8 types (endpoint mask, joining length). A repeat type is a twin, so 8 × binom(8,3) = 448 descriptions suffice. Other twins in enumerated cases are harmless. These are counts of retained descriptions, not counts of all twin-free pieces. There are 1,111 path and 191 star signatures above 22 vertices; at most 31 and 29 vertices respectively.

**Implementation audit.** The compiled historical solver hash is 71cfcddca76aef6eee9ce5ab29d3a022189f54ef3a84541196b83980f7fd1bab; recompilation with GCC 14.2.0, g++ -O3 -march=native -std=c++17, was byte-identical on this host. For each status-labelled connected component the code records vertex, incoming, and outgoing masks. Orienting an edge at legal endpoints produces two components; XOR their values, take the mex over legal orientations. Free internal vertices split, global reversal swaps the incoming/outgoing masks, and the paths and clean/almost-clean positions may be evaluated by the paper's Theorems 4.3,10.3, with opposite blocked neighbour reduction from Lemma 10.6. Lazy target-mex queries search exactly the options for every smaller value and exclude the target; no sampling or approximate comparisons. Hash-table key equality checks all three masks. A node count of at most 31 keeps the option count at most 60. Replayed 288 random raw-rule tests covering values 0–5, and the 13-edge example with opening option values 0 and 2. The finite theorem is computer-assisted: archived rows and exact rerun recipe are provided, not kernel proofs.

**Resumption record.** The prior consolidated ledger had 3,576 unique valid signatures, including 3,129 path and 447 star. Regenerated the domain independently, retained prior rows, compiled the original code, and ran only the remaining 63 path + 1 star cases. Each new row is durably written to case_FAMILY_MASKS_CONNECTORS.log. No previous shard has been changed. Complete verification matches each signature, independently computed vertex count, asserted success and exact nimber before asserting set equality. The original validator provides a second final equality check.

**Replay (data audit, no dependencies beyond Python 3):** from a directory containing sibling arrow08/ and arrow12/, run python3 arrow12/audit_resume.py, followed by python3 arrow08/audit.py arrow12/verified-results.tsv. The first command merges independently generated signatures with individual completion records, rejects duplicates, and emits the merged table only when complete. For a full independent replay from supplied solver source without any saved rows, from the parent directory use:
```sh
g++ -O3 -std=c++17 arrow08/four.cpp -o four
python3 arrow08/makecases.py 1 31 | ./four > replay.txt
python3 arrow08/audit.py replay.txt
```
For a genuine interrupted resumption, do not delete successful rows. Compile the above executable to arrow12/four, then run python3 arrow12/audit_resume.py run 4.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../../README.md#ledger)
