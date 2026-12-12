# Inventory agent: audit notes

Date: 2026-12-12. Snapshot: `a8257b9a662605a68789815c61b622d201d4dce6`. Paths are relative to `research/hesse-n22/workspace/try/` at that commit unless stated.

## Outputs

- `paper/sections/70-restricted.tex` (label `sec:restricted`; new labels `rem:r-converse`, `lem:r-extremal-ranks`, `lem:r-reduction`, `cor:r-small-systems`, `thm:r-three-outcomes`, `thm:r-corank-one`, `rem:r-vora-ternary`, `lem:r-whitening`, `thm:r-four-outcomes`, `thm:r-few-contacts`, `cor:r-five-seven`, `thm:r-contact-34`, `rem:r-contact-more`, `prop:r-defeats`, `rem:r-other-obstructions`, `tab:restricted-replays`).
- `paper/sections/90-ledger.tex` (label `sec:ledger`, longtable `tab:claim-ledger`, 137 rows in sections A--H and J). It needs the packages `longtable` and `array` in the preamble.
- `CLAIMS.md` (same 137 rows in Markdown).
- `paper/refs.bib` (exactly the eight catalogue references: Cobucci2026, Oszmaniec2017, Guerini2017, Hirsch2017, Kotowski2025, Wang2026WH, Wang2026Quarter, Vora2026). All fields come from the catalogue text; the catalogue gives surnames only, so no first names appear.
- `notes/stale-titles.md`.
- Replay logs in `replay/agent-logs/inventory/` (22 logs).

A test document with the lead's `macros.tex`, both sections and `amsmath,amssymb,amsthm,longtable,array` compiles with `tectonic --only-cached` (exit 0). References to labels of other sections are undefined in that test, as expected. Remaining overfull boxes are below 10 pt (ledger cells). BibTeX could not be tested offline because `plain.bst` is not in the Tectonic cache. The section uses `\sloppy` ... `\fussy` to allow breaks in long `\texttt` paths.

## Method

Logs and issue comments were used as an index. Each statement in the section and ledger was checked against the primary note at `a8257b9` (or the issue comment when the source folder is absent from the snapshot). Every certificate-backed restricted result whose verifier and data are in the snapshot was replayed with `cd <empty dir> && /usr/bin/time -l python3 -ISB <verifier> [args]` (Python 3.15.2). Verifiers outside the sparse checkout were exported with `git archive a8257b9 <folders> | tar -x` into scratch together with their sibling directories.

## Replays (all from a fresh empty directory)

| Log | Verifier (args) | Exit | Wall | Peak RSS |
|---|---|---|---|---|
| ladder_results | `free-mass-cover/ladder/verify_ladder_results.pyz` | 0 | 22.7 s | 20.6 MB |
| cost_ratios | `free-mass-cover/ladder/normalized-polar/verify_cost_ratios.pyz` | 0 | 40.0 s | 25.8 MB |
| recovery | `free-mass-cover/recovery/verify_recovery.pyz` | 0 | 5.0 s | -- |
| gram_ceiling | `free-mass-cover/fixedframe/gram/verify_gram_ceiling.pyz` | 0 | 2.9 s | 22.4 MB |
| true_polar | `free-mass-cover/fixedframe/polar/verify_true_polar.py` | 0 | 0.05 s | 17.0 MB |
| strict_gap_hesse | `directional-selection/strict-gap/check_qutrit.py` | 0 | 0.05 s | -- |
| ternary | `joint-certificates/qutrit-structure/verify_ternary.py` | 1 | -- | -- |
| projsos_weights | `qutrit-projected-sos/weights.py` | 0 | 2.0 s | 25.5 MB |
| projsos_polar | `qutrit-projected-sos/polar.py` | 0 | 0.02 s | 15.5 MB |
| constrained_r16 | `qutrit-constrained-traces/proof.py r16.gz` | 0 | 1.0 s | 22.4 MB |
| constrained_r165 | `qutrit-constrained-traces/proof.py r1.65.gz` | 0 | 1.6 s | 22.6 MB |
| anchorcover | `qutrit-anchor-cover/replay.py` | 0 | 12.3 s | 35.9 MB |
| anchorlift_av3 | `qutrit-anchor-lift/liftcheck.py av3.gz` | 0 | 2.0 s | 30.4 MB |
| anchorlift_region | `qutrit-anchor-lift/region.py av3.gz band3.json` | 0 | 2.1 s | 30.9 MB |
| three_weights_w80 | `qutrit-three-weights/verify3.py w80.gz` | 0 | 2.8 s | 31.2 MB |
| meanfields_e70 | `qutrit-mean-fields/verify_extra.py e70.gz` | 0 | 3.4 s | 34.1 MB |
| gap6 | `qutrit-distinct-triples/verify_gap6.py` | 0 | 0.02 s | 15.6 MB |
| flag | `qutrit-distinct-triples/verify_flag.py` | 0 | 1.0 s | 18.4 MB |
| corrupt_constrained_r16_R2 | `proof.py` on a copy of `r16.gz` with `R` = 2 | 1 (AssertionError) | -- | -- |
| corrupt_meanfields_e70_lo | `verify_extra.py` on a copy of `e70.gz` with lower cutoff 1/2 | 1 (AssertionError) | -- | -- |
| corrupt_constrained_r16_gram0 | `proof.py`, first Gram integer +1 | 0 | -- | -- |
| corrupt_meanfields_e70_gram0 | `verify_extra.py`, first nonzero Gram integer +1 | 0 | -- | -- |

