# Independent finite counterexample search

The checker consumed only the selected official Lean specifications. It did not import or inspect any proposed solution. Lean version: 4.36.0. All numbers below count finite experiments, not proofs.

- Official statements selected: 500. Tested: 500. Skipped or checker error: 0.
- Total assignments: **2,015,039**; assignments satisfying all implication premises (including all assignments for unconditional tests): **383,672**; rejected by at least one premise: 1,631,367.
- Statements with at least one premise-satisfying assignment: **500**. Counterexamples in official specifications: **0**.
- A separate artificial negative control produced **1** failed assignments of 10 (9 admitted). It is not in the challenge counts.

## Method and limitations

For first-order statements, the harness appends an evaluation of the proposition with its number, Boolean, list, product or record inputs instantiated. Lean checks the specialization by definitional equality (`rfl`). Small naturals mix with the immediate neighbors of numeric constants from the input; some high-arity grids are truncated for tractability. Short Boolean lists are exhaustive through length five, with selected longer homogeneous and mixed boundaries. Natural lists include zero, ordered/descending runs, repeated elements and selected boundaries. Exact domains are specified by `check.py`; a run records each numerical grid and model digest. An inequality or implication is evaluated in Lean, not in a hand-copied Python reimplementation.

For higher-order claims we use representative functions (zero, identity, predecessor, truncation at 3 and halving) and relations (false, equality, strict and non-strict order, and order with a gap of two). The harness proves that every such specialization follows from the original claim. Counts are assignment counts, not counts of distinct mathematical functions. An empty counterexample list only describes the tested inputs; the separate proof replay is needed to establish universal claims. These tests are abstract Lean-model checks and do not assess real implementations.

## Repeated models

The 500 distinct catalog entries give **146** distinct token sequences after removing comments, whitespace and replacing local definition/structure declaration names in declaration order. Constants, binder names, field names and all remaining tokens are retained. The largest identical-model group contains 15 entries. This conservative comparison detects textually duplicated models under this normalization, not every mathematical equivalence. See [the normalized model groups](duplicate-models.json).

