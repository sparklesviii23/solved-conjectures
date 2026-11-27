# All-length local reflection refactor

Input: the November 25 odd-prime Lean project at commit
`14e31e73e5eefebb114bb4e331f88aba80032698`:
<https://github.com/emzeay/degni-drisko-odd-primes/tree/14e31e73e5eefebb114bb4e331f88aba80032698>.
Retain the prior project's license and notices, and attribute its substantial
proof of reflection and tent-map covering.

Apply `patch -p1 < /path/to/local-reflection.patch` from the clean pinned
checkout, or run `python /path/to/make_refactor.py /path/to/pinned/checkout`.
Then use the pinned Lean 4.36.0 toolchain, `lake exe cache get`, and `lake build`.
Supplementary files `EntryArithmetic.lean` and `RankBridge.lean` can be copied to
the project root and checked with `lake env lean`.

This is a partial formalization. The generalized geometric core is isolated as
`GrayNecklaces.reflection_gap`, and its exact one-bit consequence as
`GrayNecklaces.gap_hamming_one`. Their interface requires:
* the published Tiozzo theorem as represented by the prior project's
  `Tiozzo.Theorem87` proposition;
* disjoint interiors for maximal admissible windows, stated explicitly as
  `MaxWindowDisjoint`, rather than the prior tuning-nesting assumption;
* a local odd-lattice gap (`OddWindowGap`), or its sufficient raw deletion
  conditions (`OddWindowGap.of_deletions`). Those deletion conditions quantify
  over **every** admissible window, not just maximal windows. One maximal
  right-endpoint deletion together with a nested fine deletion is not allowed.

The original odd-prime theorem still invokes a wrapper that discharges these
local hypotheses via the original prime sieve. The new all-length manuscript
instead discharges them through the height-one sieve and its occupied-window
entry analysis. The exact variable-length-word tuning sieve, the proof that
the arithmetic gaps satisfy the new interface at arbitrary length, and the
periodic successor reduction are not formally linked to the final conjecture
statement by these modules. A successful build must not be described as an
end-to-end Lean proof of the full conjecture.

### Direct compiler replay

After the Mathlib cache is fully unpacked, run this from the patched checkout
(with the pinned `lean` on PATH):

    export LEAN_PATH="$PWD/check-out:$(find "$(realpath .lake/packages)" -path '*/.lake/build/lib/lean' | paste -sd: -)"
    python /path/to/check_modules.py --force
    lean -DautoImplicit=false AuditLocal.lean
    lean -DautoImplicit=false EntryArithmetic.lean
    lean -DautoImplicit=false RankBridge.lean

The sibling Lean files must be copied to the checkout root for these commands.
The script checks each project module (excluding the prior root audit wrapper)
in import order, and `AuditLocal.lean` prints exact theorem signatures and
logical axiom dependencies.

The strict endpoint qualification matters. In the independent geometry audit at
length 21, the gap `(339285, 339303)` has a right endpoint covered by exactly
one maximal window `(d,A,q)=(9,83,4096)`, but also by the nonmaximal nested
window `(18,42413,8)`. The weaker hypothesis allowing this configuration
does not imply reflection. The occupied-entry proof excludes it by verifying
nondeletion for *all* other admissible windows.

### Recorded verification

Native Lean 4.36.0 (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`)
accepted all 30 project modules in the direct replay, with no errors.
See `kernel-build.log`, `local-axiom-audit.log`, `entry-lean.log`, and
`rank-lean.log`. The local geometric statement retains its explicit input
propositions. A normal Lean axiom scan does not discharge those propositions:
they are hypotheses, not logical axioms.
