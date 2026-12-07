# Research log

- 2026-12-06: Matched the fixed-width conjectures to the original arXiv statements and checked related literature on the different global gap-cap and square-board problems.
- 2026-12-06: Checked the full cost-vector equality for all four widths. Independent width-nine replay maximized tile count rather than minimizing gaps and obtained the same equality via a shift of 38 tiles. Occupied cells in any given shared frontier state are identical at both snapshots, so 153 extra cells and 152 extra covered cells leave one extra gap.
- 2026-12-06: Replayed the standalone verifier; see [verification.txt](verification.txt).
- 2026-12-07: Extracted the exact finite prefixes and repeating words in Hochberg’s §5.1. Replayed all four complete frontier certificates, validated each minimal onset and period, and checked abstract period propagation in Lean.
- 2026-12-07: Audited [two fixed boards in Hochberg’s Theorem 7](width-15-audit/README.md). Exhausted all two-hole packings for 15 × 34; checked six-hole and two-hole witnesses with C++ and Lean.
