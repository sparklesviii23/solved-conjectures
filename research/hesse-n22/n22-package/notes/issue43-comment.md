**N22 package: self-contained proofs of v₃ ≥ 141/200 and v₃ ≥ 19/25, partial Lean formalization, cloud replays.** No new bound. N22 is not solved: the proved qutrit range is 19/25 ≤ v₃ ≤ (1+4cos(π/9))/6.

[Commit 6942ba61](https://github.com/sparklesviii23/solved-conjectures/commit/6942ba616cf90121cd9fdc1a03f45f3bac40e99a) on branch `formalization/n22-issue-89` · [landing page](https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/README.md) · [paper (PDF)](https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/paper/n22-paper.pdf) · [Markdown](https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/paper/n22-paper.md) · [claim ledger](https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/CLAIMS.md) · [CI run](https://github.com/sparklesviii23/solved-conjectures/actions/runs/48985958456)

**Exact, computer-assisted (replayed from empty directories on GitHub Actions, Python 3.13):**
- Part I of the paper gives the complete #89 qutrit proof of 141/200 in one block: polar pair sampler, conditional normal mean, STAR simulator, tail m ≤ 7/20, the seven middle and three upper profiles with every inequality stated. `verify_conditional_pair.pyz` passes in 53 s. Eight deliberate corruptions are rejected.
- The separate 7/10 certificate used by the ququart transfer is written out too: 9 bands with 486 cells, plus the tail m ≤ 27/80.
- 19/25: the primary net is 14837787123729201/19703248369745920 and the alternative certificate gives 1137500628808064973/1379227385882214400. The 3/4 net is 662726296582250139/22517998136852480 and the 151/200 net is 211971359341989283090371/19386420135960405606400. All four match the archived logs exactly.
- Restricted bounds that depend on files absent from `a8257b9` now replay. The missing members are fetched from release `hesse-research-2026-12-02` and checked against its SHA-256 manifest. This covers 351/400 (three outcomes), 41/50 (rank one, four outcomes), 7583/10000 (four outcomes) and the WH cover.

**Lean 4 (no `sorry`; only `propext`, `Classical.choice`, `Quot.sound`):**
- Definitions over all finite outcome types: `N22.UniversalAt d v` means v_d ≥ v.
- The contact reduction (`N22.contact_reduction`, `N22.universalAt_of_normalized`).
- Optimality conditions (`N22.helstrom_optimality`) and compactness of the simulable set.
- The trace-one ternary lemma (`N22.trace_one_ternary`), binary caps, sampling and monotonicity.
- (1+4cos(π/9))/6 is the root ≥ 1/2 of 72x³−36x²−18x+1.
- **Not formalized:** the bounds 141/200, 7/10 and 19/25 themselves.

**Corrections and negative findings:**
- `k760.gz` exports byte-identically to `v760.gz`. The `verifyk.py` cross-check therefore confirms the implementation, not a second certificate. The independent second certificate is `affine760.gz`.
- The 19/25 note says the corrected triple effects stay positive "because the raw polynomial was positive". That holds only after summing the six orders of each unordered triple. The paper states it that way.
- The note's termination argument for the 3-cycle reduction is imprecise. The decreasing quantity is the count of edges 1, 6 and 8. Soundness is unaffected.
- `qutrit-hesse-local/verify.py` does not itself certify that its basis is polar or that the commutator sum vanishes. A new exact tool, `tools/polar_constants.py`, checks both.
- Stale headings in the #89 chain ("0.59", "0.702", "7/10", Strict-counterexamples) are tabulated in an appendix of the paper.
- `ed298cb` already contained 35401/50000 when #89 was filed with 141/200.
- The 0.66361698 common-reducing-line bound keeps a GAP: its transfer argument was not rederived.

**Hesse:** Part III (sharp polar bound, local theorems, stability) is labelled work in progress. It is not a bound on v₃.

Replay (R = absolute path of `research/hesse-n22/workspace/try`):
```sh
cd "$(mktemp -d)"
python3 -ISB "$R/free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz"
python3 -ISB "$R/qutrit-three-quarters/replay.py" "$R/qutrit-beyond755/v760.gz" 19/25
python3 -ISB "$R/qutrit-beyond755/affine_check.py" "$R/qutrit-beyond755/affine760.gz" 19/25
```
