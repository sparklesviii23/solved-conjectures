#!/bin/sh
# Use an existing Lean 4 installation; no packages are downloaded by this script.
set -eu
cd "$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)"
lean_bin="${LEAN_BIN:-lean}"
"$lean_bin" --version
if ! output=$("$lean_bin" ResidueAndDyadic.lean 2>&1); then
  printf '%s\n' "$output" >&2
  exit 1
fi
printf '%s\n' "$output"
if printf '%s\n' "$output" | grep -Eiq 'sorryAx|warning:|error:'; then
  printf '%s\n' 'Lean emitted an unexpected placeholder, warning or error.' >&2
  exit 1
fi
count=$(printf '%s\n' "$output" | grep -c 'depends on axioms:')
if [ "$count" != 11 ]; then
  printf 'Expected 11 audited theorem declarations, got %s.\n' "$count" >&2
  exit 1
fi
if printf '%s\n' "$output" | sed -E 's/.*depends on axioms: //; s/propext|Classical\.choice|Quot\.sound|[][ ,]//g' | grep -q .; then
  printf '%s\n' 'Unexpected axiom or Lean output.' >&2
  exit 1
fi
printf '%s\n' 'PASS: 11 arithmetic claims checked; only Lean standard axioms reported.'

if ! graph_output=$("$lean_bin" GraphStatements.lean 2>&1); then
  printf '%s\n' "$graph_output" >&2
  exit 1
fi
if [ -n "$graph_output" ]; then
  printf '%s\n' "$graph_output" >&2
  exit 1
fi
printf '%s\n' 'PASS: graph statement definitions elaborate; no graph theorem asserted.'
