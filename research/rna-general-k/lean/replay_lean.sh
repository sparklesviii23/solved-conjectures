#!/usr/bin/env bash
set -eu
job_dir=$(cd "$(dirname "$0")" && pwd)
ref_dir="$job_dir"
upstream=${RNA_LEAN_PROJECT:?Set RNA_LEAN_PROJECT to the built upstream Lean project directory}
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
cp "$ref_dir/TieAudit.lean" "$build/TieAudit.lean"
modules=(TieAudit AddressAudit FaceLabels PathCodes FacePaths ContourProof)
for module in "${modules[@]:1}"; do
    cp "$job_dir/$module.lean" "$build/$module.lean"
done
cd "$upstream"
lib_path="$build:$PWD/.lake/build/lib/lean"
for lib_dir in "$PWD"/.lake/packages/*/.lake/build/lib/lean; do
    lib_path="$lib_path:$lib_dir"
done
export LEAN_PATH="$lib_path"
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
cd "$build"
lean --version
for module in "${modules[@]}"; do
    lean -DwarningAsError=true -o "$module.olean" "$module.lean"
done
for module in "${modules[@]}"; do
    leanchecker -v "$module"
done
echo "Kernel replay passed for all six proof modules."
