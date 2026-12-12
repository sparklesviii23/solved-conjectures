# N22 formalization and publication work log

Owner: formalization and publication agent (Claude Code). A separate agent continues the Hesse research in the live workspace; this package does not depend on it.

## Fixed inputs

- Checkout: `/Users/vii/Projects/harness/proof-harness/n22-formalization` (blobless, sparse), branch `formalization/n22-issue-89` created from `a8257b9a662605a68789815c61b622d201d4dce6` (head of `research/n22-distinct-triples-601` on 2026-12-12).
- Original #89 source `ed298cb`: `free-mass-cover/` and `Exact-threshold.md`, `verify_threshold.py` are byte-identical at ed298cb and a8257b9 (`git diff --stat` empty).
- Input hashes: `INPUTS.sha256` (SHA-256 of 209 blobs at a8257b9). Snapshot `SHA256SUMS` in qutrit-three-quarters and qutrit-beyond755 verify OK.
- Upstream state read 2026-12-12: open_quantum_problems main `a76caee`; issue #89 closed 2026-12-06 with review comment 7463309155; N22 entry reviewedAt 2026-12-10. Saved under `notes/inputs/` (not for commit: third-party content; record URLs and hashes instead).

## Environment constraints

- Local disk: about 0.5 GiB free on the data volume. No local mathlib download. Local Lean checks use the existing read-only mathlib build in `/Users/vii/Projects/harness/proof-harness/BNA crystals/lean/.lake/packages` (mathlib de5ce8a9, Lean v4.34.0-rc1) through `LEAN_PATH`; nothing is written there. Authoritative Lean build: GitHub Actions from a fresh checkout.
- TeX: only `tectonic` locally (it downloads bundles; watch disk). Pandoc available for Markdown.

## Section agents (launched 2026-12-12)

| Agent | Output |
|---|---|
| qutrit141 | sections/30-*.tex, tables/qutrit141-profiles.tex, notes/qutrit141-audit.md |
| ququart35 | sections/40-ququart-35.tex, 41-qutrit-70.tex, tables/ququart35-profiles.tex, qutrit70-bands.tex, notes/ququart35-audit.md |
| qutrit1925 | sections/50-qutrit-1925.tex, tables/qutrit1925-charges.tex, notes/qutrit1925-audit.md |
| polarhesse | sections/60-polar-hesse.tex, notes/polar-hesse-audit.md |
| flagged | sections/75-flagged-hesse.tex, notes/flagged-audit.md, notes/ledger-4d.md |
| inventory | sections/70-restricted.tex, 90-ledger.tex, CLAIMS.md, paper/refs.bib, notes/stale-titles.md, notes/inventory-audit.md |

Lead writes: sections/00-front, 10-intro, 20-foundations (contact reduction, labels thm:contact-reduction, lem:zero-cost, lem:binary-cap, lem:trace-one, lem:sampling, lem:mono), 80-lean, 85-reproducibility, 95-limitations/attribution/AI; main.tex; Lean project; CI; landing page; SUBMISSION.md; follow-up draft.

## Decisions

- No upstream posting. No license confirmations. Submission is a draft only.
- Lean: report coverage precisely; do not call N22 formalized until final unrestricted theorems compile without extra hypotheses.

## Log

- 2026-12-12: checkout, branch, hashes, skeleton, agents launched.
- 2026-12-12 13:48Z: CI run 48981721928 all 14 jobs green (13 replays + Lean). Logs in replay/ci-48981721928/. Nets confirmed: 19/25 14837787123729201/19703248369745920; affine 1137500628808064973/1379227385882214400; 3/4 662726296582250139/22517998136852480; 151/200 211971359341989283090371/19386420135960405606400.
- Missing-at-a8257b9 files (verify_free_mass_cover.pyz, low-outcome nodes, ternary_nodes.json, verify_global.pyz, verify_low_outcome.pyz) recovered from release hesse-research-2026-12-02 via tools/fetch_release_files.py (range reads, SHA-256 vs release manifest). CI job replay-release added (run 48983225677).
- Inventory agent done (CLAIMS.md 137 rows, 70-restricted, 90-ledger, refs.bib). 19/25 agent done (50-qutrit-1925.tex; k760 exports byte-identical to v760, so verifyk is an implementation cross-check only).
- Lead wrote main.tex, 00-abstract, 10-intro, 20-foundations, 29/49 Part I brackets, 80-lean (skeleton), 85-repro, 95-limitations, SUBMISSION.md, FOLLOWUP-89.md (placeholders {{...}} to fill at publication).
- Lean agents launched: leanreduction (Compact, Helstrom, Reduction), leantests (TraceOne, Tests, Hesse).
- TODO at end: update lean-coverage table, ledger rows for release replays, landing README, paper CI job, issue #43/#44 comments, fill placeholders, recheck upstream form/entry.
- 14:16Z: User scope decision: keep all; Part III Hesse (sharp polar, local, stability) labelled work in progress, outside submission claims; submission stays Partial progress (N22 not solved).
- Release replays green (run 48983225677): 351/400, 41/50, 7583/10000, WH cover, A05, B03 now replayed; ledger/restricted updated.
- Lean reduction agent done: contact_reduction, universalAt_of_normalized, helstrom_optimality, isCompact_Sim proved; 27 theorems audited (3 std axioms). Commit 60b279f8 pushed; CI run 48984441258.
- Waiting: qutrit141 (32-* sections), ququart35 (40), flagged (75), leantests (TraceOne/Tests/Hesse).