The first attempts of the anchor-lift, anchor-cover, three-weights and mean-fields replays failed with `ModuleNotFoundError: algebra` because my export omitted the sibling folder `qutrit-trace-sos`. After exporting it, all passed; the logs above are the passing runs. This was an export error on my side, not a verifier defect. The two "gram0" corruptions were accepted with a slightly different positive net. This is sound behaviour: a unit change in one Gram entry gives another valid certificate. Claim-changing corruptions were rejected.

## Discrepancies and gaps

1. **Partial clone.** The checkout is a partial clone (`blob:none`). At the start 8,883 of the 9,984 blobs under `research/hesse-n22` at `a8257b9` were not local. `git show` and `git archive` fetched the needed blobs lazily. One `git ls-tree -l` call failed to fetch blobs `85c74ad7...` and `d6ede80e...` from the promisor remote; I stopped it. No refs were changed.
2. **Certificate data absent from the snapshot** (also absent from `workspace/paper/verifiers`):
   - `joint-certificates/qutrit-structure/ternary_nodes.json` (three outcomes, 351/400). Replay exits 1.
   - `low-outcome/nodes3.json.gz`, `nodes4.json.gz` (rank-one d+1 outcomes 41/50 and 4/5; universal inputs 659/1000 and 556/1000; rare-effect and ball results).
   - `verify_global.pyz` with `cover.json` (`WH-global-certificate.md`); only `verify_global.py` is present.
   - `verify_five_global.pyz` (`Five-outcome-global.md`); only `verify_five_global.py` is present.
   - `free-mass-cover/verify_free_mass_cover.pyz` and its `support/` modules named in `free-mass-cover/Result.md` and `free-mass-cover/replay.txt`. The replay command printed at the end of `free-mass-cover/Result.md` cannot be run from the snapshot.
   - Folders cited on issue #43 but never committed: `qutrit-star-exact-0715` (the 143/200 milestone), `qutrit-four-label-residual-pilot`, `qutrit-frame-adaptive-rtx`, `qutrit-exact-arsenal-lp`, `qutrit-quartet-072`, `qutrit-quartet-certify`, `qutrit-three-kill-tests`, `qutrit-star-d2-band`, `qutrit-star-ceiling-073`, `qutrit-two-point-sdp`, `qutrit-qubit-projection`. Commits 381d3b0, 58c6bc5 and be0c0cc cited there are not in the history of `a8257b9`.
   Consequence: Theorem thm:r-four-outcomes (0.7583) is replayed only in its last step; its two inputs (351/400 and 41/50) are not replayable. The section marks both with `[GAP: ...]`.
