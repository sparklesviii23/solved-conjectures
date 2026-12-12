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
