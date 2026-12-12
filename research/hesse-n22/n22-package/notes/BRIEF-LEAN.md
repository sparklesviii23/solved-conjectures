# Brief for Lean agents

## Project

- Lake project: `/Users/vii/Projects/harness/proof-harness/n22-formalization/research/hesse-n22/n22-package/lean` (pinned: Lean `v4.34.0-rc1`, mathlib `de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`). GitHub CI builds it from a fresh checkout.
- Existing modules (owned by the lead; do NOT edit): `N22/Basic.lean` (definitions `Mat`, `Measurement`, `depol`, `colProj`, `lbm`, `LBMs`, `Sim`, `UniversalAt`), `N22/Simulation.lean` (`sum_colProj`, `trace_colProj`, `lbm_posSemidef`, `lbm_sum_eq_one`, `trace_lbm`, `MeasSet`, `convex_MeasSet`, `Sim_subset_MeasSet`, `Sim_posSemidef`, `Sim_sum_eq_one`, `trace_depol`, `depol_depol`, `depolL`, `depolTuple`, `depol_mem_Sim`, `depol_mono_mem`, `UniversalAt.mono`, `universalAt_zero`). Read them first.
- Paper statements: `n22-package/paper/sections/20-foundations.tex`. Lean statements must say what the paper says, with the same hypotheses. Do not weaken statements to fit a proof.

## Local build (no Lake, no downloads; local disk is nearly full)

mathlib is built read-only in another project. Use it only through `LEAN_PATH`; never write into it.

    SCR=/private/tmp/claude-501/s/255504328223/scratchpad/<your-agent-name>
    mkdir -p $SCR/out/N22
    B="/Users/vii/Projects/harness/proof-harness/BNA crystals/lean/.lake/packages"
    LP=""; for p in mathlib batteries aesop Qq proofwidgets plausible LeanSearchClient importGraph Cli; do LP="$LP:$B/$p/.lake/build/lib/lean"; done
    export LEAN_PATH="${LP#:}:$SCR/out"
    LEAN=~/.elan/toolchains/leanprover--lean4---v4.34.0-rc1/bin/lean
    cd /Users/vii/Projects/harness/proof-harness/n22-formalization/research/hesse-n22/n22-package/lean
    $LEAN -o $SCR/out/N22/Basic.olean N22/Basic.lean
    $LEAN -o $SCR/out/N22/Simulation.olean N22/Simulation.lean
    $LEAN -o $SCR/out/N22/<YourModule>.olean N22/<YourModule>.lean

Compile dependencies in import order. Prefer specific `import Mathlib.X.Y` lines over `import Mathlib`. Explore the API with `#check`, `#synth`, `exact?` in scratch files under your scratch dir. 24 GB RAM is shared with other agents: run one `lean` process at a time.

Known API facts: `PartialOrder ℂ` needs `open scoped ComplexOrder`. `LocallyConvexSpace ℝ (Ω → Matrix (Fin d) (Fin d) ℂ)` is NOT found by instance search; provide it via `inferInstanceAs` from the plain Pi type, or work on a plain Pi/Euclidean type and transport. `IsCompact.convexHull` does not exist under that name; search for the compact-convex-hull lemma (e.g. in `Mathlib.Analysis.Convex.Caratheodory` or `Mathlib.Analysis.Normed...`). `eq_pos_convex_span_of_mem_convexHull` (Carathéodory) and `geometric_hahn_banach_point_closed` exist. `Matrix.IsHermitian.spectral_theorem` exists.

## Rules

1. No `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `@[csimp]`, `Lean.ofReduceBool`, `debug.skipKernelTC`. Every file compiles without errors.
2. Only create or edit the files you own. If you need a helper about the lead's definitions, put it in your own file.
3. Every public theorem: stable name in namespace `N22`, docstring naming the paper label, listed in the final report with its full statement.
4. At the end, write `$SCR/Audit.lean` with `#print axioms` for each public theorem, run it, report output. Only `propext`, `Classical.choice`, `Quot.sound` are acceptable.
5. No state-changing git commands. Do not post anything. Keep scratch under 200 MB; keep `$SCR/out`.
6. If a paper statement is false as written, stop and report a counterexample; do not change the statement.
7. Final reply at most 400 words: files, public theorem names with Lean statements, axiom audit, compile commands, what remains unproved.