3. **#89 bound versus the archive.** The commit `ed298cb` cited by #89 already contains `qutrit-075` (177/250) and `qutrit-unrestricted-lift` (35401/50000). Issue #43 comment 4 (2026-12-03) cites 35401/50000 as the certified floor. #89 (2026-12-06) nevertheless claims 141/200, and the catalogue records 141/200. This is not an error in #89, but the catalogue bound is not the best bound in its own source commit. Ledger row G09.
4. **Inconsistent early value.** `Five-outcome-global.md` calls `u=74377460209/110940450000` (about 0.67043) "the unrestricted qutrit visibility". `Gram-volume-and-flag-lift.md` gives `74377460209/112500000000` (about 0.66113) with the same numerator. The source of the first value was not located. Possibly a typo; the lead should not quote either without a check.
5. **Real-input reduction.** `Cost-ratios.md` justifies the jointly real claim in two sentences. Lemma lem:r-reduction(2) gives a full argument (conjugation-averaged witness, real maximizer, Caratheodory in the six-dimensional real symmetric space). It modifies Steps 1, 2, 4, 5 of the lead's thm:contact-reduction. The lead should confirm the wording matches the final reduction proof.
6. **Outcome-count reduction.** The bounded-outcome results need an extreme maximizer. The lead's Step 2 takes any maximizer. Lemma lem:r-reduction(1) picks an extreme point of the face of maximizers (Krein--Milman) and uses Lemma lem:r-extremal-ranks (injectivity, sum of squared ranks at most 9). The notes state this in one or two sentences (`Four-reports.md`, `Cost-ratios.md`, `Ternary.md`); the written proof in the section is mine and should be checked.
7. **Four-outcome proof, small systems.** `Four-reports.md` says "a rank-one extremal is covered at 0.82 by the earlier four-ray simulator". The section instead uses Remark rem:r-converse: a strict-failure contact system with at most four rays yields a rank-one measurement with at most four outcomes and threshold below v. Both routes use the 41/50 theorem.
8. **Common reducing line (0.6636).** The source is the last section of `free-mass-cover/ququart/Universal-spare.md`; the scalar is printed by `verify_spare.pyz` in the archived transcript ("The sharp-flag transfer at qutrit visibility 0.70 exceeds 0.66361698"). I recomputed $(4w-h)/(4-h)=0.663617$ at $w=7/10$. The transfer formula from `Master-lift.md` was not rederived. Marked GAP.
9. **Weyl--Heisenberg.** `WH-global-certificate.md` (archived 2026-12-02) states the same results as Wang (#29, 2026-11-27) for $d=3$ and 0xVora (#67, 2026-12-02) for the flagged $d=4$ family. Its data are absent, and the snapshot gives no date of origin. The section counts it as an unreplayed separate certificate, not as an independent confirmation.
10. **0xVora Theorem 7.** Issue #67 states $(16+18\sqrt2)/49$ for rank-one four-outcome and all three-outcome qutrit measurements. The catalogue review does not record it. The section mentions it in Remark rem:r-vora-ternary with that caveat. There is no conflict: the project's 351/400 is a larger lower bound for three outcomes, and its 41/50 is smaller for four rank-one outcomes.
11. **Supersession.** Every restricted or contact-level result at a visibility at most 19/25 is implied by thm:qutrit-1925 (via Lemma lem:mono and Remark rem:r-converse). This includes 0.7583, 29/40, 71/100 and all contact-level 3/4 theorems. The ledger marks them "superseded by A26". This depends on the 19/25 agent's verification of thm:qutrit-1925. No proof in my section uses thm:qutrit-1925.
12. **Seven-ray Statement 2** concerns admissible (not tight) seven-ray sets, so it is not implied by the 3/4 theorem. It remains open but is no longer needed. Ledger D24.
13. **Conditional lemma.** The $k=6$ sparsification (`qutrit-k6-bridge-proof`) is conditional on an unproved complex extension of MSS Interlacing Families III, Theorems 5.4/2.7. Ledger D23.
14. **Dates.** Commit dates are in -0500; issue-comment times are UTC. Items archived in `ed298cb` have no earlier git date; the ledger writes "<=2026-12-02 (ed298cb)".
15. **Issue comment counts.** Comment numbers in the ledger are 0-based in the order of `notes/inputs/issue43.json`.
16. **Stale headings** are listed in `notes/stale-titles.md`. The most important are `Universal-spare.md` ("0.59"), `Polar-extension.md` ("0.702"), `Pair-cover.md` ("7/10"), `Centered-stars.md` (body 0.67575; the note is used only for the STAR simulator), `Strict-counterexamples.md` (heading suggests a counterexample; the note is the contact reduction), and the MASTER log scoreboard (177/250, "0.75 still OPEN").
17. **Not posted.** The project file `AGENTS.md` asks for issue comments on #43/#44. Per brief rule 3 nothing was posted.

## Checks done by hand

- Remark rem:r-converse: the identity $\operatorname{tr}((A_i-\alpha s_iI)D_v(dp_iP_i))=0$.
- Lemma lem:r-whitening: Kantorovich bound $\sin\theta\le(\sqrt\kappa-1)/(\sqrt\kappa+1)$ and the per-label surplus $t_is_i[(b-v)/3-b\sin^2\theta_i]$.
- Omission threshold $C(b)=4r/(1+r)^2$ from $\kappa(I-cP)=1/(1-c)$.
- Simplex threshold formula at $d=3$: $8/9$.
- Profile count of `verify_cost_ratios.pyz`: 23 profile files (10 at 29/40 for six contacts, 4 for seven, 1 for eight, 3 all-contact, 1 ratio tail, 4 tilted tails), matching the verifier output.
- Balanced-weight radii: verifier prints 1267/5000, 391/2000, 151/1000, 1049/10000, 483/10000, 17/10000 (issue comment rounds to 25.34%, ..., 0.17%).

## Decisions needed from the lead

1. Recover the missing certificate data (item 2) from the 2026-12-02 release, or downgrade thm:r-three-outcomes, thm:r-corank-one and thm:r-four-outcomes to "certificate not replayable" in the main text.
2. Decide whether Remark rem:r-converse and Lemmas lem:r-extremal-ranks, lem:r-reduction belong in the Reduction section (they modify thm:contact-reduction).
3. Add `longtable` and `array` to the preamble.
4. Decide whether to keep Remark rem:r-vora-ternary (an uncatalogued claim of prior work).
5. Decide whether the ledger should keep the "superseded by A26" convention for contact-level rows before thm:qutrit-1925 is signed off.
