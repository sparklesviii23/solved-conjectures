# Open Quantum Problems N22 research archive

Both global visibility problems remain open. Subsequent research updates belong in comments on the applicable issue.

| Problem | Research thread | Research checkpoint |
|---|---|---|
| Qutrit Hesse, the 3/4 lower bound and seven-ray Statement 2 | [Issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43) | [Unrestricted lower bound of 19/25](workspace/try/qutrit-beyond755/Result.md) and [three results at the Hesse threshold with combined replay](workspace/try/qutrit-hesse-checkpoint/README.md) |
| Four-dimensional flagged Hesse extremality | [Issue 44](https://github.com/sparklesviii23/solved-conjectures/issues/44) | [Research log](workspace/RESEARCH-LOG.md) |

The [master research log](workspace/MASTER_RESEARCH_LOG.md) records the original snapshot. See the issue threads for subsequent results. The [workspace](workspace) contains browsable reports, scripts and logs. Some reports link to large datasets and verifiers contained in the release.

## Technical paper

The [complete Hesse edition](paper/complete/README.md) contains 840 pages and embeds the full Hesse evidence archive. The five-page paper below gives the technical summary.

[Projective simulation of Hesse measurements in dimensions three and four (PDF)](paper/n22-visibility.pdf) covers both open issues and the certificate evidence. The [LaTeX source](paper/n22-visibility.tex) builds with Tectonic. The [publication replay log](paper/publication-replay.log) records the four checks repeated for this report.

## Complete snapshot

Download the ZIP parts from the [December 2 research release](https://github.com/sparklesviii23/solved-conjectures/releases/tag/hesse-research-2026-12-02). Extract the parts into a common empty directory, preserving relative paths. Each ZIP is independently readable.

- The hesse parts contain 9,921 files, including 647 logs, raw datasets, checkpoints, historical archives, papers and proof verifiers. [File checksums](hesse-manifest.sha256)
- The nested-sources parts contain 111,678 files, including 17 logs, from the nested open-math-agents working tree and its formal-conjectures checkout. Uncommitted working files are included. [File checksums](nested-sources-manifest.sha256)

The snapshot omits Git internals, installed virtual environments, generated Lean package/build trees, Python bytecode, dependency caches and macOS Finder metadata. Manifests use SHA-256 of file contents, or of the stored target string for symbolic links.
