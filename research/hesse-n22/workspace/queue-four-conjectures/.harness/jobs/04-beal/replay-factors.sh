#!/bin/sh
set -eu
: "${MATHLIB_PROJECT:?set MATHLIB_PROJECT to a built Mathlib project}"
job=$(cd "$(dirname "$0")" && pwd)
cd "$MATHLIB_PROJECT"
exec lake env lean "$job/FactorReduction.lean"
