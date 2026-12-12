# N22: complete proofs of v₃ ≥ 141/200, v₄ ≥ 3/5 and v₃ ≥ 19/25

This package is a self-contained account of universal projective-simulation bounds for Open Quantum Problems entry N22 (most non-projective qutrit and ququart measurements). **N22 is not solved.** The proved bounds are

> 19/25 ≤ v₃ ≤ (1+4cos(π/9))/6 ≈ 0.79313  and  3/5 ≤ v₄ ≤ t₄ ≈ 0.78233.

Both optimality conjectures of Cobucci et al. remain open.

## Read

- **Paper (PDF):** [paper/n22-paper.pdf](paper/n22-paper.pdf)
- **Accessible Markdown version:** [paper/n22-paper.md](paper/n22-paper.md)
- **LaTeX source:** [paper/main.tex](paper/main.tex) with [sections/](paper/sections) and [tables/](paper/tables)
- **Claim ledger (every result, dated, with status):** [CLAIMS.md](CLAIMS.md)
- **Draft upstream submission (not submitted):** [SUBMISSION.md](SUBMISSION.md), [FOLLOWUP-89.md](FOLLOWUP-89.md)

## What is proved, and how

| Statement | Kind | Evidence | Paper |
|---|---|---|---|
| v₃ ≥ 141/200 | universal | written reduction + exact certificate (10 profiles) | Part I |
| v₃ ≥ 7/10 (used by the ququart proof) | universal | written reduction + exact certificate (9 bands) | Part I |
| v₄ ≥ 3/5 | universal | written reduction + exact certificate (16 profiles, 661 cells) | Part I |
| v₃ ≥ 19/25 | universal | written reduction + exact certificate (net 14837787123729201/19703248369745920) and an independent second certificate | Part II |
| v₃ ≥ 3/4, v₃ ≥ 151/200 | universal | separate exact certificates | Part II |
| Restricted bounds (few outcomes, jointly real, contact-level) | restricted | exact certificates | Part IV |
| Flagged Hesse threshold t₄ (root of an irreducible sextic) | fixed measurement; gives v₄ ≤ t₄ | written proof + exact dual certificates; same sextic as 0xVora (#67, prior) | Part IV |
| Sharp polar bound, local theorems and stability at the Hesse visibility | **work in progress**, not bounds on v₃, not part of the submission | exact checks | Part III |

"Written" means a proof in the paper. "Exact certificate" means finitely many rational inequalities checked by a stand-alone Python verifier in exact arithmetic. "Lean-verified" is reserved for statements compiled in the Lean project below.

## Lean 4 formalization (partial)

[lean/](lean) — Lean `v4.34.0-rc1`, mathlib `de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`, pinned in [lake-manifest.json](lean/lake-manifest.json). No `sorry`, no custom axioms, no `native_decide`; the [axiom audit](lean/audit/Audit.lean) reports only `propext`, `Classical.choice`, `Quot.sound`.

Proved in Lean:
- definitions of measurements, depolarization, labelled bases, the projective-simulable set and `UniversalAt d v` (v_d ≥ v), quantified over every finite outcome type;
- monotonicity in v and closure under depolarization (`N22.UniversalAt.mono`, `N22.depol_mem_Sim`);
- compactness of the simulable set (`N22.isCompact_Sim`) and the optimality conditions for state discrimination (`N22.helstrom_optimality`);
- **the contact reduction** (`N22.contact_reduction`, `N22.universalAt_of_normalized`): a failure of simulation yields at most d² linearly independent rank-one contacts in strict failure;
- the trace-one ternary lemma (`N22.trace_one_ternary`), binary caps, zero costs and sampling;
- (1+4cos(π/9))/6 is the root ≥ 1/2 of 72x³ − 36x² − 18x + 1 (`N22.hesseCubic_unique_root_ge_half`).

**Not formalized:** the bounds 141/200, 3/5 and 19/25 themselves (their strategies, polynomial inequalities and certificate checkers). The full table is in the paper, Section "Lean formalization".

## Reproduce

Python 3.10+ standard library only. From a checkout, with `R=research/hesse-n22/workspace/try` as an absolute path:

```sh
cd "$(mktemp -d)"
python3 -ISB "$R/free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz"   # 141/200
python3 -ISB "$R/free-mass-cover/ququart/transfer/verify_transfer.pyz"                    # 7/10 and 3/5
python3 -ISB "$R/qutrit-three-quarters/replay.py" "$R/qutrit-beyond755/v760.gz" 19/25     # 19/25
python3 -ISB "$R/qutrit-beyond755/affine_check.py" "$R/qutrit-beyond755/affine760.gz" 19/25
```

Lean: `cd lean && lake exe cache get && lake build && lake env lean audit/Audit.lean`. Paper: `cd paper && tectonic main.tex`.

- Frozen input digests: [INPUTS.sha256](INPUTS.sha256) (snapshot `a8257b9`; the issue #89 files at `ed298cb` are byte-identical).
- Release-only files are fetched with [tools/fetch_release_files.py](tools/fetch_release_files.py), which checks every member against the release SHA-256 manifest.
- Continuous integration: [.github/workflows/n22-package.yml](../../../.github/workflows/n22-package.yml) replays every verifier from empty directories, builds Lean, runs the axiom audit and builds the paper. CI logs are copied into [replay/](replay).
- Corruption tests and per-section audits: [replay/agent-logs/](replay/agent-logs), [notes/](notes).

## Provenance and AI use

Research archive of GitHub user sparklesviii23 (issues [#43](https://github.com/sparklesviii23/solved-conjectures/issues/43), [#44](https://github.com/sparklesviii23/solved-conjectures/issues/44)). The issue #89 submission states that ChatGPT and Codex were used for exploration and verification code; the archive records other AI agents as well. This package (proof reconstruction, audit, replays, Lean formalization, paper text, CI) was produced with Claude Code (Claude Opus 5.5) under the owner's direction. Prior work by Cobucci et al., Oszmaniec et al., Guerini et al., Hirsch et al., Kotowski and Oszmaniec, Wang and 0xVora is credited in the paper.
