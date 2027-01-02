#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "${MATHLIB_PROJECT:-$here}"
for source in TateBridge Fourfold Sextic Specialization Uniform; do
  lake env lean -DwarningAsError=true "$here/$source.lean"
done
