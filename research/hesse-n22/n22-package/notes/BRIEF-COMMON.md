# Common brief for section agents (read fully before starting)

## Goal of the whole package

Produce one self-contained paper on Open Quantum Problems entry N22 (most non-projective qutrit and ququart measurements). A referee must be able to check every proof from the paper plus the included finite data, without opening historical working notes. The upstream maintainer reviewed issue #89 (bounds v_3 >= 141/200 and v_4 >= 3/5), replayed two verifiers, but could not rederive the inequalities behind all 26 rational profiles line by line. The paper must make that line-by-line check possible. It must also include the later improved bound v_3 >= 19/25 and the other proved results, each with exact scope.

## Problem definitions (use these exactly)

For a finite outcome set Omega and a measurement E = (E_a)_{a in Omega} on C^d (E_a PSD, sum E_a = I, any ranks, unused or repeated labels allowed), set D_v(X) = vX + (1-v) tr(X) I/d. A labelled basis (x, l) is an orthonormal basis x_1..x_d of C^d with a map l : {1..d} -> Omega; its measurement is Pi^{x,l}_a = sum_{j : l(j) = a} x_j x_j^*. The projective-simulable set Sim_d(Omega) is the convex hull of all labelled-basis measurements. It equals the set of convex mixtures of projective measurements followed by classical (stochastic) post-processing. The threshold v^*(E) is the largest v with D_v(E) in Sim_d(Omega). The universal visibility is v_d = inf over all finite measurements of v^*(E). Conjecture (Cobucci et al., PRL 136, 060201 (2026), arXiv:2508.03652): v_3 = (1 + 4 cos(pi/9))/6 (Hesse SIC) and v_4 = t_4 ~ 0.7823 (flagged Hesse).

## Contact reduction (written by the lead; cite by label)

The lead writes Section "Reduction" with these labels; cite them, do not reprove them:

- `thm:contact-reduction`: if D_v(E) is not simulable for some finite E, there is a contact system: rank-one projectors P_i = psi_i psi_i^* (i in [n], n <= d^2, linearly independent), weights p_i > 0 with sum_i p_i P_i = I/d (so sum p_i = 1), costs A_i PSD with A_i P_i = 0 and s_i = tr A_i > 0, normalized by sum p_i s_i = 1, such that every labelled basis (x, l) with labels in [n] has negative surplus sigma(x,l) = sum_j [alpha s_{l(j)} - x_j^* A_{l(j)} x_j] < 0, where alpha = (1-v)/d. ("strict failure"). Conversely a strategy with nonnegative expected surplus contradicts strict failure.
- `lem:zero-cost`: a zero cost passes (all columns to that label).
- `lem:binary-cap`: binary assignments: (1 - (d-1)... ) — in d = 3, giving P_j to label j and the complementary plane to i yields (1 - 2 alpha) s_i - tr(A_i P_j) - alpha s_j > 0 under strict failure; general-d versions in the section. Consequence s_i <= R s_j with R = 1/alpha - (d-1).
- `lem:trace-one`: in d = 3, three PSD effects with equal trace t summing to t I are a nonnegative combination of labelled-basis measurements (repeated labels allowed).
- `lem:sampling`: a probability measure on labelled bases (or on trace-equal ternary POVM-valued slots, via lem:trace-one) with nonnegative expected surplus contradicts strict failure.
- `lem:mono`: simulability at v implies simulability at every v' in [0, v]; hence lower bounds transfer downward by monotonicity.
- `def:contact-system`, `def:surplus`, `def:strict-failure`, `def:normalized-minimum` (m = min_i s_i under sum p_i s_i = 1).

## Shared labels owned by section agents

