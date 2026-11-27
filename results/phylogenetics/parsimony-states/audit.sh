set -eu
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build"
for module in MergerBound ExactScore FitchRecords ConvexAdjacency CommonTaxa Refinement ParsimonyDistance Unrooted VertexGraph SourceTree GraphAxioms PairedPaths FrequencyBound; do
  lean +leanprover/lean4:v4.34.0-rc1 -o "$build/$module.olean" "$module.lean"
done
lean +leanprover/lean4:v4.34.0-rc1 --trust=0 -o "$build/Audit.olean" Audit.lean
export ELAN_TOOLCHAIN=leanprover/lean4:v4.34.0-rc1
"$(lean --print-prefix)/bin/leanchecker" --fresh -v Audit
