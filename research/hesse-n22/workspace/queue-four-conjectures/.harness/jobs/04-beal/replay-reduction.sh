#!/bin/sh
set -eu
: "${MATHLIB_PROJECT:?set MATHLIB_PROJECT to a built Mathlib-dependent Lake project}"
job=$(cd "$(dirname "$0")" && pwd)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
cd "$MATHLIB_PROJECT"
lake env sh -ec '
  cd "$1"
  lean -o "$2/claim.olean" claim.lean
  LEAN_PATH="$2:$LEAN_PATH" lean SignatureReduction.lean
' sh "$job" "$scratch"