- Qutrit-141 agent: `lem:star` (STAR ternary simulator), `lem:polar-pair` (polar pair sampler and identities), `lem:normal-mean` (conditional mean normal projector (I - P_i)/2), `lem:pair-caps` (pointwise pair caps: trace-norm and span-eigenvalue constraints, tangents), `lem:bernstein` (Bernstein enclosure soundness), `thm:qutrit-141`, `tab:qutrit141-profiles`.
- Ququart agent: `thm:qutrit-70` (the separate 7/10 qutrit dependency), `thm:ququart-35`, `lem:transfer`, `tab:ququart35-profiles`, `tab:qutrit70-bands`, `thm:ququart-real-61`.
- 19/25 agent: `thm:qutrit-1925`, `thm:qutrit-34`, `thm:qutrit-151`, `lem:cond-squares`, `lem:adjugate-identity`, `tab:qutrit1925-charges`.
- Polar/Hesse agent: `thm:sharp-polar`, `thm:hesse-local`, `thm:polar-stability`.
- Flagged-Hesse agent: `thm:flagged-hesse-threshold`, `sec:flagged-hesse`, `sec:four-dim`.
- Inventory agent: `sec:restricted`, `sec:ledger`, `tab:claim-ledger`.

If two agents need the same primitive (for example the pair-tools code shared by both original verifiers), the qutrit-141 agent defines it; others cite it and describe only differences. Check differences with `cmp`/`diff`.

## Where things are

- Checkout (read-only for you except your outputs): `/Users/vii/Projects/harness/proof-harness/n22-formalization`, branch `formalization/n22-issue-89`, at research snapshot `a8257b9a662605a68789815c61b622d201d4dce6`. Sparse checkout: only some folders are present.
- TRY = `research/hesse-n22/workspace/try` inside the checkout. Paths in the paper are relative to TRY at commit a8257b9.
- Original #89 source commit: `ed298cb7801d7264a9007f155f26668b4d3e2622`. The `free-mass-cover` tree and `Exact-threshold.md` are byte-identical at ed298cb and a8257b9.
- To read a file that is not checked out: `git -C /Users/vii/Projects/harness/proof-harness/n22-formalization show a8257b9:research/hesse-n22/workspace/try/<path> > <your scratch>/<file>`. Use `git ... ls-tree -r --name-only a8257b9 -- <dir>` to list.
- Saved upstream inputs: `research/hesse-n22/n22-package/notes/inputs/` (issue #89 body and review, #67, #43/#44 comments as JSON, N22 catalogue entry in cat-nonlocality.js, CONTRIBUTING.md, form).
- Paper style and notation: `research/hesse-n22/n22-package/paper/STYLE.md`, macros: `paper/macros.tex`.

## Rules

1. Do NOT run git commands that change state (add, commit, checkout, switch, sparse-checkout, reset, stash, pull, fetch into refs). `git show`, `git ls-tree`, `git diff`, `git log`, `git cat-file` are fine.
2. Do NOT modify any file outside your assigned outputs. Never edit the research files under TRY. Never touch `/Users/vii/Projects/harness/proof-harness/hesse conjecture` (another agent's live workspace); do not read from it either — use the snapshot.
3. Do not post to GitHub, do not open issues or comments, do not push.
4. Disk is nearly full (about 500 MiB free). Keep your scratch under 50 MB in `/private/tmp/claude-501/s/255504328223/scratchpad/<your-agent-name>/`. No pip installs, no large downloads. Delete your scratch when done.
5. Run verifiers with assertions enabled and isolated: `cd <empty scratch dir> && /usr/bin/time -l python3 -ISB <absolute path to verifier> [args]`. Record the command, exit code, wall time, peak RSS, and output in a log under `research/hesse-n22/n22-package/replay/agent-logs/<your-agent-name>/`. For corruption tests, copy the data or archive into your scratch, change one rational, and confirm a nonzero exit.
6. Integrity: never invent results, numbers, citations, authorship or endorsements. Trace every number to source data or recompute it. Distinguish exact certificates from floating-point searches. If a step in a source is unclear, unproved or wrong, write `\textbf{[GAP: ...]}` in the LaTeX at that point and list it in your audit; do not paper over it. Do not replace an original proof with a monotonicity argument from a later bound.
7. Stale titles in sources (for example notes titled "0.59" or "0.702" whose content proves something else) must be reported in your audit with the correct statement.
8. Writing: impersonal technical English per STYLE.md. Full proofs, not summaries. Precise theorem statements with all hypotheses. Every certificate statement gives file path, SHA-256 (first 16 hex), and verifier.
9. Your final reply (at most 400 words): files written, commands run with outcomes, discrepancies and gaps found, and decisions you need from the lead.
